"""
Predictor léxico de la etapa 1: qué palabras usan las reseñas de una película.

Los embeddings resumen el sentido de las reseñas, pero se pierden palabras
concretas que pesan en los criterios del perfil (un tipo de humor, una temática,
un recurso narrativo). Por eso la etapa 1 suma, a la regresión sobre el embedding,
una regresión Ridge sobre el TF-IDF del texto de las reseñas de cada película, y
promedia ambas predicciones (src/modelo_reglas.py). En la validación cruzada con las
cuatro Verdades Base mejoró el orden (ρ) y el error (MAE) de la nota global.
"""

from collections import defaultdict

import numpy as np
from scipy import sparse
from sklearn.feature_extraction.text import TfidfVectorizer

from src.normalizacion import canonicalizar_film_id
from src.pooling import TAMANO_PAGINA

# Ridge sobre el TF-IDF: con filas de norma 1, el óptimo quedó casi siempre por debajo de 1.
ALFAS_LEXICO = np.logspace(-2, 1, 16)
# Vocabulario: términos en al menos ~2,4 % de las películas (15 de 631; un vocabulario
# más amplio o con bigramas no mejoró el orden y empeoró el MAE), en menos de la mitad,
# hasta 10 000 términos.
FRACCION_MINIMA_PELICULAS = 0.024
MAXIMA_FRACCION_PELICULAS = 0.5
MAXIMO_TERMINOS = 10000


class ModeloLexico:
    # Predictor lineal de un criterio sobre el TF-IDF (lo arma ajustar_ridge_lexico).
    def __init__(self, coef, intercepto: float, alfa: float):
        self.coef_, self.intercept_, self.alpha_ = coef, intercepto, alfa

    def predict(self, matriz):
        return np.asarray(matriz @ self.coef_).ravel() + self.intercept_


def ajustar_ridge_lexico(matriz, objetivos, alfas=ALFAS_LEXICO) -> list:
    # Regresión Ridge (con intercepto) de cada columna de objetivos (películas x criterios)
    # sobre la matriz TF-IDF, con el alfa de cada criterio elegido dejando una película
    # afuera. Es lo que hace RidgeCV(alphas=alfas) criterio por criterio, pero con la
    # matriz de Gram (películas x películas) en vez de los miles de términos: una sola
    # descomposición sirve a todos los criterios y a todos los alfas, y es ~100 veces más
    # rápido. Devuelve un ModeloLexico por columna.
    matriz = sparse.csr_matrix(matriz, dtype=np.float64)
    objetivos = np.asarray(objetivos, dtype=float)
    media_terminos = np.asarray(matriz.mean(axis=0)).ravel()
    gram = (matriz @ matriz.T).toarray()
    medias_fila = gram.mean(axis=1)
    centrada = gram - medias_fila[None, :] - medias_fila[:, None] + medias_fila.mean()
    autovalores, autovectores = np.linalg.eigh(centrada)
    autovalores = np.maximum(autovalores, 0.0)
    media_y = objetivos.mean(axis=0)
    proyeccion = autovectores.T @ (objetivos - media_y)

    mejor_error = np.full(objetivos.shape[1], np.inf)
    duales = np.zeros_like(objetivos)
    elegidos = np.zeros(objetivos.shape[1])
    for alfa in alfas:
        inversos = 1.0 / (autovalores + alfa)
        dual = autovectores @ (inversos[:, None] * proyeccion)
        diagonal = (autovectores ** 2) @ inversos
        error = np.mean((dual / diagonal[:, None]) ** 2, axis=0)
        mejora = error < mejor_error
        mejor_error[mejora], duales[:, mejora], elegidos[mejora] = error[mejora], dual[:, mejora], alfa

    # De los coeficientes duales (uno por película) a uno por término.
    pesos = np.asarray(matriz.T @ duales) - np.outer(media_terminos, duales.sum(axis=0))
    intercepto = media_y - media_terminos @ pesos
    return [ModeloLexico(pesos[:, j], float(intercepto[j]), float(elegidos[j])) for j in range(objetivos.shape[1])]


def cargar_textos(cliente) -> dict:
    # film_id -> texto de todos los chunks de reseñas de la película, juntos. El
    # orden de los chunks no importa: el TF-IDF solo cuenta palabras.
    coleccion = cliente.get_collection("resenias")
    por_pelicula = defaultdict(list)
    # Por páginas, igual que pooling.cargar_chunks.
    for inicio in range(0, coleccion.count(), TAMANO_PAGINA):
        datos = coleccion.get(include=["documents"], limit=TAMANO_PAGINA, offset=inicio)
        for id_chunk, texto in zip(datos["ids"], datos["documents"]):
            por_pelicula[canonicalizar_film_id(id_chunk.split("::")[0])].append(texto or "")
    return {film_id: " ".join(textos) for film_id, textos in por_pelicula.items()}


def ajustar_vectorizador(documentos) -> TfidfVectorizer:
    # Aprende el vocabulario y el idf con los textos de las películas, sin usar notas.
    # Lanza ValueError si los textos no alcanzan para armar un vocabulario.
    minimo = max(2, round(FRACCION_MINIMA_PELICULAS * len(documentos)))
    vectorizador = TfidfVectorizer(sublinear_tf=True, min_df=minimo, max_df=MAXIMA_FRACCION_PELICULAS,
                                   max_features=MAXIMO_TERMINOS, stop_words="english", dtype=np.float64)
    vectorizador.fit(documentos)
    # Solo sirve para inspeccionar y puede pesar mucho al guardar el modelo.
    vectorizador.stop_words_ = None
    return vectorizador
