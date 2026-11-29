import joblib
import numpy as np
import pandas as pd
import pytest
from scipy import sparse
from sklearn.linear_model import Ridge

from src import lexico
from src.modelo_reglas import ModeloDosEtapas
from src.scoring import entradas_peliculas


def test_ridge_lexico_equivale_a_ridge_con_el_mismo_alfa():
    rng = np.random.default_rng(0)
    matriz = sparse.random(60, 200, density=0.2, random_state=1, format="csr")
    objetivos = np.column_stack([5 + 3 * matriz[:, 0].toarray().ravel() + rng.normal(0, 0.1, 60), rng.normal(size=60)])
    nuevas = sparse.random(10, 200, density=0.2, random_state=2, format="csr")

    modelos = lexico.ajustar_ridge_lexico(matriz, objetivos)

    assert len(modelos) == 2
    for j, modelo in enumerate(modelos):
        assert modelo.alpha_ in lexico.ALFAS_LEXICO
        # Con la matriz densa, Ridge resuelve exacto (con la dispersa usa un método iterativo).
        referencia = Ridge(alpha=modelo.alpha_, solver="svd").fit(matriz.toarray(), objetivos[:, j])
        np.testing.assert_allclose(modelo.predict(matriz), referencia.predict(matriz.toarray()), atol=1e-8)
        np.testing.assert_allclose(modelo.predict(nuevas), referencia.predict(nuevas.toarray()), atol=1e-8)
        assert modelo.coef_.shape == (200,)


def test_ridge_lexico_acepta_matriz_densa():
    rng = np.random.default_rng(3)
    matriz = rng.normal(size=(30, 8))
    modelo, = lexico.ajustar_ridge_lexico(matriz, matriz[:, [0]] * 2 + 1)
    np.testing.assert_allclose(modelo.predict(matriz), matriz[:, 0] * 2 + 1, atol=0.2)


def documentos_con_palabra_clave(n=120, semilla=0):
    rng = np.random.default_rng(semilla)
    vocabulario = [f"palabra{i}" for i in range(60)]
    tiene = rng.random(n) < 0.3
    documentos = [" ".join(rng.choice(vocabulario, 40)) + (" ternura ternura" if t else "") for t in tiene]
    return documentos, 4 + 3 * tiene + rng.normal(0, 0.2, n)


def test_el_predictor_lexico_encuentra_la_palabra_que_explica_el_puntaje():
    documentos, y = documentos_con_palabra_clave()
    vectorizador = lexico.ajustar_vectorizador(documentos)
    assert "ternura" in vectorizador.vocabulary_
    matriz = vectorizador.transform(documentos)
    modelo, = lexico.ajustar_ridge_lexico(matriz[:90], y[:90, None])
    assert np.corrcoef(modelo.predict(matriz[90:]), y[90:])[0, 1] > 0.8


def test_modelo_guardado_con_su_vectorizador_predice_igual_al_recargarlo(tmp_path):
    # Es lo que hacen las opciones 7 y 8: el modelo y el vocabulario viajan juntos en el .joblib.
    documentos, y = documentos_con_palabra_clave(n=60)
    vectorizador = lexico.ajustar_vectorizador(documentos)
    matriz = vectorizador.transform(documentos)
    X = np.random.default_rng(0).normal(size=(60, 4))
    gt = pd.DataFrame({"gt_afinidad_ternura": y, "gt_cols_caos": 10 - y, "gt_excepcion_caos": np.zeros(60), "gt_nota_global": y})
    modelo = ModeloDosEtapas(["Ternura"], ["Caos"], []).fit(X, gt, gt, y, lexico=matriz)
    assert modelo.predictores_lexicos

    joblib.dump({"modelo": modelo, "vectorizador": vectorizador}, tmp_path / "modelo.joblib")
    guardado = joblib.load(tmp_path / "modelo.joblib")
    nuevas = guardado["vectorizador"].transform(documentos[:5])
    np.testing.assert_allclose(guardado["modelo"].predict(X[:5], lexico=nuevas), modelo.predict(X[:5], lexico=matriz[:5]))


def test_vectorizador_sin_vocabulario_suficiente():
    with pytest.raises(ValueError):
        lexico.ajustar_vectorizador(["a", "b"])


def test_vectorizador_liviano_y_sin_stop_words_del_ajuste():
    documentos, _ = documentos_con_palabra_clave()
    vectorizador = lexico.ajustar_vectorizador(documentos)
    assert vectorizador.stop_words_ is None
    assert vectorizador.transform(documentos[:3]).shape == (3, len(vectorizador.vocabulary_))


class ColeccionResenias:
    # Imita la colección "resenias" de Chroma: embeddings, metadatos y textos por chunk.
    def __init__(self, filas):
        self.filas = filas  # (id, embedding, metadatos, texto)

    def count(self):
        return len(self.filas)

    def get(self, include=None, limit=None, offset=0):
        filas = self.filas[offset:offset + limit]
        return {"ids": [f[0] for f in filas], "embeddings": [f[1] for f in filas],
                "metadatas": [f[2] for f in filas], "documents": [f[3] for f in filas]}


class ClienteFalso:
    def __init__(self, coleccion):
        self.coleccion = coleccion

    def get_collection(self, nombre):
        return self.coleccion


def cliente_con_peliculas(n_peliculas=8, chunks_por_pelicula=3, con_vocabulario=True):
    rng = np.random.default_rng(0)
    filas = []
    for i in range(n_peliculas):
        for c in range(chunks_por_pelicula):
            # Con vocabulario: cada término está en 2 a 3 películas (el mínimo es 2 y el máximo, la mitad).
            # Sin él, cada película usa solo palabras propias y no queda ningún término.
            palabras = " ".join([f"grupo{i % 3}" if con_vocabulario else f"propia{i}"] * 5
                                + [f"solo{i}x{c}"] + list(rng.choice(["zeta", "yota"], 2)))
            filas.append((f"peli-{i}-2024::lote::{c}::0", rng.normal(size=6).tolist(),
                          {"film_id": f"peli-{i}-2024", "lote": "lote", "review_idx": c, "chunk_idx": 0}, palabras))
    return ClienteFalso(ColeccionResenias(filas))


def test_cargar_textos_junta_los_chunks_de_cada_pelicula(monkeypatch):
    monkeypatch.setattr(lexico, "TAMANO_PAGINA", 5)  # varias páginas
    textos = lexico.cargar_textos(cliente_con_peliculas())
    assert sorted(textos) == [f"peli-{i}" for i in range(8)]  # id canónico, sin el año
    assert len(textos["peli-0"].split()) == 3 * 8  # los 3 chunks de la película, de 8 palabras cada uno


def test_entradas_con_y_sin_predictor_lexico(monkeypatch):
    monkeypatch.setattr(lexico, "TAMANO_PAGINA", 5)
    cliente = cliente_con_peliculas()
    entradas = entradas_peliculas(cliente, {}, "media", usar_lexico=True)
    assert entradas["lexico"].shape[0] == len(entradas["film_ids"]) == 8
    vectorizador = entradas["vectorizador"]
    assert vectorizador is not None and "grupo0" in vectorizador.vocabulary_

    # Al recomendar se usa el vocabulario guardado, aunque cambien las películas.
    de_nuevo = entradas_peliculas(cliente, {}, "media", vectorizador=vectorizador)
    assert de_nuevo["vectorizador"] is vectorizador
    assert (de_nuevo["lexico"] != entradas["lexico"]).nnz == 0

    sin = entradas_peliculas(cliente, {}, "media", usar_lexico=False)
    assert sin["lexico"] is None and sin["vectorizador"] is None


def test_si_no_alcanza_para_un_vocabulario_se_entrena_sin_predictor_lexico(monkeypatch, capsys):
    monkeypatch.setattr(lexico, "TAMANO_PAGINA", 5)
    entradas = entradas_peliculas(cliente_con_peliculas(con_vocabulario=False), {}, "media")
    assert entradas["lexico"] is None and entradas["vectorizador"] is None
    assert "sin él" in capsys.readouterr().out
