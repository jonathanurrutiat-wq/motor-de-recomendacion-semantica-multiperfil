import pandas as pd

from src import config
from src.loss.ingest_maestro import (
    NOTA_REPROBADA,
    a_numerico,
    importar_pendientes_evaluadas,
    mapear_encabezados,
    validar_evaluaciones,
)


def test_mapear_encabezados_usa_el_encabezado_o_el_nombre():
    perfil = {"restrictivos": {"Insoportabilidad Prolongada": {"encabezado": "Insoport."}},
              "afinidad": {"Ternura": {}}}
    mapeo, excepciones, faltantes = mapear_encabezados(perfil, ["Película", "Insoport.", "Ternura", "Global"])
    assert mapeo["Insoport."] == "gt_cols_insoportabilidad_prolongada"
    assert mapeo["Ternura"] == "gt_afinidad_ternura"
    assert mapeo["Global"] == "gt_nota_global"
    assert excepciones == {"Insoport.": "gt_excepcion_insoportabilidad_prolongada"}
    assert faltantes == []


def test_mapear_encabezados_informa_faltantes():
    perfil = {"restrictivos": {"Caos": {"encabezado": "Caos*"}}, "afinidad": {}}
    _, _, faltantes = mapear_encabezados(perfil, ["Global"])
    assert faltantes == ["'Caos*' (Caos)"]


def test_a_numerico_acepta_asterisco_y_coma():
    assert a_numerico(pd.Series(["8,5", "3*", "x"])).tolist()[:2] == [8.5, 3.0]


def test_a_numerico_convierte_reprobada():
    assert a_numerico(pd.Series(["REPROBADA", "reprobada ", "2.5"])).tolist() == [NOTA_REPROBADA, NOTA_REPROBADA, 2.5]


def test_lista_evaluadas_sin_resenias(tmp_path):
    from src.loss import gt_matrix_pipeline as opcion_6
    gt = tmp_path / "matriz.csv"
    pd.DataFrame({"film_id": ["elvis-2022", "persona", "toy-story-3"],
                  "film_title": ["Elvis (2022)", "Persona", "Toy Story 3 (2010)"]}).to_csv(gt, index=False)
    salida = tmp_path / "pendientes_resenias.csv"
    # Las reseñas de Elvis vienen con otro sufijo de año: igual cuenta como con reseñas.
    assert opcion_6.guardar_evaluadas_sin_resenias(gt, {"elvis", "persona"}, salida) == 1
    assert pd.read_csv(salida)["film_slug"].tolist() == ["toy-story-3"]


def evaluaciones(**filas):
    # {film_id: (afinidad, filtro, excepción, global)} -> DataFrame numérico como el de la importación.
    return pd.DataFrame([{"film_id": film_id, "gt_afinidad_ternura": a, "gt_cols_caos": f,
                          "gt_excepcion_caos": e, "gt_nota_global": g} for film_id, (a, f, e, g) in filas.items()])


def test_validar_evaluaciones_sin_problemas():
    assert validar_evaluaciones(evaluaciones(uno=(8, 2, 0, 7.5), dos=(0, 10, 1, 4)), ids_existentes=["otra"]) == []


def test_validar_evaluaciones_detecta_cada_problema():
    df = evaluaciones(fuera=(11, 2, 0, 7), excepcion=(5, 2, 2, 6), incompleta=(None, 3, 0, 5), vieja=(4, 4, 0, 4))
    df = pd.concat([df, df.iloc[[0]]], ignore_index=True)  # 'fuera' repetida
    avisos = " | ".join(validar_evaluaciones(df, ids_existentes=["vieja"]))
    assert "repetida" in avisos and "fuera de 0-10" in avisos and "excepción distinta de 0 o 1" in avisos
    assert "sin completar" in avisos and "ya tenían evaluación" in avisos
    # Cada aviso nombra las películas afectadas.
    assert avisos.count("fuera") >= 1 and "incompleta" in avisos and "vieja" in avisos


def test_validar_evaluaciones_acepta_solo_nota_global():
    df = pd.DataFrame({"film_id": ["a"], "gt_nota_global": [7.0]})
    assert validar_evaluaciones(df) == []


def test_importar_avisa_y_reemplaza_sin_perder_filas(tmp_path, capsys):
    rutas = config.rutas_perfil("Perfil Uno")._replace(pendientes=tmp_path / "pendientes.csv",
                                                       adicionales=tmp_path / "adicionales.csv")
    evaluaciones(vieja=(1, 1, 0, 1), otra=(2, 2, 0, 2)).to_csv(rutas.adicionales, index=False)
    pd.DataFrame({
        "film_id": ["vieja", "nueva", "pendiente"], "gt_afinidad_ternura": ["9", "12", None],
        "gt_cols_caos": ["3", "4", None], "gt_excepcion_caos": ["0", "1", None], "gt_nota_global": ["8,5", "REPROBADA", None],
    }).to_csv(rutas.pendientes, index=False)

    importar_pendientes_evaluadas(rutas)

    salida = capsys.readouterr().out
    assert "fuera de 0-10: nueva" in salida and "se reemplazan por la nueva: vieja" in salida
    guardadas = pd.read_csv(rutas.adicionales).set_index("film_id")
    assert list(guardadas.index) == ["otra", "vieja", "nueva"]
    assert guardadas.loc["vieja", "gt_nota_global"] == 8.5 and guardadas.loc["nueva", "gt_nota_global"] == NOTA_REPROBADA
    assert pd.read_csv(rutas.pendientes)["film_id"].tolist() == ["pendiente"]


def test_instrucciones_listan_titulo_y_director(tmp_path):
    from src.loss import gt_matrix_pipeline as opcion_6
    from src.loss.instrucciones import generar_instrucciones

    columnas = ["film_id", "film_title", "director"]
    pd.DataFrame([["alien", "Alien", "Ridley Scott"], ["mommy-2014", "Mommy", "Xavier Dolan"]], columns=columnas) \
        .to_csv(tmp_path / "filtrado_a.csv", index=False)
    # La misma película con el año en el título: se prefiere esta versión.
    pd.DataFrame([["alien", "Alien (1979)", "Ridley Scott"]], columns=columnas).to_csv(tmp_path / "filtrado_b.csv", index=False)

    detalles = opcion_6.obtener_detalles_peliculas(tmp_path, ["alien", "mommy", "sin-datos"])
    assert detalles == [("alien", "Alien (1979)", "Ridley Scott"), ("mommy", "Mommy", "Xavier Dolan"),
                        ("sin-datos", None, None)]

    perfil = {"afinidad": {"Ternura": {"descripcion": "x"}}, "restrictivos": {"Caos": {"descripcion": "y"}}}
    texto = generar_instrucciones("Perfil Uno", perfil, detalles)
    assert "- alien — Alien (1979), Ridley Scott\n- mommy — Mommy, Xavier Dolan\n- sin-datos\n" in texto
    assert "mismo orden" in texto
    # Una lista de film_id sueltos sigue funcionando.
    assert "\n- alien\n" in generar_instrucciones("Perfil Uno", perfil, ["alien"])
