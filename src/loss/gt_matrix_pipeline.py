import re
from pathlib import Path

import pandas as pd

from src.config import DIR_FILTRADOS, rutas_perfil
from src.loss.ingest_maestro import filas_evaluadas, leer_csv_editado
from src.loss.instrucciones import generar_instrucciones
from src.loss.matrix import generar_matriz_vacia
from src.normalizacion import canonicalizar_film_id, seleccionar_perfil

ANIO_AL_FINAL = re.compile(r"\(\d{4}\)\s*$")


def obtener_peliculas_con_resenias(directorio_filtrados: Path) -> set:
    # Recorre todos los csv filtrados (todos los lotes, no solo el último)
    # y arma el set de películas que ya tienen reseñas procesadas.
    archivos = list(directorio_filtrados.glob("filtrado_*.csv"))
    if not archivos:
        return set()

    peliculas = set()
    for archivo in archivos:
        df = pd.read_csv(archivo)
        if "film_id" not in df.columns:
            continue
        peliculas.update(canonicalizar_film_id(fid) for fid in df["film_id"].dropna())

    return peliculas


def obtener_detalles_peliculas(directorio_filtrados: Path, film_ids) -> list:
    # Para cada film_id pendiente busca su título y director en los csv filtrados y devuelve
    # (film_id, título, director) en el mismo orden. Si una película aparece con y sin año en
    # el título ("Alien (1979)" y "Alien"), se prefiere la versión con año.
    pendientes = set(film_ids)
    detalles = {}
    for archivo in sorted(directorio_filtrados.glob("filtrado_*.csv")):
        columnas = pd.read_csv(archivo, nrows=0).columns
        if not {"film_id", "film_title"} <= set(columnas):
            continue
        df = pd.read_csv(archivo, usecols=[c for c in ("film_id", "film_title", "director") if c in columnas])
        df["canon"] = [canonicalizar_film_id(fid) if isinstance(fid, str) else None for fid in df["film_id"]]
        df = df[df["canon"].isin(pendientes)].drop_duplicates(["canon", "film_title"])
        for fila in df.to_dict("records"):
            titulo = fila["film_title"] if isinstance(fila["film_title"], str) else None
            director = fila.get("director") if isinstance(fila.get("director"), str) else None
            actual = detalles.get(fila["canon"])
            if actual is None or (titulo and ANIO_AL_FINAL.search(titulo) and not ANIO_AL_FINAL.search(actual[0] or "")):
                detalles[fila["canon"]] = (titulo, director)
    return [(film_id, *detalles.get(film_id, (None, None))) for film_id in film_ids]


def obtener_peliculas_evaluadas(gt_path: Path) -> set:
    # Lee la Verdad Base ya procesada (si existe) y arma el set de
    # películas que ya fueron evaluadas a mano.
    if not gt_path.exists():
        return set()

    df_gt = pd.read_csv(gt_path)
    if "film_id" not in df_gt.columns:
        return set()

    return {canonicalizar_film_id(fid) for fid in df_gt["film_id"].dropna()}


def guardar_evaluadas_sin_resenias(gt_path: Path, peliculas_con_resenias: set, ruta_salida: Path) -> int:
    # Lo inverso de las pendientes de evaluar: películas con nota de Gemini que
    # no tienen reseñas procesadas (o tienen menos del mínimo por película).
    # Solo entrenan la regla global; para la etapa 1 hay que descargar sus reseñas.
    if not gt_path.exists():
        return 0
    df_gt = pd.read_csv(gt_path)
    faltan = df_gt[~df_gt["film_id"].apply(canonicalizar_film_id).isin(peliculas_con_resenias)]
    pd.DataFrame({"film_slug": faltan["film_id"], "titulo": faltan.get("film_title", faltan["film_id"])}).to_csv(
        ruta_salida, index=False, encoding="utf-8")
    return len(faltan)


def main(perfil_elegido=None):
    try:
        nombre_perfil, perfil = seleccionar_perfil(perfil_elegido)
    except (FileNotFoundError, ValueError) as error:
        print(f"[!] Error: {error}")
        return

    rutas = rutas_perfil(nombre_perfil)
    dir_filtrados = DIR_FILTRADOS
    gt_path = rutas.gt

    print(f"Perfil: {nombre_perfil} (archivos en {rutas.carpeta})")
    print("Recolectando películas con reseñas procesadas...")
    peliculas_con_resenias = obtener_peliculas_con_resenias(dir_filtrados)

    if not peliculas_con_resenias:
        print(f"[!] No se encontraron csv 'filtrado_*.csv' en {dir_filtrados}")
        print("Ejecuta primero el pipeline ETL (opción 2) y genera reseñas filtradas.")
        return

    print("Cruzando contra la Verdad Base actual...")
    peliculas_evaluadas = obtener_peliculas_evaluadas(gt_path)

    # Álgebra de conjuntos: reseñas procesadas menos las ya evaluadas = pendientes.
    # canonicalizar_film_id() ya se aplicó a ambos lados, así que una misma
    # película nunca queda contada dos veces por culpa del sufijo de año.
    peliculas_pendientes = peliculas_con_resenias - peliculas_evaluadas

    print("\n| -- Estado de evaluación -- |")
    print(f"Películas con reseñas procesadas: {len(peliculas_con_resenias)}")
    print(f"Películas ya evaluadas (Verdad Base): {len(peliculas_evaluadas)}")
    print(f"Películas pendientes de evaluar: {len(peliculas_pendientes)}")
    sin_resenias = guardar_evaluadas_sin_resenias(gt_path, peliculas_con_resenias, rutas.sin_resenias)
    if sin_resenias:
        print(f"Películas evaluadas sin reseñas suficientes: {sin_resenias} "
              f"(lista para el scraper en {rutas.sin_resenias.name})")

    if not peliculas_pendientes:
        print("\nNo hay películas pendientes. La Verdad Base está al día.")
        return

    print("\nPelículas pendientes:")
    for film_id in sorted(peliculas_pendientes):
        print(f"  - {film_id}")

    if rutas.pendientes.exists():
        sin_importar = int(filas_evaluadas(leer_csv_editado(rutas.pendientes)).sum())
        if sin_importar:
            print(f"\n[!] {rutas.pendientes.name} tiene {sin_importar} película(s) ya evaluadas que aún no se "
                  "importan. No se sobrescribe: ejecuta primero el módulo 5 para importarlas.")
            return

    # Plantilla con las columnas correctas (según los filtros/afinidades
    # del perfil elegido) para facilitar la evaluación de lo pendiente.
    plantilla = generar_matriz_vacia(perfil)
    plantilla_pendientes = pd.DataFrame({"film_id": sorted(peliculas_pendientes)})
    for columna in plantilla.columns:
        if columna != "film_id":
            plantilla_pendientes[columna] = pd.NA

    rutas.carpeta.mkdir(parents=True, exist_ok=True)
    plantilla_pendientes.to_csv(rutas.pendientes, index=False, encoding="utf-8")
    detalles = obtener_detalles_peliculas(dir_filtrados, sorted(peliculas_pendientes))
    rutas.instrucciones.write_text(generar_instrucciones(nombre_perfil, perfil, detalles), encoding="utf-8")
    print(f"\nPlantilla para evaluación guardada en: {rutas.pendientes}")
    print(f"Instrucciones para evaluar con Gemini guardadas en: {rutas.instrucciones}")
    print("Pega su respuesta en la plantilla (al menos gt_nota_global) y ejecuta el módulo 5 "
          "para sumarla a la Verdad Base.")


if __name__ == '__main__':
    main()
