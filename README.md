<h1 align="center">Motor de Recomendación Semántica Multiperfil</h1>

<img src="https://img.shields.io/badge/version-1.0.0-blue" alt="version">

[![Last Commit](https://img.shields.io/github/last-commit/jonathanurrutiat-wq/motor-de-recomendacion-semantica-multiperfil/main-dev?style=flat-square&logo=github&color=blue&cache_bust=1)](https://github.com/jonathanurrutiat-wq/motor-de-recomendacion-semantica-multiperfil/tree/main-dev)

## **Premisa**
### "motor-de-recomendacion-semantica-multiperfil"


Este proyecto consiste en el desarrollo de un sistema híbrido de recomendación cinematográfica diseñado para superar las limitaciones de los algoritmos de filtrado colaborativo tradicionales. En lugar de basarse en metadatos genéricos o calificaciones numéricas masivas, el sistema evalúa obras cinematográficas analizando semánticamente cientos de reseñas críticas (texto libre) y contrastándolas contra un perfil de usuario dinámico y estructurado en lenguaje natural.
La arquitectura es genérica: el modelo no está rígidamente programado para un solo usuario, sino que recibe el "Perfil Cinéfilo" como una entrada de datos (input), permitiendo procesar las preferencias de múltiples usuarios (Multiperfil).

## **Documentación**

* [`docs/informe/informe.pdf`](docs/informe/informe.pdf): informe del pipeline completo, con la estrategia elegida y la descartada en cada paso, un ejemplo guiado (*Manhattan*), cómo ejecutarlo, resultados con tablas y gráficos, observaciones y pasos propuestos. Los datos que necesitan la base de embeddings (predicciones por película, ejemplo guiado y curva de aprendizaje) los calcula `docs/informe/calculos.py`: el workflow de análisis lo corre con e5 al lanzarlo a mano con la opción *calcular también los datos del informe*, y los deja en `informe/` dentro de la carpeta del análisis. Se copian a `docs/informe/datos/` junto con los archivos del análisis de cada modelo, y el informe se regenera con `python docs/informe/figuras.py`, `python docs/informe/tablas.py` y `latexmk -pdf informe.tex` desde `docs/informe/`.

## **¿Cómo ejecutar el programa?**

* Instalar las dependencias (idealmente dentro de un entorno virtual):
    `pip install -r requirements.txt`

* (Opcional) Para partir con un perfil ya armado, copiar `src/db/profiles/perfiles.ejemplo.json` como `src/db/profiles/perfiles.json`. Contiene el perfil de Ignacio Araya, el mismo con que se evaluó `src/loss/perfil_ignacio_araya/dataset_maestro.csv` y con que se generaron los embeddings incluidos en el repositorio.

* Desde la raíz del repositorio, ejecutar:
    `python src/main.py`

    Las rutas se resuelven relativas a los archivos del proyecto, así que también funciona desde cualquier otro directorio indicando la ruta completa a `src/main.py`.

* Variables de entorno opcionales (se definen antes de ejecutar, ej. `MODELO_EMBEDDINGS=... python src/main.py`):

    * `MODELO_EMBEDDINGS`: modelo de embeddings. Por defecto `intfloat/multilingual-e5-base`, que predice y ordena mejor que el anterior (`sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`) a cambio de ser unas 3 veces más lento. Cada modelo guarda sus embeddings en su propia carpeta (`src/db/embeddings/chroma_<modelo>/`; MiniLM conserva `chroma/`), así que cambiar de modelo no mezcla vectores: para volver a MiniLM y a la base incluida en el repositorio basta con `MODELO_EMBEDDINGS=sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`.
    * `MAX_RESENIAS_POR_PELICULA`: reseñas con más likes que se toman de cada película (por defecto 100; con 100 o 200 los modelos rinden igual).
    * `POOLING_RESENIAS`: cómo se resumen las reseñas de cada película, `media` (por defecto) o `pXX`, el percentil XX de cada dimensión del embedding (ej. `p90`). El modelo entrenado recuerda con cuál se entrenó.
    * `RASGOS_DESCRIPCION`: con `1` (por defecto), todos los filtros y afinidades reciben rasgos de similitud con las reseñas (fracción de chunks muy parecidos a su descripción y percentil 90 de esa similitud); con `0`, solo los criterios que tienen `frases_resenia`. Requiere haber ejecutado la opción 3 para el perfil; si no, el modelo se entrena sin esos rasgos y avisa.
    * `PESO_LEXICO`: peso (0 a 1) del predictor léxico de la etapa 1, un Ridge sobre el TF-IDF del texto de las reseñas de cada película que se promedia con el de embeddings. Por defecto `0.6`; entre 0,5 y 0,7 el resultado fue casi igual en los cuatro perfiles. Con `0` no se carga el texto de las reseñas ni se usa el predictor léxico (la etapa 1 queda como en las versiones anteriores a la 1.4.12). El modelo guardado recuerda el peso con que se entrenó.

* Embeddings con e5: generarlos en CPU (opciones 2 a 4, o la 9) tarda varias horas. El workflow de análisis publica la base ya generada en el release en borrador `datos-resenas` (visible solo para quienes tienen permiso de escritura) como `embeddings-multilingual-e5-base-100-<huella>.zip`. Para usarla, poner el `reviews.db` del mismo release en `src/db/raw/` y descomprimir el zip en la raíz del repositorio: crea `src/db/embeddings/chroma_multilingual-e5-base/` y el csv filtrado correspondiente en `src/db/filtered/result/`. Las opciones 2 y 4 reconocen que ya están procesados y no los duplican.

## **Guía del menú principal**

<small>*Nota: cada opción depende de que las anteriores ya se hayan corrido al menos una vez (ej. no se puede entrenar el modelo sin haber generado los embeddings y el Ground-truth antes). Si hay más de un perfil guardado, las opciones 5 a 8 preguntan cuál usar (la 9, una sola vez) y leen y escriben solo en la carpeta de ese perfil, `src/loss/perfil_<nombre>/`, así que para cambiar de perfil no hay que mover archivos.*</small>

* **1) Gestionar perfiles cinéfilos.**
    Abre el menú de `profiles.py` para crear un perfil nuevo, o editar/eliminar uno existente (filtros restrictivos y afinidades). Se guarda en `perfiles.json`.

* **2) Ejecutar pipeline ETL (filtrar CSVs crudos).**
    Corre `filter.py` sobre los archivos crudos de `db/raw/` (extraídos desde Letterboxd) y guarda el resultado en `db/filtered/result/`. Omite los que ya fueron filtrados y no han cambiado.

    * `.csv` (formato de `extract.ipynb`): limpia texto, descarta reseñas vacías o sin contenido real, y convierte la calificación en estrellas a un número.
    * `reviews.db` (base SQLite del scraper, con tablas `films` y `reviews`): exporta, de las películas con al menos 20 reseñas, hasta 200 reseñas de al menos 100 caracteres por película, priorizando las con más likes. Los tres valores son constantes al inicio de `filter.py`. La base pesa más de 100 MB y no está en el repositorio: se descarga aparte y se deja en `src/db/raw/reviews.db`.

* **3) Generar embeddings de un perfil.**
    Pide el nombre de un perfil ya creado y genera los vectores semánticos de sus filtros y afinidades (`procesing_profiles.py`), persistiéndolos en la colección `perfiles` de ChromaDB. Cada filtro y afinidad se vectoriza solo con su nombre y descripción; cada excepción tiene su propio vector. Reemplaza por completo los embeddings anteriores de ese perfil y ofrece eliminar los de perfiles que ya no existen. Solo vectoriza los textos del perfil (unas decenas, cortos), así que tarda mucho menos que las opciones 2 a 4, que vectorizan las reseñas (horas en CPU). Hay que ejecutarla una vez por perfil y repetirla cada vez que se edite el perfil: la opción 7 compara el texto actual de cada criterio con su embedding guardado y, si no coinciden, omite ese criterio y avisa.

* **4) Generar embeddings de los lotes de reseñas pendientes.**
    Toma todos los `.csv` filtrados de `db/filtered/result/` que todavía no están en ChromaDB, chunkea el texto de cada reseña y genera sus embeddings (`procesing_reviews.py`), guardándolos en la colección `resenias`. Cada chunk se identifica como `pelicula::lote::review_N::chunk_M`, así que reseñas de lotes distintos no se pisan. De cada fuente (ej. `reviews.db`) solo se usa el filtrado más reciente, que trae todas sus reseñas: los chunks que ya estaban vectorizados en el lote anterior se reutilizan, solo se codifican los nuevos, y el lote anterior se elimina de la colección (`embeddings_previos.py`). Chroma no libera el espacio de lo eliminado: para achicar la base, cerrar el programa y correr `python src/compactar_chroma.py`.

* **5) Cargar Ground-truth.**
    Pide el perfil y lee los archivos de su carpeta `src/loss/perfil_<nombre>/`: `dataset_maestro.csv` (opcional; las notas que evaluó Gemini para un grupo de películas según el perfil) y `evaluaciones_adicionales.csv`. Los limpia y normaliza y genera en la misma carpeta `matriz_perdida.csv`, el archivo liviano que usan las opciones 6, 7 y 8. Si el perfil no tiene `dataset_maestro.csv`, la matriz se arma solo con `evaluaciones_adicionales.csv`; si no tiene ninguno de los dos, avisa dónde dejarlos. Las columnas se asocian a los filtros y afinidades del perfil elegido: cada uno se busca en la planilla por su campo `encabezado` (la abreviatura usada al evaluar, ej. `"Insoport."`) o, si no lo tiene, por su nombre. La nota global se lee de la columna `Global`, y un asterisco junto al puntaje de un filtro (ej. `0*`) se guarda como excepción aplicada en la columna `gt_excepcion_*`. Además importa las películas ya evaluadas en `pendientes_evaluar.csv` (las que tienen `gt_nota_global`): las mueve a `evaluaciones_adicionales.csv`, que se suma a la Verdad Base en cada ejecución (todo dentro de la carpeta del perfil). Al importar avisa, sin detener la importación ni cambiar los datos, si hay puntajes fuera de 0-10, excepciones distintas de 0 o 1, criterios sin completar, películas repetidas o evaluaciones que reemplazan a una anterior.

* **6) Revisar películas pendientes de evaluar.**
    Compara las películas que ya tienen reseña procesada contra las que ya están en `matriz_perdida.csv`, y muestra cuáles todavía no tienen nota de Gemini. Pide el perfil y genera en su carpeta:

    * `pendientes_evaluar.csv`: plantilla con una fila por película pendiente y una columna por filtro, excepción (`gt_excepcion_*`, 1 si la excepción del filtro aplica), afinidad y nota global. Se puede editar en Excel (se aceptan `;` como separador y coma decimal).
    * `instrucciones_evaluacion.md`: instrucciones para pedirle a Gemini la evaluación con el mismo criterio de la Verdad Base (descripción de cada filtro y afinidad, excepciones, regla global y formato de respuesta en CSV con las columnas de la plantilla). La lista de películas trae `film_id` — título, director (tomados de las reseñas filtradas) y pide una fila por película en el mismo orden. Su respuesta se pega en la plantilla.
    * `pendientes_resenias.csv`: películas ya evaluadas que todavía no tienen reseñas procesadas. Es uno por perfil, porque cada perfil puede tener evaluadas películas distintas.

    Si la plantilla tiene evaluaciones aún sin importar, no la sobrescribe. En `docs/instrucciones_evaluacion.md` hay una versión de estas instrucciones para el perfil de ejemplo.

* **7) Entrenar modelo predictivo (modelo de reglas).**
    Entrena el modelo de reglas en dos etapas (`src/modelo_reglas.py`), que funciona con cualquier perfil sin importar cuántos filtros y afinidades tenga:

    * Etapa 1: a partir de las reseñas de cada película (el promedio de sus embeddings, o el percentil que indique `POOLING_RESENIAS`), predice con una regresión Ridge el puntaje 0-10 de cada filtro y afinidad y si aplica la excepción de cada filtro. Cada filtro y afinidad recibe además cuántas reseñas se parecen mucho a su descripción y, si las tiene, a cada una de sus `frases_resenia` (si ningún criterio tiene frases, los rasgos se agregan al embedding sin ponderar; si alguno las tiene, se ponderan; ver `RASGOS_DESCRIPCION`). Además, cada criterio suma una segunda predicción: una regresión Ridge sobre el TF-IDF del texto de todas las reseñas de la película (`src/lexico.py`), y las dos predicciones se promedian (60 % la léxica, ver `PESO_LEXICO`). Con el predictor léxico, en las cuatro Verdades Base el ρ medio pasó de 0,864 a 0,892 y el MAE de 0,959 a 0,896 (1.4.12).
    * Etapa 2: calcula la nota global con la forma de la regla global, siguiendo la cadena **afinidad ← filtro ← excepción**: nota base con un peso por afinidad, menos un descuento por cada filtro que supera su umbral cuando su excepción no aplica. Pesos, umbrales y descuentos se aprenden de la Verdad Base.

    Informa el desempeño con validación cruzada (películas que el modelo no vio al entrenar): ρ de Spearman (qué tan parecido es el orden de las películas al de Gemini, la métrica principal), NDCG@10, precisión@10 y el error de la nota (MAE). Muestra las reglas aprendidas y guarda el modelo (junto con el vocabulario del predictor léxico) en `src/loss/perfil_<nombre>/modelo_reglas_<modelo>.joblib`. Con e5 ordena bastante mejor que la regresión lineal que usaban las versiones anteriores (ρ 0,67 contra 0,55), que la opción 9 sigue calculando como comparación.

    Si el embedding guardado de un criterio no coincide con el perfil (se editó `perfiles.json` después de la opción 3), la opción 7 omite ese criterio y avisa con un mensaje que pide volver a ejecutar la opción 3 (le pasó a los cinco filtros de Ignacio el 27-11-2026). Los resultados de una corrida con avisos no son comparables con los de una sin ellos: antes de leer las métricas, conviene comprobar que aparezcan los 10 criterios en "Rasgos de similitud con las reseñas".

* **8) Recomendar películas según el perfil.**
    Pide el perfil y carga el modelo que la opción 7 guardó para él (con el perfil, el pooling, las frases de reseña, los umbrales y el vocabulario léxico con que se entrenó) para estimar una nota a todas las películas con reseña procesada (tanto a las que ya evaluó Gemini, para comparar, como a las nuevas que todavía no tienen nota). Muestra todo en un único ranking ordenado de mayor a menor nota estimada. Si el modelo guardado se entrenó con otro perfil, lo rechaza y avisa.

* **9) Ejecutar todo y generar datos de análisis.**
    Pregunta el perfil una sola vez y ejecuta las opciones 2 a 8 en orden, sin más preguntas, mostrando cada paso con su duración (`src/analisis.py`). No borra datos: si hay chunks con formato antiguo o embeddings de perfiles huérfanos, solo lo informa (se limpian desde las opciones 3 y 4). Además evalúa el modelo con validación cruzada de 5 particiones (error sobre películas que el modelo no vio al entrenar) y lo compara con una línea base que predice siempre el promedio, con una regresión Ridge y con el **modelo de reglas en dos etapas** (`src/modelo_reglas.py`), que se arma desde el perfil para cualquier cantidad de filtros y afinidades:

    * *Etapa 1*: predice el puntaje 0–10 de cada filtro y afinidad, y si aplica cada excepción, desde el embedding promedio de las reseñas y, con `PESO_LEXICO` mayor que 0, también desde el TF-IDF de su texto (usa las columnas por criterio de la Verdad Base, no solo la nota global).
    * *Etapa 2*: calcula la nota global con una regla simple, `nota = base + Σ peso·afinidad − Σ desplome·[filtro > umbral y su excepción no aplica]`, con pesos, umbrales y desplomes aprendidos de la Verdad Base. Tiene `1 + afinidades + 2 × filtros` parámetros (16 con 5 afinidades y 5 filtros) y se informa como reglas legibles. Opcionalmente (`usar_pisos`, `usar_corrupcion` en `ReglaGlobal`) admite pisos por afinidad y corrupción de afinidades, pero en validación cruzada no mejoraron la precisión (MAE 0,293 con 31 parámetros contra 0,294 con 16), así que están desactivados. Con los mismos 16 parámetros, la regla supera a una regresión lineal sobre los puntajes (MAE 0,294 contra 0,333).

    Guarda los resultados en `analisis/<fecha_hora>/`:

    * `resumen.md` y `resumen.json`: datos usados, métricas (entrenamiento, validación cruzada, Ridge y línea base), variables con más peso, películas peor predichas, mejores candidatas y tiempos.
    * `peliculas.csv`: una fila por película con su número de chunks, su similitud con cada término del perfil, la nota de Gemini, la del modelo y el error en validación cruzada.
    * `pesos.csv`: peso de cada variable del modelo (con las similitudes estandarizadas, así que son comparables entre sí).
    * `similitud_perfil.csv`: similitud entre los términos del perfil.
    * `ranking.csv`: ranking completo de recomendaciones, con la nota de la regresión lineal y la del modelo de reglas.
    * `reglas.json`: reglas y parámetros aprendidos por el modelo de reglas, con sus métricas por etapa y por criterio.
    * `pooling.csv`: comparación, con el modelo de reglas y validación cruzada, de formas de resumir los chunks de reseñas de cada película (`src/pooling.py`): promedio, percentil 50, 75, 90 o 95 de cada dimensión del embedding, o promedio más los percentiles 50/75/90/máximo de la similitud de los chunks con cada término del perfil; cada una con las 50, 100 o todas las reseñas con más likes, con 10 repeticiones de la validación cruzada. No requiere recalcular embeddings. La opción 9 usa como métrica principal ρ de Spearman (qué tan parecido es el orden de las películas al de Gemini), e informa además NDCG@10, precisión@10 y el error de la nota (MAE).

    La opción 9 también se puede ejecutar en GitHub Actions con el workflow `.github/workflows/analisis.yml`, útil cuando no se tiene GPU o no se puede descargar el modelo de embeddings. Toma las reseñas del `.zip` adjunto al release en borrador `datos-resenas` (un borrador solo lo ven quienes tienen permiso de escritura en el repositorio), usa `perfiles.ejemplo.json` como perfil (Ignacio Araya, con los datos de `src/loss/perfil_ignacio_araya/`), parte de una base de embeddings vacía y publica la carpeta `analisis/` y el log completo en la rama `resultados-analisis`. Se lanza desde la pestaña *Actions* ("Run workflow", una vez que el archivo esté en la rama principal), al modificar el propio archivo del workflow, el perfil de ejemplo, el `dataset_maestro.csv` de Ignacio o el código de análisis (`analisis.py`, `modelo_reglas.py`, `pooling.py`). Corre en paralelo con tres modelos de embeddings (MiniLM, mpnet-base y e5-base). La primera vez tarda cerca de una hora (casi todo en generar los embeddings); los embeddings quedan en el caché de Actions, así que las siguientes corridas tardan unos minutos mientras no cambien las reseñas ni `filter.py`, `procesing_reviews.py` o `config.py`.

* **10) Salir.**
    Cierra el programa.

## **Librerias Utilizadas**

<small>*Nota: Se recomienda instalar un entorno virtual*</small>

* <code><b><span style="font-size:1.3em;">sentence-transformers</span></b></code>
* <code><b><span style="font-size:1.3em;">langchain_core.documents</span></b></code>
* <code><b><span style="font-size:1.3em;">chromadb</span></b></code> 
* <code><b><span style="font-size:1.3em;">numpy</span></b></code> 
* <code><b><span style="font-size:1.3em;">Semchunk</span></b></code> 
* <code><b><span style="font-size:1.3em;">pandas</span></b></code> 
* <code><b><span style="font-size:1.3em;">scikit-learn</span></b></code> 
* <code><b><span style="font-size:1.3em;">torch</span></b></code> 


## **Distribución de directorios**
<pre><code><i><span style="color: #00fed4ed;">Cómo se organiza el código?</span></i></code></pre>

* <code><b><span style="color: #23c523d4;">src/</span></b></code>: Directorio principal del código fuente. Contiene las funcionalidades clave del programa y la lógica central del mismo.

    * <code><b><span style="color: #23c523d4;">db/</span></b></code>: Módulo destinado al manejo de la base de datos del sistema.
        
        * <code><b><span style="color: #23c523d4;">filtered/</span></b></code>:
            
            * <code><b><span style="color: #23c523d4;">result/</span></b></code>: Directorio donde se almacenan los archivos (`.csv`) ya procesados, limpios y listos para trabajar.

            * <code><b><span style="color: #009dff;">filter.py</span></b></code>: Contiene la lógica general de filtrado y limpieza de los archivos .csv de la base de datos.
        
        * <code><b><span style="color: #23c523d4;">raw/</span></b></code>: Carpeta donde se almacenan los archivos .csv crudos extraídos desde letterboxd.

        * <code><b><span style="color: #009dff;">extract.ipynb</span></b></code>: Archivo encargado de extraer reseñas de letterboxd y serializarlas.

        * <code><b><span style="color: #23c523d4;">embeddings/</span></b></code>: Carpeta donde se persisten los vectores generados a partir de los perfiles y las reseñas.

            * <code><b><span style="color: #23c523d4;">chroma/</span></b></code>: Base de datos vectorial (ChromaDB) con las colecciones `perfiles` y `resenias`, generadas por `procesing_profiles.py` y `procesing_reviews.py` respectivamente, con el modelo MiniLM.

            * <code><b><span style="color: #23c523d4;">chroma_&lt;modelo&gt;/</span></b></code>: Lo mismo para cualquier otro modelo de embeddings, como el por defecto (`chroma_multilingual-e5-base/`). No se sube al repositorio.

    * <code><b><span style="color: #23c523d4;">loss/</span></b></code>: Módulo dedicado a construir y supervisar el entrenamiento del modelo matemático.
        
        * <code><b><span style="color: #009dff;">gt_matrix_pipeline.py</span></b></code>: Despachador de datos que administra la ingesta de archivos procesados y utiliza álgebra de conjuntos para garantizar evaluaciones únicas.

        * <code><b><span style="color: #009dff;">ingest_maestro.py</span></b></code>: Encargado de preparar el archivo maestro de ground-truth para el sistema de recomendación. Lee el dataset, normaliza los títulos de las películas para crear identificadores más adecuados y convierte las métricas de evaluación a valores numéricos.
        
        * <code><b><span style="color: #009dff;">matrix.py</span></b></code>: Motor generador de la matriz de Verdad base, extrae la topología de los perfiles de usuario para crear el tensor objetivo ($Y$) contra el cual el Perceptrón Multicapa validará sus predicciones.

        * <code><b><span style="color: #23c523d4;">perfil_&lt;nombre&gt;/</span></b></code>: Una carpeta por perfil (`perfil_ignacio_araya/`, `perfil_matias_fuentes/`, `perfil_valentina_soto/` y `perfil_camila_rojas/`), con el nombre del perfil sin tildes, en minúsculas y con `_` (`rutas_perfil()` en `config.py`). Guarda su Verdad Base y su modelo, y las opciones 5 a 8 solo leen y escriben ahí:
            * `dataset_maestro.csv`: (opcional) archivo de ground-truth evaluado a mano, insumo de `ingest_maestro.py`. Hoy solo lo tiene Ignacio.
            * `evaluaciones_adicionales.csv`: evaluaciones de Gemini que se suman a la Verdad Base.
            * `evaluaciones_adicionales.sin_calibrar.csv` (en Ignacio, también `dataset_maestro.sin_calibrar.csv`) y `reevaluacion_hydrogen.json`: respaldo con las notas antiguas de las 190 originales y registro de las 189 reevaluadas con Hydrogen (ver 1.4.9 y 1.4.11). `calibracion_desplazamiento.json` (solo Matías y Valentina) describe el desplazamiento que se les aplicó antes de reevaluar. El código no lee ninguno de los tres.
            * `pendientes_evaluar.csv` e `instrucciones_evaluacion.md`: plantilla e instrucciones para evaluar con Gemini las películas pendientes (opción 6). La opción 5 mueve las filas evaluadas a `evaluaciones_adicionales.csv` y deja la plantilla solo con el encabezado.
            * `pendientes_resenias.csv`: películas evaluadas sin reseñas procesadas, una lista por perfil.
            * `matriz_perdida.csv`: <i>(generado)</i> salida normalizada de `ingest_maestro.py`, usada como Verdad Base para comparar contra las predicciones del modelo.
            * `modelo_reglas_<modelo>.joblib`: <i>(generado)</i> modelo guardado por la opción 7.
            * `evaluacion_gemini_<perfil>.csv`: (solo Matías, Valentina y Camila) evaluación de Gemini con que se armó el perfil; el código no lo lee.

    * <code><b><span style="color: #009dff;">main.py</span></b></code>: Archivo principal del programa, orquesta el resto de los módulos a través de un menú central.

    * <code><b><span style="color: #009dff;">profiles.py</span></b></code>: Encargado de crear, editar y eliminar perfiles cinéfilos de usuario, guardándolos en `perfiles.json`.

    * <code><b><span style="color: #009dff;">visuals.py</span></b></code>: Centraliza los menús de texto que se muestran por consola, tanto los de `main.py` como los de `profiles.py`.

    * <code><b><span style="color: #009dff;">procesing_profiles.py</span></b></code>: Genera los chunks y embeddings de un perfil cinéfilo puntual (recibido por nombre) y los persiste en ChromaDB.

    * <code><b><span style="color: #009dff;">procesing_reviews.py</span></b></code>: Genera los chunks y embeddings de los lotes de reseñas filtradas que aún no están vectorizados y los persiste en ChromaDB.

    * <code><b><span style="color: #009dff;">embeddings_previos.py</span></b></code>: Reutiliza los embeddings ya calculados al vectorizar una versión nueva de la base de reseñas: solo se codifican los chunks cuyo texto no está en ChromaDB.

    * <code><b><span style="color: #009dff;">compactar_chroma.py</span></b></code>: Copia la base de ChromaDB del modelo actual a una base nueva para liberar el espacio de los chunks eliminados (se corre aparte, con el programa cerrado).

    * <code><b><span style="color: #009dff;">normalizacion.py</span></b></code>: Funciones compartidas para normalizar y comparar el `film_id` entre las distintas fuentes de datos del proyecto (reseñas vs. ground-truth).

    * <code><b><span style="color: #009dff;">config.py</span></b></code>: Archivo de configuración centralizada del proyecto: nombre del modelo de embeddings y todas las rutas del proyecto.

    * <code><b><span style="color: #009dff;">scoring.py</span></b></code>: Entrena el modelo de reglas contra la Verdad Base del perfil y lo guarda en `src/loss/perfil_<nombre>/modelo_reglas_<modelo>.joblib` (opción 7), junto con la versión de scikit-learn con que se entrenó. Conserva la regresión lineal anterior, que la opción 9 usa como comparación.

    * <code><b><span style="color: #009dff;">lexico.py</span></b></code>: Predictor léxico de la etapa 1: carga el texto de las reseñas de cada película desde ChromaDB, arma el TF-IDF y ajusta una regresión Ridge por criterio con el alfa elegido dejando una película afuera. `modelo_reglas.py` promedia su predicción con la del embedding.

    * <code><b><span style="color: #009dff;">recommend.py</span></b></code>: Carga el modelo entrenado y genera el ranking de recomendaciones. Avisa si la versión de scikit-learn instalada no es la del entrenamiento.

* <code><b><span style="color: #23c523d4;">perfiles.json</span></b></code>: <i>(en `src/db/profiles/`)</i> Almacena los perfiles cinéfilos creados desde `profiles.py`. Se versiona en el repositorio (desde el 12-11-2026).



## **Cambios pendientes**

<small>*Nota: salen del informe (`docs/informe/informe.pdf`, versión 1.4 del 26-09-2026; secciones 5.2, 6 y 7). El estado de cada punto se contrastó con el changelog hasta la versión 1.4.12; el punto 2 se actualizó con las corridas de los cuatro perfiles del 24-10-2026 y con las 60 películas nuevas del 11-11-2026 (resultados de Matías, Valentina y Camila del 12-11-2026) y con Ignacio entrenado con las mismas 190 películas que los otros tres (17-11-2026) y con las 442 películas nuevas de los cuatro perfiles (27-11-2026) y con la reevaluación de las 190 originales de Matías y Valentina y, después, de Ignacio y Camila (28-11-2026) y con el predictor léxico de la etapa 1 (28 y 29-11-2026).*</small>

### Pasos propuestos

1. **Agregar películas que disgustan** — *parcialmente hecho (1.4.2).*

    Evaluar con Gemini entre 30 y 50 películas que la persona rechaza o le resultan indiferentes, eligiendo a propósito casos de cada filtro (en especial *Camaradería Masculina Rancia*). Así se amplía el rango de notas, los filtros tienen ejemplos positivos y el ρ es más informativo. Conviene descargar sus reseñas con el scraper antes de evaluarlas. En la 1.4.2 se agregaron 20 películas; *Camaradería* subió de 1 a 3 películas con puntaje ≥ 6, todavía muy pocas para aprenderla.

2. **Evaluar los perfiles adicionales** — *hecho pero se tiene que volver a hacer cambiando la verdad base para todos los perfiles.*

    Es la premisa del proyecto (multiperfil) y lo más barato de escalar: los embeddings de reseñas no dependen del perfil, así que un perfil nuevo solo necesita su JSON y la evaluación de Gemini de las mismas películas (la opción 3 vectoriza el perfil para los rasgos de similitud de sus criterios; sin ella el modelo se entrena sin esos rasgos). En `perfiles.json` hay tres perfiles más con gustos contrastantes, cada uno con 5 afinidades, 5 filtros, `encabezado` y `regla_global`: *Matías Fuentes* (acción), *Valentina Soto* (comedia) y *Camila Rojas* (terror).

    **Aclaración sobre Ignacio Araya.** Su Verdad Base ya no es la de los otros tres perfiles: después de esa corrida se evaluaron con Gemini las 58 candidatas del paso 3 (con las instrucciones que genera la opción 6) y pasó de 130 a 188 películas (187 con reseñas; falta *Nickel Boys*). Matías, Valentina y Camila siguen con las 130. Por eso la tabla trae dos filas de Ignacio: la de 130 es la línea base y la única comparable con los otros tres perfiles; la de 188 no lo es.

    Además, las 58 se evaluaron en otra sesión de Gemini y con otra escala en los filtros: el porcentaje de películas con puntaje 0 bajó de 77 % a 7 % en *Camaradería Masculina Rancia* y de 58 % a 3 % en *Caos Asfixiante*, y la desviación de la nota global es 1,40 en las 58 contra 2,04 en las 130 anteriores. Con la Verdad Base ampliada, la regla aprendida dice "si *Caos Asfixiante* supera 0,0, resta hasta 0,54 puntos" y el ρ baja de 0,735 a 0,686. Cambiaron a la vez las películas y la calibración, así que la caída no se puede atribuir al método ni a las películas nuevas. Para separarlos hay que evaluar las 188 en una misma sesión (ver "Qué rehacer", más abajo).

    Se evaluaron con Gemini las mismas 130 películas de *Ignacio Araya* (con las instrucciones de la opción 6; los archivos de cada perfil quedaron en `src/loss/perfil_<nombre>/`) y se entrenó cada perfil sin frases de reseña (e5-base, pooling media, 129 películas con reseñas, 10 repeticiones de validación cruzada):

    | Perfil | ρ | NDCG@10 | Precisión@10 | MAE | R² | Nota global (media ± desv.) |
    |---|---|---|---|---|---|---|
    | Camila Rojas | **0,828** ± 0,011 | 0,873 | 0,350 | 0,400 | 0,655 | 8,22 ± 0,86 |
    | Ignacio Araya (130 películas) | **0,735** ± 0,012 | 0,960 | 0,330 | 0,973 | 0,493 | 8,05 ± 2,04 |
    | *Ignacio Araya (188 películas, ver aclaración)* | **0,686** ± 0,010 | 0,937 | 0,230 | 0,967 | 0,443 | 8,01 ± 1,86 |
    | Matías Fuentes | **0,639** ± 0,014 | 0,877 | 0,630 | 0,330 | 0,348 | 8,42 ± 0,56 |
    | Valentina Soto | **0,533** ± 0,027 | 0,847 | 0,210 | 0,385 | 0,338 | 8,62 ± 0,62 |

    Lectura:

    * El ρ es la métrica para comparar perfiles. El MAE, el R² y el NDCG dependen de cuán abierto sea el rango de notas (la de Ignacio llega a 2,0 y las de los otros tres empiezan entre 6,2 y 6,5), y la precisión@10 es inestable por los empates en el tope.
    * El método funciona bien con *Camila* e *Ignacio* y peor con *Matías* y *Valentina*. Una explicación compatible, no demostrada: las 130 películas son favoritas de Ignacio (cine de autor), así que casi ninguna tiene altas las afinidades principales de Matías o Valentina. Gemini puntuó sobre todo la calidad general de la película (notas entre 6 y 10, media cercana a 8,5) y el modelo aprendió casi una sola variable: en *Matías* la nota base depende de *Mundo Inmersivo* y *Carisma* (Coreografía de Acción Física pesa 0,05) y en *Valentina* casi solo de *Timing y Química Actoral* (Ingenio Verbal pesa 0,02), aunque el perfil declara esas afinidades como las más importantes.
    * Con *Valentina*, la regla de la etapa 2 no supera a una regresión lineal sobre los puntajes reales (MAE 0,22 contra 0,19); con *Ignacio* sí (0,36 contra 0,41).
    * Como los cuatro perfiles tienen 5 + 5 criterios, la regla genérica solo se probó con otra cantidad de criterios con datos sintéticos (1.4.10: de 1 a 6 afinidades y de 1 a 5 filtros, en la regla y en el modelo completo); falta probarla con un perfil real que los tenga.
    * Por confirmar: con qué versión de las instrucciones se evaluó la Verdad Base de Ignacio. Si no fue la actual, la comparación con los otros tres no es del todo pareja.

    **Qué rehacer.** La Verdad Base de los cuatro perfiles con instrucciones nuevas, para que Gemini se base en el perfil y no en la calidad de la película:

    * Indicar que la nota global refleja cuánto le gustaría la película a ese perfil, aunque sea una obra maestra; que use todo el rango de 0 a 10; y que, si las afinidades más importantes son bajas, la nota sea baja.
    * Agregar a `regla_global` un tope además del piso actual (por ejemplo, si las dos afinidades más importantes son bajas, la nota global no pasa de cierto valor).
    * Dar 2 o 3 películas de ejemplo con su nota (alta, media y baja) como referencia.
    * Probar primero con una tanda de 20 películas de Matías y ver si el rango de notas se abre; probar también con un chat nuevo por tanda, por si Gemini se ancla a sus respuestas anteriores.
    * Sumar películas del terreno de cada perfil (acción para Matías, comedia para Valentina), para que sus afinidades principales tengan ejemplos altos.
    * Conservar los resultados de la tabla como línea base. Si solo se cambian las instrucciones de algunos perfiles, la comparación entre perfiles deja de ser pareja.

    **Actualización (11-11-2026 y 12-11-2026): 60 películas nuevas.** Se sumó a la Verdad Base una tanda de 60 películas nuevas (ver 1.4.4), evaluadas con Gemini en 3 tandas de 20 por perfil. Con ellas se acotan los perfiles y se agrega rango de notas, que era lo que faltaba. Validación cruzada con e5-base, modelo de reglas, pooling media y 10 repeticiones; entre paréntesis, el valor que daría un orden al azar con las mismas notas:

    | Perfil | Películas en la Verdad Base | ρ | NDCG@10 | Precisión@10 | MAE (línea base) | R² |
    |---|---|---|---|---|---|---|
    | Ignacio Araya | 248 (188 + 60) | **0,756** ± 0,007 | 0,948 (0,731) | 0,190 (0,057) | 1,054 (1,755) | 0,617 |
    | Camila Rojas | 190 (130 + 60) | **0,694** ± 0,010 | 0,953 (0,702) | 0,420 (0,074) | 1,170 (1,70) | 0,543 |
    | Matías Fuentes | 190 (130 + 60) | **0,520** ± 0,017 | 0,886 (0,788) | 0,320 (0,053) | 0,787 (0,93) | 0,284 |
    | Valentina Soto | 190 (130 + 60) | **0,450** ± 0,020 | 0,912 (0,792) | 0,060 (0,068) | 1,340 (1,50) | 0,243 |

    * La línea base de MAE de Camila, Matías y Valentina es el error de predecir siempre el promedio de sus 190 notas, calculado sobre toda la muestra (el programa la mide con validación cruzada y puede diferir levemente). El valor al azar usa la misma fórmula que `metricas.al_azar`.
    * Las notas de las 60 nuevas abren el rango en los tres perfiles (media y mínimo de las 60 nuevas contra las 130 anteriores): Matías 7,03 y 2,0 contra 8,42 y 6,5; Valentina 5,64 y 1,0 contra 8,62 y 6,2; Camila 4,95 y 1,0 contra 8,22 y 6,5. Es justo lo que buscaba "Qué rehacer", pero también implica que se evaluaron en otra sesión de Gemini: como pasó con las 58 de Ignacio, parte del cambio puede ser de calibración y no de las películas.
    * Camila, Matías y Valentina comparten las mismas 190 películas, los mismos embeddings y la misma estructura (5 + 5 criterios), así que son comparables entre sí. Las filas de Ignacio (248 películas) no lo son con ellos (distinta cantidad de películas y de sesiones de Gemini), y ninguna de las cuatro lo es con la tabla de 130 películas. La actualización del 17-11-2026 (más abajo) deja a Ignacio con las mismas 190 películas.
    * Orden por ρ: Camila > Matías > Valentina, el mismo que con 130 películas (0,828; 0,639; 0,533). El ρ de los tres bajó con las 60 nuevas (−0,134; −0,119; −0,083), pero no se puede atribuir a las películas ni a la calibración, porque cambiaron las dos cosas a la vez.
    * Camila se predice mejor: su precisión@10 es unas 6 veces la del azar, y su mayor dispersión de notas (desviación 2,32, contra 1,36 de Matías y 1,97 de Valentina) probablemente favorece ρ y R². Matías tiene una precisión@10 también unas 6 veces la del azar; la de Ignacio (0,190) es unas 3 veces la del azar (0,057, sobre sus 247 películas con reseñas).
    * Con Valentina, la precisión@10 (0,060) es igual a la del azar (0,068), pero su NDCG@10 (0,912) sí supera al azar (0,792): el modelo pone arriba películas con notas altas, aunque no exactamente las 10 mejores. Sus notas altas están apiñadas (13 películas empatan o superan la décima nota y 102 de 190 tienen 8,5 o más), lo que hace muy difícil acertar el top 10.
    * Reglas aprendidas (etapa 2) y afinidad principal de cada perfil:
        * Valentina: *Ingenio Verbal* pasó de pesar 0,02 con 130 películas a 0,35, el mayor peso, con correlación 0,88 con la nota global. Es compatible con la explicación de la tabla de 130 películas (poco rango y pocos ejemplos de sus afinidades principales). Solo 3 de sus 5 filtros aparecen en la regla (faltan *Improvisación Sin Estructura* y *Referencias Vacías*).
        * Matías: *Coreografía de Acción Física* sigue casi sin peso (0,02; antes 0,05), y pesan más *Mundo Inmersivo y Épico* (0,34) y *Carisma y Química de Reparto* (0,21). Es poco frecuente (11 películas con 9 o más y 125 con 3 o menos; correlación 0,39 con la nota). El piso del perfil sí se cumple, porque esas 11 películas tienen notas de 8,6 a 9,8, pero una suma ponderada no captura un piso. Opciones: sumar películas de acción (ver "Qué rehacer") y probar los pisos por afinidad (`usar_pisos`, hoy desactivados).
        * Camila: *Atmósfera y Dread* pesa 0,03, *Horror Psicológico* 0,02 y *Subtexto Social* 0,45. Es colinealidad y no rareza: *Atmósfera y Dread* es frecuente (37 películas con 9 o más, todas con notas de 8,5 a 10) y se correlaciona 0,91 con *Horror Psicológico* y 0,86 con *Tensión Sostenida*. *Sustos Baratos* (veto absoluto) no aparece en la regla: solo 15 películas tienen puntaje mayor que 0, con máximo 3.
    * Etapa 2 con los puntajes reales de Gemini (MAE de la regla contra regresión lineal sobre los puntajes, promedio de las 5 particiones): Matías 0,34 contra 0,33, Camila 0,46 contra 0,47, Ignacio 0,40 contra 0,42 (la regla gana en 3 de las 5 particiones) y Valentina 0,56 contra 0,55 (la regla gana en 2 de las 5), un empate técnico en los cuatro. El error del modelo completo es mucho mayor (0,79, 1,17, 1,05 y 1,34), así que la limitación sigue en la etapa 1 (predecir los puntajes desde las reseñas).
    * Hecho el 12-11-2026: tabla comparable de Camila, Matías y Valentina con las mismas 60 películas nuevas. Ignacio queda aparte con 248, porque además tiene las 58 candidatas del paso 3.

    **Actualización (17-11-2026): Ignacio con las mismas 190 películas.** Para que Ignacio sea comparable con los otros tres, se le quitaron las 58 candidatas del paso 3 y se lo volvió a entrenar con las 190 películas que comparten los cuatro perfiles (130 + las 60 nuevas; 189 con reseñas, falta *Nickel Boys*). Mismo método que arriba (e5-base, modelo de reglas, pooling media, 10 repeticiones de validación cruzada):

    | Perfil | Películas en la Verdad Base | ρ | NDCG@10 | Precisión@10 | MAE | R² |
    |---|---|---|---|---|---|---|
    | **Ignacio Araya** | 190 (130 + 60) | **0,797** ± 0,004 | 0,960 | 0,280 | 1,080 | 0,650 |
    | Camila Rojas | 190 (130 + 60) | **0,694** ± 0,010 | 0,953 | 0,420 | 1,170 | 0,543 |
    | Matías Fuentes | 190 (130 + 60) | **0,520** ± 0,017 | 0,886 | 0,320 | 0,787 | 0,284 |
    | Valentina Soto | 190 (130 + 60) | **0,450** ± 0,020 | 0,912 | 0,060 | 1,340 | 0,243 |
    | *Ignacio Araya (antes)* | 248 (190 + 58) | *0,756* ± 0,007 | 0,948 | 0,190 | 1,054 | 0,617 |

    * Cómo se hizo: en `evaluaciones_adicionales.csv` de la carpeta de Ignacio (el que lee la opción 5) se dejaron solo las 60 filas cuyo `film_id` está en la matriz de los otros perfiles, se ejecutó la opción 5 con Ignacio y se comprobó que la matriz tuviera 190 filas y el mismo conjunto de `film_id` que Camila, Matías y Valentina, con valores idénticos a los de la versión de 248 para esas películas. La versión de 248 ya no está en el proyecto (queda en una copia de respaldo aparte).
    * El ρ de Ignacio subió de 0,756 a 0,797, una diferencia mucho mayor que la variación entre repeticiones (0,004 a 0,007). El MAE casi no cambió (1,054 a 1,080), así que la mejora está en el orden y no en el error de la nota. Es compatible con que las 58 candidatas, evaluadas en otra sesión de Gemini y con otra escala (ver la aclaración de arriba), le restaban orden: al sumarlas a las 130 el ρ había bajado de 0,735 a 0,686. Este experimento no separa si el efecto viene de las películas o de la calibración.
    * Con la misma cantidad de películas la brecha con los otros perfiles no se cierra (0,797 contra 0,694, 0,520 y 0,450), así que la cantidad de películas no la explicaba. Una pista, no demostrada: los filtros de Ignacio conservan entre 20 y 46 películas con puntaje ≥ 6 (20 / 46 / 41 / 28 / 39), mientras que 12 de los 15 filtros de los otros tres tienen 6 o menos (Matías 4 / 2 / 3 / 4 / 6; Valentina 11 / 15 / 18 / 5 / 3; Camila 0 / 0 / 1 / 6 / 6).
    * Etapa 2 con los puntajes reales de Gemini (promedio de las 5 particiones): MAE 0,40 de la regla contra 0,44 de la regresión lineal sobre los puntajes (la regla gana en 3 de las 5). El modelo completo tiene 1,08, así que la limitación sigue en la etapa 1.
    * Reglas aprendidas (etapa 2): nota base = 3,08 + 0,08·*Resistencia Femenina* + 0,10·*Contemplación Inmersiva* + 0,18·*Ternura y Empatía Radical* + 0,17·*Humanismo Social* + 0,23·*Vanguardia y Simbolismo*. Los cinco filtros están activos y descuentan hasta 1,15 (*Camaradería Masculina Rancia*, sobre 3,8), 1,43 (*Insoportabilidad Prolongada*, sobre 5,1), 0,65 (*Control Emocional Artificial*, sobre 7,1), 1,17 (*Personajes Diorama*, sobre 8,8) y 1,20 (*Caos Asfixiante*, sobre 8,5).
    * Sigue pendiente que los cuatro perfiles se evalúen con las mismas instrucciones y en una misma sesión de Gemini (ver "Qué rehacer"): cada perfil tiene sus propias instrucciones y sesiones, así que la comparación entre perfiles no es del todo pareja.

    **Actualización (27-11-2026): 442 películas nuevas, 632 por perfil.** Se evaluaron con Gemini las 442 películas con reseñas procesadas que todavía no estaban en la Verdad Base (las que lista la opción 6; incluyen las 58 candidatas del paso 3) en 22 tandas de 20 o 21 por perfil, con las mismas películas y el mismo orden en los cuatro (ver 1.4.7 y 1.4.8). Cada perfil quedó con 632 películas (190 + 442; 631 con reseñas, falta *Nickel Boys*) y se volvió a entrenar con el mismo método (e5-base, modelo de reglas, pooling media, 10 repeticiones de validación cruzada), (en las cuatro corridas aparecen los 10 criterios del perfil, sin avisos de criterios omitidos):

    | Perfil | Películas en la Verdad Base | ρ | NDCG@10 | Precisión@10 | MAE | R² | Nota global (media ± desv.) | ρ con 190 (antes) |
    |---|---|---|---|---|---|---|---|---|
    | **Ignacio Araya** | 632 (190 + 442) | **0,912** ± 0,002 | 0,958 | 0,210 | 0,908 | 0,813 | 6,19 ± 2,72 | 0,797 |
    | Camila Rojas | 632 (190 + 442) | **0,890** ± 0,003 | 0,967 | 0,340 | 0,953 | 0,783 | 5,80 ± 2,68 | 0,694 |
    | Matías Fuentes | 632 (190 + 442) | **0,715** ± 0,005 | 0,933 | 0,300 | 1,095 | 0,559 | 6,31 ± 2,03 | 0,520 |
    | Valentina Soto | 632 (190 + 442) | **0,703** ± 0,006 | 0,951 | 0,310 | 1,811 | 0,479 | 4,99 ± 3,13 | 0,450 |

    * El ρ subió en los cuatro perfiles (+0,115, +0,196, +0,195 y +0,253 en el orden de la tabla) y el orden entre perfiles es *Ignacio > Camila > Matías > Valentina*, el mismo que con las 190 películas. Pero la mejora no se puede atribuir solo a tener más películas: las 442 se evaluaron en una sesión de Gemini distinta de la de las 190 (un chat por perfil) y abren mucho el rango de notas (media de las 442 contra la de las 190: Ignacio 5,66 contra 7,42; Camila 5,21 contra 7,19; Matías 5,59 contra 7,98; Valentina 3,84 contra 7,68; la desviación pasa de 2,44 a 2,72, de 2,32 a 2,68, de 1,36 a 2,03 y de 1,97 a 3,13). Cambiaron a la vez las películas y la calibración, y con más dispersión el ρ suele subir. Para separar el efecto había que medir el ρ solo sobre las 190 originales con el modelo entrenado con las 632 (medido el 28-11-2026 en Matías y Valentina; ver la actualización siguiente).
    * Las afinidades principales ya tienen ejemplos altos: películas con 9 o más en la primera afinidad de cada perfil, 98 en Ignacio, 103 en Camila, 36 en Matías (11 con las 190) y 56 en Valentina, todas con nota global de 7,5 o más (mínimos 7,8, 7,5, 7,6 y 8,0), así que el piso de la regla global se cumple en los cuatro. Los filtros con puntaje de 6 o más pasaron, por ejemplo, de 4 / 2 / 3 / 4 / 6 películas en Matías a 52 / 10 / 40 / 37 / 25.
    * La brecha entre Ignacio y Camila, por un lado, y Matías y Valentina, por otro, se mantiene aunque los cuatro ya tengan ejemplos de sus afinidades principales y de sus filtros. En la etapa 2 con los puntajes reales de Gemini el error es parecido en los cuatro (MAE de la regla contra regresión lineal sobre los puntajes, promedio de las 5 particiones: Ignacio 0,36 contra 0,38, con la regla ganando en las 5; Camila 0,40 contra 0,40, 2 de 5; Matías 0,43 contra 0,44, 4 de 5; Valentina 0,38 contra 0,44, 5 de 5), mientras que el del modelo completo es 0,91, 0,95, 1,10 y 1,81. La limitación sigue en la etapa 1 (predecir los puntajes desde las reseñas) y es mayor en comedia. Una explicación compatible, no demostrada: el humor y la coreografía de acción se reflejan menos en las reseñas que los rasgos de los perfiles de Ignacio y Camila.
    * El NDCG@10 (0,93 a 0,97) indica que el modelo pone arriba películas con notas altas; la precisión@10 (0,21 a 0,34) es baja y poco informativa porque las notas altas están apiñadas (empates en el tope).
    * Reglas aprendidas (etapa 2), con la nota base y el descuento máximo de cada filtro (entre paréntesis, el umbral desde el que descuenta):
        * Ignacio: 2,51 + 0,10·*Resistencia Femenina* + 0,14·*Contemplación Inmersiva* + 0,18·*Ternura y Empatía Radical* + 0,19·*Humanismo Social* + 0,19·*Vanguardia y Simbolismo*. Descuentos: *Camaradería Masculina Rancia* 0,65 (5,3), *Insoportabilidad Prolongada* 1,47 (6,5), *Control Emocional Artificial* 0,78 (6,7), *Personajes Diorama* 0,20 (3,8) y *Caos Asfixiante* 0,76 (7,6).
        * Camila: 1,80 + 0,17·*Atmósfera y Dread* + 0,20·*Tensión Sostenida* + 0,00·*Horror Psicológico* + 0,30·*Subtexto Social* + 0,17·*Diseño Sonoro y Visual Perturbador*. Descuentos: *Sustos Baratos* 0,75 (4,6), *Violencia Explotadora* 2,29 (5,6; el mayor de los cuatro perfiles), *Gore Gratuito* 0,88 (5,2), *Personajes Tontos por Guion* 0,72 (1,1) y *Explicación Excesiva del Misterio* 0,47 (3,8). *Atmósfera y Dread* sube de 0,03 a 0,17 y *Subtexto Social* baja de 0,45 a 0,30; *Horror Psicológico* sigue sin peso, probablemente por la colinealidad ya vista con *Atmósfera y Dread* y *Tensión Sostenida*.
        * Matías: 2,12 + 0,04·*Coreografía de Acción Física* + 0,33·*Ritmo Cinético* + 0,18·*Catarsis Heroica* + 0,27·*Mundo Inmersivo y Épico* + 0,18·*Carisma y Química de Reparto*. Descuentos: *Acción Digital Sin Peso* 1,22 (6,3), *Montaje Ilegible* 1,05 (1,0), *Cinismo Autoparódico* 0,53 (0,3), *Villano Sin Amenaza* 0,65 (0,0) y *Exposición Verbosa* 0,85 (0,0). Su afinidad principal sigue casi sin peso (0,04; antes 0,02) aunque ahora tiene 36 películas con 9 o más, y los umbrales de cuatro filtros quedan entre 0,0 y 1,0, es decir, la regla descuenta ante casi cualquier presencia del filtro. No es porque Gemini haya puesto 0 en casi todas las películas (tienen 0 el 34 % en *Villano Sin Amenaza* y el 13 % en *Exposición Verbosa*): el umbral aprendido queda en el mínimo.
        * Valentina: 0,21 + 0,24·*Ingenio Verbal* + 0,11·*Absurdo Inteligente* + 0,11·*Calidez Cómica* + 0,18·*Sátira Social* + 0,49·*Timing y Química Actoral*. Descuentos: *Humor a Costa de Otros* 0,95 (2,0), *Fórmula Reciclada* 0,67 (1,3), *Sentimentalismo Forzado* 0,27 (5,3), *Improvisación Sin Estructura* 0,44 (1,8) y *Referencias Vacías* 0,10 (2,1). Ahora aparecen sus cinco filtros (con las 190 faltaban dos). *Ingenio Verbal* pasa de 0,35 a 0,24 y *Timing y Química Actoral* domina la nota base.
    * Sigue pendiente rehacer la Verdad Base con instrucciones centradas en el perfil y en una misma sesión (ver "Qué rehacer"): las 442 se evaluaron con las instrucciones que genera la opción 6, una sesión por perfil, así que la comparación entre perfiles no es del todo pareja.

    **Actualización (28-11-2026): reevaluación de las 190 originales de Matías y Valentina.** Las 190 originales se habían evaluado en una sesión temprana de Gemini, con una escala distinta de la de las 442 (ver la actualización anterior). Se reevaluaron 189 por perfil (las 190 menos *Nickel Boys*, que no tiene reseñas) con Gemini Hydrogen y nivel «Alto», las mismas condiciones de las 442, en 9 tandas de 21 (ver 1.4.9; antes se probó un desplazamiento de medias con 30 películas de ancla, que resultó impreciso). Matías y Valentina se volvieron a entrenar con el mismo método (e5-base, modelo de reglas, pooling media, 10 repeticiones de validación cruzada, 631 películas con reseñas y los 10 criterios del perfil, sin avisos); Ignacio y Camila se reevaluaron después (ver la actualización siguiente) y esta tabla conserva sus valores anteriores:

    | Perfil | Películas en la Verdad Base | ρ | NDCG@10 | Precisión@10 | MAE | R² | Nota global (media ± desv.) | ρ del 27-11-2026 (antes) |
    |---|---|---|---|---|---|---|---|---|
    | **Ignacio Araya** | 632 (190 + 442) | **0,912** ± 0,002 | 0,958 | 0,210 | 0,908 | 0,813 | 6,19 ± 2,72 | 0,912 |
    | Camila Rojas | 632 (190 + 442) | **0,890** ± 0,003 | 0,967 | 0,340 | 0,953 | 0,783 | 5,80 ± 2,68 | 0,890 |
    | Matías Fuentes | 632 (189 reevaluadas + 443) | **0,836** ± 0,006 | 0,973 | 0,420 | 0,716 | 0,735 | 5,89 ± 1,78 | 0,715 |
    | Valentina Soto | 632 (189 reevaluadas + 443) | **0,814** ± 0,005 | 0,965 | 0,290 | 1,294 | 0,647 | 4,28 ± 2,71 | 0,703 |

    * La comparación pareja es sobre las 442, cuyas notas son las mismas en las tres versiones. En validación cruzada de 4 repeticiones, fuera de la opción 7: el ρ de Matías es ≈ 0,80 con las notas originales, 0,831 con el desplazamiento y 0,861 con la reevaluación; el de Valentina, ≈ 0,77, 0,808 y 0,836. La mejora real es de unos 0,06 y 0,07, repartida más o menos a mitades entre el desplazamiento y la reevaluación, y el MAE en las 442 baja de 0,825 a 0,716 en Matías y de 1,404 a 1,322 en Valentina (del desplazamiento a la reevaluación). El salto de la tabla (+0,121 y +0,111) es mayor porque también cambiaron las notas de las 189 originales, así que el ρ de una versión no es comparable con el de otra.
    * Sobre las 189 originales, el modelo entrenado con las notas antiguas (con el desplazamiento) las ordenaba con ρ de 0,53 en Matías y 0,36 en Valentina, muy por debajo de lo que lograba en las 442 (0,83 y 0,81). Contra las notas nuevas, ese mismo modelo llega a 0,70 y 0,67, y el entrenado con las notas nuevas, a 0,78 y 0,71 (siempre con las películas fuera del entrenamiento de su partición). Es compatible con que el problema eran las notas antiguas y no las películas.
    * El desplazamiento de 30 películas resultó impreciso: al reevaluar las 189 se vio que la nota global de Matías bajaba 1,40 (no 0,79) y que las afinidades de Valentina bajaban 0,82 en promedio, entre 0 y 1,64 según el criterio (no 2,05). Con 4 repeticiones, reemplazar las notas rindió unos 0,03 más de ρ en las 442 que desplazarlas.
    * Reglas aprendidas (etapa 2), con la nota base y el descuento máximo de cada filtro (entre paréntesis, el umbral desde el que descuenta); entre corchetes, lo que cambió respecto del 27-11-2026:
        * Matías: 0,91 + 0,16·*Coreografía de Acción Física* + 0,15·*Ritmo Cinético* + 0,17·*Catarsis Heroica* + 0,15·*Mundo Inmersivo y Épico* + 0,28·*Carisma y Química de Reparto*. Descuentos: *Acción Digital Sin Peso* 1,34 (5,2), *Montaje Ilegible* 1,37 (5,2), *Cinismo Autoparódico* 0,44 (4,5) y *Villano Sin Amenaza* 0,54 (2,5); *Exposición Verbosa* no aparece en la regla. [Su afinidad principal sube de 0,04 a 0,16 y los umbrales de los filtros ya no quedan en el mínimo: antes cuatro estaban entre 0,0 y 1,0.]
        * Valentina: 0,43 + 0,40·*Ingenio Verbal* + 0,18·*Absurdo Inteligente* + 0,18·*Calidez Cómica* + 0,13·*Sátira Social* + 0,15·*Timing y Química Actoral*. Descuentos: *Humor a Costa de Otros* 1,16 (3,8), *Fórmula Reciclada* 0,59 (3,7), *Sentimentalismo Forzado* 0,71 (6,4), *Improvisación Sin Estructura* 0,73 (6,7) y *Referencias Vacías* 0,52 (4,3). [*Ingenio Verbal*, su afinidad principal, pasa de 0,24 a 0,40 y es ahora el mayor peso, mientras que *Timing y Química Actoral* baja de 0,49 a 0,15; los umbrales de los filtros suben.]
    * Etapa 2 con los puntajes reales de Gemini (MAE de la regla contra regresión lineal sobre los puntajes, promedio de las 5 particiones): Matías 0,25 contra 0,26 (la regla gana en 3 de las 5) y Valentina 0,37 contra 0,38 (5 de 5). El modelo completo tiene 0,72 y 1,29, así que la limitación sigue en la etapa 1.
    * El orden entre perfiles se mantiene (*Ignacio > Camila > Matías > Valentina*), pero la brecha se achica: Camila contra Matías pasa de 0,175 a 0,054 y Ignacio contra Valentina, de 0,209 a 0,098. Ignacio y Camila se reevaluaron después (ver la actualización siguiente y el paso 6).
    * Sigue pendiente rehacer la Verdad Base con instrucciones centradas en el perfil (ver "Qué rehacer"); las 189 reevaluadas se evaluaron con las instrucciones de la opción 6, igual que las 442.

    **Actualización (28-11-2026, segunda): reevaluación de las 190 originales de Ignacio y Camila.** Mismo procedimiento que con Matías y Valentina (189 películas por perfil, Hydrogen y nivel «Alto», 9 tandas de 21; ver 1.4.11). La Verdad Base de Ignacio estaba repartida: 129 de esas películas estaban en `dataset_maestro.csv` y 60 en `evaluaciones_adicionales.csv`; las de Camila estaban todas en las adicionales. Las cifras son de validación cruzada de 10 repeticiones calculada fuera de la opción 7, sin guardar el modelo. La opción 7 ejecutada después en el equipo del proyecto dio las mismas cifras en Ignacio y en Camila, y sus `.joblib` ya están reentrenados (las reglas difieren solo por redondeo; abajo van los valores de la opción 7):

    | Perfil | Películas en la Verdad Base | ρ | NDCG@10 | Precisión@10 | MAE | R² | Nota global (media ± desv.) | ρ del 27-11-2026 (antes) |
    |---|---|---|---|---|---|---|---|---|
    | **Ignacio Araya** | 632 (189 reevaluadas + 443) | **0,920** ± 0,002 | 0,970 | 0,460 | 0,834 | 0,832 | 6,09 ± 2,62 | 0,912 |
    | Camila Rojas | 632 (189 reevaluadas + 443) | **0,885** ± 0,004 | 0,944 | 0,130 | 0,991 | 0,769 | 5,31 ± 2,62 | 0,890 |

    * La comparación pareja es sobre las 442, cuyas notas son las mismas antes y después (validación cruzada de 3 repeticiones): el ρ de Ignacio pasa de 0,928 a 0,929 y su MAE de 0,866 a 0,857; el de Camila, de 0,913 a 0,905 y su MAE de 0,850 a 0,900, con una desviación de 0,002 a 0,004 entre repeticiones. A diferencia de Matías y Valentina, reevaluar no mejoró la predicción de las 442: en Ignacio no hay cambio y en Camila baja 0,008, unas dos desviaciones.
    * El ρ de la tabla sube en Ignacio (+0,008) por las 189, que ahora se predicen mejor, y baja en Camila (−0,005). Sobre las 189, el modelo con las notas antiguas las ordenaba con ρ de 0,81 en Ignacio y 0,75 en Camila contra sus propias notas; el entrenado con las nuevas, con 0,86 y 0,86 contra las nuevas. Las notas nuevas son más predecibles desde las reseñas y comparten las condiciones de evaluación de las 442, que es lo que se buscaba, pero no hay una mejora medible del modelo.
    * Notas nuevas contra antiguas (189 películas): en Ignacio, la nota global media baja de 7,41 a 7,06 (ρ 0,92 entre ambas) y las afinidades cambian poco en promedio (+0,04; ρ medio 0,90) y los filtros más (ρ medio 0,74; *Camaradería Masculina Rancia* y *Personajes Diorama*, 0,60). En Camila baja de 7,18 a 5,51 (ρ 0,82), cerca de la media de las 442 (5,21); las afinidades bajan 0,57 en promedio (*Subtexto Social* 1,09 y *Diseño Sonoro y Visual Perturbador* 0,89) y los filtros son los menos estables (ρ medio 0,55; *Gore Gratuito* con excepción en 16 % de las películas, contra 1 % antes). Las dos reglas globales se cumplen con las notas nuevas.
    * Reglas aprendidas (etapa 2); entre corchetes, lo que cambió respecto del 27-11-2026:
        * Ignacio: 2,47 + 0,11·*Resistencia Femenina* + 0,12·*Contemplación Inmersiva* + 0,21·*Ternura y Empatía Radical* + 0,14·*Humanismo Social* + 0,19·*Vanguardia y Simbolismo*. Descuentos: *Camaradería Masculina Rancia* 0,53 (5,7), *Insoportabilidad Prolongada* 1,50 (6,9), *Control Emocional Artificial* 0,74 (6,5), *Personajes Diorama* 0,34 (4,7) y *Caos Asfixiante* 0,63 (6,5). [Cambios pequeños: *Humanismo Social* baja de 0,19 a 0,14 y los umbrales se mueven entre 0,2 y 1,1.]
        * Camila: 1,50 + 0,05·*Atmósfera y Dread* + 0,23·*Tensión Sostenida* + 0,16·*Horror Psicológico* + 0,19·*Subtexto Social* + 0,23·*Diseño Sonoro y Visual Perturbador*. Descuentos: *Sustos Baratos* 0,91 (1,0), *Violencia Explotadora* 2,09 (4,7), *Gore Gratuito* 0,77 (6,0), *Personajes Tontos por Guion* 0,11 (4,4) y *Explicación Excesiva del Misterio* 0,51 (0,9). [*Atmósfera y Dread* baja de 0,17 a 0,05 y *Horror Psicológico* sube de 0,00 a 0,16; los umbrales de *Sustos Baratos* y *Explicación Excesiva del Misterio* quedan casi en el mínimo (antes 4,6 y 3,8), es decir, la regla descuenta ante casi cualquier presencia del filtro.]
    * Etapa 2 con los puntajes reales de Gemini (MAE de la regla contra regresión lineal sobre los puntajes, promedio de las 5 particiones): Ignacio 0,29 contra 0,33 (la regla gana en 5 de las 5) y Camila 0,38 contra 0,37 (2 de 5); antes 0,36 contra 0,38 y 0,40 contra 0,40. El modelo completo tiene 0,83 y 0,99, así que la limitación sigue en la etapa 1.
    * El orden entre perfiles se mantiene (*Ignacio > Camila > Matías > Valentina*): Camila contra Matías pasa de 0,054 a 0,049 y Ignacio contra Valentina, de 0,098 a 0,106.

    **Actualización (29-11-2026, tercera): predictor léxico (TF-IDF) en la etapa 1.** Sin cambiar ninguna nota de la Verdad Base, la etapa 1 suma, a la regresión sobre el embedding de cada criterio, una regresión Ridge sobre el TF-IDF del texto de las reseñas de la película, y promedia las dos predicciones (60 % la léxica; ver 1.4.12 y el punto 4). Las cifras son de la opción 7 con 10 repeticiones de validación cruzada, ejecutada en los cuatro perfiles; los cuatro `.joblib` quedaron reentrenados:

    | Perfil | Películas en la Verdad Base | ρ | NDCG@10 | Precisión@10 | MAE | R² | Nota global (media ± desv.) | ρ de la versión anterior |
    |---|---|---|---|---|---|---|---|---|
    | **Ignacio Araya** | 632 (189 reevaluadas + 443) | **0,931** ± 0,001 | 0,978 | 0,620 | 0,789 | 0,848 | 6,09 ± 2,62 | 0,920 |
    | Camila Rojas | 632 (189 reevaluadas + 443) | **0,905** ± 0,002 | 0,957 | 0,100 | 0,911 | 0,802 | 5,31 ± 2,62 | 0,885 |
    | Matías Fuentes | 632 (189 reevaluadas + 443) | **0,868** ± 0,006 | 0,982 | 0,590 | 0,688 | 0,758 | 5,89 ± 1,78 | 0,836 |
    | Valentina Soto | 632 (189 reevaluadas + 443) | **0,865** ± 0,004 | 0,954 | 0,290 | 1,196 | 0,708 | 4,28 ± 2,71 | 0,814 |

    * El ρ sube en los cuatro perfiles (Valentina +0,051, Matías +0,032, Camila +0,020, Ignacio +0,011) y el MAE baja en los cuatro (de 1,294 a 1,196, de 0,716 a 0,688, de 0,991 a 0,911 y de 0,834 a 0,789). Como las notas son las mismas, la comparación es pareja. Es la primera mejora de la etapa 1 que se mide en los cuatro perfiles: las dos propuestas anteriores (proyección compartida y filtros en dos partes) no mejoraron.
    * Las reglas aprendidas (etapa 2) no cambian en ninguno de los cuatro perfiles, porque se entrenan con los puntajes reales de Gemini; valen las de las actualizaciones anteriores.
    * Etapa 2 con los puntajes reales de Gemini (MAE de la regla contra regresión lineal sobre los puntajes, promedio de las 5 particiones): Matías 0,25 contra 0,26 (3 de 5), Valentina 0,37 contra 0,38 (5 de 5), Ignacio 0,29 contra 0,33 (5 de 5) y Camila 0,38 contra 0,37 (2 de 5), igual que en las actualizaciones anteriores. El modelo completo tiene ahora 0,69, 1,20, 0,79 y 0,91, así que la limitación sigue en la etapa 1, aunque menor: la brecha con el ρ de 0,97 a 0,98 que se obtendría con las afinidades reales de Gemini se cerró solo entre una quinta parte y un tercio.
    * Matías y Valentina quedan casi empatados (0,868 contra 0,865), y el orden de los demás se mantiene (*Ignacio > Camila > Matías > Valentina*): Camila contra Matías pasa de 0,049 a 0,037 e Ignacio contra Valentina, de 0,106 a 0,066.
    * Lo que sigue pendiente de esta línea: reducir el ruido de las notas de Gemini (segunda pasada promediada, paso 4), resumir los chunks por criterio y, con menos expectativa, probar embeddings más grandes.

3. **Evaluar las 58 candidatas y completar reseñas** — *parcialmente hecho: las 58 quedaron evaluadas en los cuatro perfiles (27-11-2026, dentro de las 442 películas nuevas); faltan las reseñas de *Nickel Boys* y rehacer la Verdad Base.*

    Evaluar con Gemini las candidatas que aún no tienen nota (opción 6) y descargar las reseñas de las películas evaluadas que no las tenían. Las candidatas son 58: las películas con reseñas procesadas que no están en la Verdad Base (todas con entre 69 y 100 reseñas). En la 1.4.3 se incorporaron las reseñas de 28 de las 29 películas evaluadas que no las tenían (falta *Nickel Boys*). Estado de cada parte:

    * **Evaluar las 58 con Gemini, perfil Ignacio Araya** — *hecho (24-10-2026).* Se evaluaron con las instrucciones que genera la opción 6 y se importaron con la opción 5: su Verdad Base pasó de 130 a 188 películas (187 con reseñas, contra 129 antes) y el ρ bajó de 0,735 a 0,686 ± 0,010. Las 58 se evaluaron en otra sesión de Gemini y con otra escala en los filtros, así que ese ρ no es comparable con la línea base (ver la aclaración en el paso 2); la línea base de 130 películas es el `dataset_maestro.csv` de su carpeta. El 17-11-2026 se las quitó del entrenamiento de Ignacio para compararlo con los otros tres (ver la actualización del paso 2): con las mismas 190 películas su ρ es 0,797 ± 0,004. Las evaluaciones de las 58 ya no están en el proyecto, solo en una copia de respaldo aparte: el `evaluaciones_adicionales.csv` de Ignacio tiene ahora las 60 de la 1.4.4. El 27-11-2026 las 58 volvieron a evaluarse, con las demás películas pendientes, en la sesión de las 442 (ver la actualización del 27-11-2026 en el paso 2).

    * **Evaluar las 58 con Gemini, perfiles Matías Fuentes, Valentina Soto y Camila Rojas** — *hecho (27-11-2026, dentro de las 442).* La opción 6 pide todas las películas con reseñas procesadas que no están en la Verdad Base, así que las 442 pendientes de cada perfil incluyen a las 58 candidatas y a las demás películas nuevas. Con ellas los tres perfiles pasaron de 190 a 632 películas (ver la actualización del 27-11-2026 en el paso 2). Las 60 películas nuevas de la 1.4.4 son otras y no son estas 58.

    * **Descargar las reseñas de *Nickel Boys*** — *pendiente.* Es la única película de la Verdad Base sin reseñas procesadas, así que solo entrena la etapa 2. Su slug (`nickel-boys`) es el correcto en Letterboxd y está en el `pendientes_resenias.csv` de cada carpeta de perfil. Hay que bajarlas con el scraper a `reviews.db`, correr las opciones 2 y 4 y reemplazar `reviews.zip` en el release en borrador. Conviene hacerlo cuando el contenido de `reviews.db` esté acordado con el compañero que agrega películas, porque las nuevas aparecerían como candidatas.

    * **Rehacer la Verdad Base con instrucciones centradas en el perfil** — *pendiente.* Ver "Qué rehacer" en el paso 2. También corregiría la diferencia de escala entre las 130 y las 58, al evaluar las 188 en una misma sesión. El 28-11-2026 se corrigió la diferencia de escala de las 190 originales de Matías y Valentina reevaluándolas con Hydrogen y nivel «Alto» (ver la actualización del 28-11-2026 en el paso 2); falta lo mismo en Ignacio y Camila (paso 6) y reescribir las instrucciones.


4. **Experimentos de modelo** — *parcialmente hecho (28-11-2026): de la etapa 1, las dos primeras propuestas no mejoraron y el predictor léxico (TF-IDF) sí, y se incorporó al código (1.4.12). El resto sigue pendiente, con ganancia incierta.*

    * Modelos de embeddings más grandes, como `multilingual-e5-large` o `bge-m3` (unas 5 h en Actions). La ganancia esperada es pequeña: con 129 películas e5-base daba ρ 0,739 contra 0,721 de mpnet y 0,718 de MiniLM, y la diferencia entre modelos se achicó al crecer la Verdad Base (con 101 películas, 0,67, 0,64 y 0,60). Conviene un piloto con menos reseñas por película y `MODELO_EMBEDDINGS`, comparando el ρ contra e5-base con el mismo subconjunto, y regenerar todo solo si gana al menos 0,02.
    * Entrenar la etapa 2 optimizando el orden en vez del error. Con los puntajes reales de Gemini la etapa 2 ya tiene MAE de 0,25 en Matías y 0,37 en Valentina, contra 0,72 y 1,29 del modelo completo, así que rinde menos que mejorar la etapa 1.
    * Mejorar la etapa 1 (propuestas):
        * Aprender una proyección de baja dimensión compartida entre criterios y perfiles (PLS o regresión de rango reducido): las mismas 631 películas están evaluadas por los cuatro perfiles y hoy cada criterio aprende solo. *Probado el 28-11-2026, empeora.* Se probó, con una repetición de la validación cruzada por perfil, reducir los embeddings a 32 o 64 dimensiones antes del Ridge de cada criterio. PLS con 32 dimensiones y los objetivos de los cuatro perfiles bajó el ρ en los cuatro (Ignacio −0,009, Camila −0,004, Matías −0,011 y Valentina −0,038) y subió el MAE en tres. En Ignacio, PCA de 64 dimensiones bajó el ρ 0,012 y PLS de 32 con solo los objetivos de su perfil, 0,034. La proyección descarta información que el Ridge sobre las 768 dimensiones sí aprovecha; compartirla entre perfiles no compensa.
        * Modelar los filtros (casi siempre 0, con pocos valores altos) y las excepciones (0 o 1) en dos partes, o con una transformación del puntaje, en vez de regresión y recorte. *Probado el 28-11-2026, con ganancia marginal.* Los filtros se modelaron como la probabilidad de que el puntaje sea mayor que 0 por la magnitud entre las películas donde aparece (dos Ridge), con 2 repeticiones por perfil. El ρ del modelo completo cambió en +0,000 (Ignacio), +0,005 (Camila), +0,005 (Matías) y +0,002 (Valentina) y el MAE en +0,005, −0,020, −0,010 y −0,002; el ρ de la etapa 1 en los filtros subió 0,019 en Camila, 0,006 en Matías y 0,016 en Valentina. En Ignacio no hay nada que separar: sus filtros tienen solo entre 2 % y 9 % de ceros. La desviación entre repeticiones es de 0,002 a 0,004, así que la ganancia está en el límite del ruido y no justifica el código adicional. Las excepciones no se probaron por separado.
        * Diagnóstico de dónde está el error de la etapa 1 (28-11-2026, validación cruzada de 5 particiones con las notas nuevas): al reemplazar, en las películas de prueba, los puntajes predichos por los reales de Gemini, el ρ del modelo completo sube de 0,82 a 0,98 en Valentina, de 0,83 a 0,97 en Matías, de 0,92 a 0,98 en Ignacio y de 0,89 a 0,97 en Camila si se reemplazan las 5 afinidades, y solo entre +0,02 y +0,035 si se reemplazan los 5 filtros con sus excepciones. El error está en las afinidades, y dentro de ellas en las de mayor peso en la regla (*Ingenio Verbal* en Valentina: +0,115 de ρ y −0,41 de MAE; *Catarsis Heroica* en Matías: +0,064; *Diseño Sonoro y Visual Perturbador* en Camila: +0,044; *Ternura y Empatía Radical* en Ignacio: +0,032). Un predictor directo de la nota global desde los embeddings queda igual o peor que el de dos etapas (ρ 0,81, 0,82, 0,92 y 0,88) y mezclarlo con él no mejora (−0,01 a +0,001), así que la estructura de dos etapas no pierde información. Esto explica por qué modelar los filtros en dos partes dio tan poco.
        * Predictor léxico (TF-IDF): un Ridge sobre el TF-IDF del texto de todas las reseñas de cada película, promediado con el predictor de embeddings y rasgos. *Probado y afinado el 28-11-2026 e incorporado al código el 29-11-2026 (1.4.12): mejora en los cuatro perfiles.* Primera prueba (solo las afinidades, 30 000 términos, mezcla 50 % / 50 %, 3 particiones): el ρ pasó de 0,815 a 0,858 en Valentina, de 0,836 a 0,859 en Matías, de 0,919 a 0,927 en Ignacio y de 0,882 a 0,898 en Camila. El TF-IDF solo ordena mejor que los embeddings en las afinidades de los cuatro perfiles (ρ medio de la etapa 1: 0,837 contra 0,793 en Valentina) pero deja un MAE igual o peor en Valentina, Matías e Ignacio, por eso la mezcla. Afinado con 2 repeticiones de la validación cruzada y las mismas particiones en todas las variantes (promedio de los cuatro perfiles, mezcla 60 %, ρ / MAE; sin predictor léxico: 0,865 / 0,957):
            * Vocabulario (unigramas, solo afinidades): 60 000 términos 0,889 / 0,953; 30 000, 0,890 / 0,930; 15 000, 0,890 / 0,915; **10 000, 0,891 / 0,903**; 8 000, 0,890 / 0,898; 5 000, 0,888 / 0,891. Más términos no mejora el orden y empeora el error. Con bigramas (100 000 términos) 0,889 / 0,960; exigir que el término esté en menos del 30 % de las películas, en vez del 50 %, empeora (0,887 / 0,941); sacar o no las palabras vacías da lo mismo. Se eligió 10 000, por el ρ más alto con un MAE ya bajo.
            * Criterios: aplicarlo también a los filtros y a las excepciones, y no solo a las afinidades, subió el ρ de 0,891 a 0,894 y bajó el MAE de 0,903 a 0,894.
            * Peso de la mezcla (todos los criterios): 0,3, 0,884 / 0,913; 0,5, 0,892 / 0,897; **0,6, 0,894 / 0,894**; 0,7, 0,896 / 0,893; solo léxico, 0,891 / 0,905. Entre 0,5 y 0,7 las diferencias están en el ruido; se eligió 0,6. El alfa del Ridge se elige solo, dejando una película afuera: con una grilla que empieza en 0,01 o menos da lo mismo, y con una que empieza en 0,1 el MAE sube a 0,906.
            * Fuente del texto: las reseñas de los CSV filtrados y el texto de los chunks guardados en ChromaDB dan lo mismo (ρ medio de 0,887 y 0,888 en la misma configuración), así que el código usa ChromaDB, que es lo que tiene la opción 8 para las películas nuevas.
            * Resultado con el código nuevo (`evaluar`, mismas 2 particiones con y sin el predictor): ρ de 0,818 a 0,870 en Valentina, de 0,838 a 0,870 en Matías, de 0,920 a 0,931 en Ignacio y de 0,884 a 0,905 en Camila; MAE de 1,288 a 1,192, de 0,712 a 0,687, de 0,838 a 0,791 y de 0,991 a 0,910.
            * Limitaciones: la configuración se eligió con las mismas cuatro Verdades Base en que se mide (unas doce variantes; las vecinas difieren en menos de 0,003 de ρ, así que el sesgo es pequeño pero no nulo); el vocabulario se aprende con las 631 películas sin usar notas, también dentro de la validación cruzada; y las cifras del afinado, de 2 repeticiones, se confirmaron con la opción 7 de 10 repeticiones en los cuatro perfiles (29-11-2026: ρ de 0,865, 0,868, 0,931 y 0,905 en Valentina, Matías, Ignacio y Camila; ver la actualización del 29-11-2026 en el punto 2).
        * Resumir los chunks por criterio, con el promedio de los k más parecidos a su descripción o ponderados por similitud, en vez del promedio de todos.
        * Una segunda pasada de Gemini promediada con la primera, para reducir el ruido de las notas: la nota global nueva coincide con la antigua solo con ρ de 0,72 en Matías y de 0,53 en Valentina.

5. **Una Verdad Base por perfil en el código** — *hecho (17-11-2026, versión 1.4.6).*

    Las rutas ya no están fijas en `src/config.py`: `rutas_perfil(nombre)` entrega los archivos de la carpeta `src/loss/perfil_<nombre>/` y las opciones 5, 6, 7 y 8 (la 9 las encadena) piden el perfil y trabajan solo con esa carpeta. Cambiar de perfil no requiere mover archivos, y la opción 8 rechaza un modelo entrenado con otro perfil. `pendientes_resenias.csv` es uno por perfil, porque las películas evaluadas sin reseñas pueden ser distintas en cada uno.

    Para trabajar con un perfil:

    * Ejecutar la opción 3 con el nombre exacto del perfil (con tilde, ej. `Matías Fuentes`): la opción 7 usa los embeddings del perfil para los rasgos de similitud y, si no existen, entrena sin ellos y avisa. Los embeddings de reseñas (opción 4) no dependen del perfil y no hay que rehacerlos. La opción 9 ejecuta las opciones 2 a 7 (incluidas la 3 y la 5), así que para analizar un perfil basta con elegirlo al inicio; por separado, la 3 solo hace falta antes de la 7.
    * Opción 5 para armar `matriz_perdida.csv` desde los archivos de la carpeta (si no cambiaron, ya está generada), opción 7 para entrenar y opción 8 para recomendar.
    * Perfil nuevo: crearlo con la opción 1 y ejecutar la 3; la opción 6 crea su carpeta con todas las películas con reseña como pendientes y sus instrucciones para Gemini. Pegar la respuesta (conviene en tandas de 20) en su `pendientes_evaluar.csv` y ejecutar la opción 5, que la importa a `evaluaciones_adicionales.csv`; no necesita `dataset_maestro.csv`.
    * Para sumar películas a un perfil existente: opción 2 (si hay datos crudos) u 4 para vectorizar el csv filtrado, opción 6, pegar la respuesta de Gemini y opción 5.
    * Si se renombra un perfil, hay que renombrar a mano su carpeta, porque el nombre sale del nombre del perfil.
    * El workflow `analisis.yml` se dispara al cambiar `src/loss/perfil_ignacio_araya/dataset_maestro.csv`, el perfil de ejemplo.

6. **Reevaluar las 190 originales de Ignacio y Camila** — *hecho (28-11-2026).*

    Se reevaluaron 189 películas por perfil (las 190 menos *Nickel Boys*) con Gemini Hydrogen y nivel «Alto», en 9 tandas de 21 y un chat nuevo por perfil, con los pasos de la 1.4.9; el detalle está en la 1.4.11 y en la segunda actualización del 28-11-2026 del paso 2. La nota global media de las 189 era de 7,41 en Ignacio y de 7,18 en Camila, contra 5,66 y 5,21 en las 442, y con las notas nuevas queda en 7,06 y 5,51. A diferencia de Matías y Valentina, reevaluar no mejoró el ρ sobre las 442 (de 0,928 a 0,929 en Ignacio; de 0,913 a 0,905 en Camila): lo que se gana es que los 632 quedaron evaluados en las mismas condiciones y que las 189 se predicen mejor (ρ de 0,81 a 0,86 en Ignacio y de 0,75 a 0,86 en Camila).

### Problemas que motivan estos cambios

* **La Verdad Base era una lista de películas preferidas.** Con media 8,63 y 93 de 110 películas con 8 o más, el modelo aprendía sobre todo a distinguir "muy buena" de "excelente", y los filtros casi nunca aplicaban. En la 1.4.2 la media bajó a 8,05.

* **La Verdad Base de los perfiles adicionales sigue más la calidad de la película que el perfil.** Con las 130 películas de Ignacio, las notas globales de Matías, Valentina y Camila van de 6,2 a 10 con desviaciones de 0,56 a 0,86 (la de Ignacio, 2,04), y los modelos de Matías y Valentina aprenden casi una sola afinidad, que no es la más importante de su perfil. Su ρ (0,64 y 0,53) queda bajo el de Ignacio (0,74) y el de Camila (0,83).

* **El cuello de botella es la etapa 1.** Con los puntajes reales de Gemini, la etapa 2 explica el 88 % de la varianza de la nota global (R²); con los puntajes que predice la etapa 1 desde las reseñas, el modelo completo explica el 39 %. Los filtros se predicen peor que las afinidades. Con la Verdad Base de la 1.4.3 el R² del modelo completo sube a 0,53 y el de los filtros a 0,34.

* **Dónde falla la etapa 1** (ejemplo *Manhattan*, sección 3 del informe):

    * Afinidades: predice cerca de 7 casi siempre, porque Ridge aprende a quedarse cerca del promedio de una lista casi toda bien evaluada, aunque Gemini dé 2 o 3.
    * Filtros: el rasgo de frase de *Insoportabilidad Prolongada* estaba en el percentil 95, pero la etapa 1 predijo 3,0, bajo el umbral de 5,6, y el descuento no se activó. Había solo 19 películas con ese filtro alto para que Ridge le diera peso al rasgo.
    * *Camaradería Masculina Rancia*: en el informe tenía una sola película con el filtro alto, así que al sacarla del entrenamiento no quedaba ningún ejemplo.
    * Los errores grandes se concentran en películas cuyo defecto, según el perfil, las reseñas no describen o describen en pocas reseñas (*Manhattan*, *Marty Supreme*, *Amélie*).

* **Las sesiones de Gemini no tienen la misma escala.** La nota global media de las 190 originales contra la de las 442 es 7,42 contra 5,66 en Ignacio, 7,19 contra 5,21 en Camila, 7,98 contra 5,59 en Matías y 7,68 contra 3,84 en Valentina. Con las notas antiguas, el modelo entrenado con las 632 ordenaba las originales de Matías y Valentina con ρ de 0,53 y 0,36 (contra 0,83 y 0,81 en las 442). Reevaluarlas en las mismas condiciones (1.4.9) llevó ese ρ a 0,78 y 0,71 y subió el de las 442 en unos 0,03 más que un desplazamiento de medias, que con 30 películas de ancla resultó impreciso.

* **El ruido de evaluación es del tamaño de las mejoras.** Una sola partición de la validación cruzada varía ±0,05 en ρ, y varias conclusiones tempranas (como la ventaja del percentil 90) se revirtieron al repetir. Toda decisión de modelo debe tomarse con comparaciones pareadas repetidas (10 repeticiones).

* **La etapa 2 tiene óptimos locales parecidos.** Diferencias de redondeo pueden llevar al optimizador a otra solución con casi el mismo error; afecta al ρ en ~0,004.

* **Idiomas.** Los chunks en otros idiomas (13 % de las reseñas) son el 35 % de los más similares a las frases (*hubness* del modelo multilingüe), pero usar solo inglés no cambió las correlaciones (±0,04): no requiere cambios por ahora.

* **Privacidad (restricción a mantener).** El repositorio es público: las reseñas y las bases de embeddings (que contienen fragmentos de reseñas) solo van al release en borrador, y los resultados publicados son agregados e identificadores.


## **Changelog (historial de cambios)**
<small>*Nota: Este changelog está en orden cronológico inverso.*</small>

### [1.4.12] - 29-11-2026
> Etapa 1 con predictor léxico: cada filtro, afinidad y excepción suma, a la regresión sobre el embedding, una regresión sobre el TF-IDF del texto de las reseñas de la película, y las dos predicciones se promedian. Mejora el ρ y el MAE en los cuatro perfiles.

* Cambios

    * Módulo nuevo `src/lexico.py`: `cargar_textos` junta, por película, el texto de sus chunks de reseñas desde ChromaDB (por páginas, como `pooling.cargar_chunks`); `ajustar_vectorizador` arma el TF-IDF (unigramas, frecuencia sublineal, sin palabras vacías en inglés, términos presentes en al menos el 2,4 % de las películas, 15 de 631, y en menos de la mitad, hasta 10 000 términos) sin usar notas; `ajustar_ridge_lexico` ajusta un Ridge por criterio con el alfa elegido dejando una película afuera. Calcula lo mismo que `RidgeCV` criterio por criterio, pero con la matriz de Gram (películas × películas): una sola descomposición sirve a todos los criterios y alfas. Con `RidgeCV` sobre la matriz dispersa, una sola repetición de la validación cruzada tardó 86 s, contra 100 s de dos repeticiones sin predictor léxico (en el entorno de pruebas, con 2 núcleos); con la matriz de Gram, dos repeticiones con predictor léxico tardan lo mismo que sin él.

    * `src/modelo_reglas.py`: `ModeloDosEtapas.fit`, `fit_etapa_1`, `predecir_puntajes` y `predict` aceptan `lexico` (la matriz TF-IDF, una fila por película) y el modelo recibe `peso_lexico` (0,6 por defecto). Cada filtro, afinidad y excepción con predictor de embedding suma uno léxico; se recortan los dos al rango del criterio y se promedian. Sin `lexico`, o con peso 0, la etapa 1 es la de antes. `evaluar` acepta `lexico` y `peso_lexico`, y el vocabulario, que no usa notas, se aprende una vez con todas las películas. Un modelo entrenado con predictor léxico pide la matriz al predecir; uno guardado antes de esta versión sigue funcionando sin ella. `n_parametros_etapa_1` cuenta también los coeficientes léxicos.

    * `src/scoring.py`, `src/recommend.py`, `src/analisis.py` y `src/config.py`: `entradas_peliculas` carga el texto de las reseñas y devuelve la matriz TF-IDF y el vectorizador. La opción 7 aprende el vocabulario con todas las películas con reseñas y lo guarda en el `.joblib` (clave `vectorizador`); la 8 lo reutiliza para las películas nuevas, y la 9 lo usa al listar los puntajes por película. Si los textos no alcanzan para armar un vocabulario, la opción 7 avisa y entrena sin predictor léxico. Variable de entorno nueva `PESO_LEXICO` (0,6 por defecto; con `0` no se carga el texto de las reseñas ni se usa el predictor). Cargar el texto de los 336 730 chunks agrega a la opción 7 y a la 8 alrededor de 2 minutos (medido leyendo ChromaDB desde SQLite).

    * Pruebas: `tests/test_lexico.py` (nuevo: equivalencia del Ridge con el de scikit-learn, vocabulario, guardado y recarga del modelo con su vectorizador, lectura paginada del texto y `entradas_peliculas`) y 5 pruebas nuevas del predictor léxico en `tests/test_modelo_reglas.py` (promedio ponderado, exigencia de la matriz, compatibilidad con modelos antiguos y aporte cuando el embedding no informa); 77 en total (antes 63). `tests.yml` ahora instala también `chromadb`, que importan `scoring` y `recommend` (y por lo tanto `tests/test_recomendacion.py`).

    * Modelos y datos: sin cambios en los datos. Los cuatro `modelo_reglas_multilingual-e5-base.joblib` se reentrenaron con la opción 7 el 29-11-2026 y ahora guardan el vectorizador TF-IDF. Los `.joblib` de versiones anteriores siguen funcionando, pero sin predictor léxico.

    * Afinado del predictor (vocabulario, criterios a los que se aplica, peso de la mezcla y fuente del texto): detalle y cifras en el punto 4 de «Cambios pendientes».

* Resultados (e5, modelo de reglas, 631 películas con reseñas, validación cruzada de 10 repeticiones; opción 7 del 29-11-2026 en los cuatro perfiles; entre paréntesis, la versión anterior con las mismas notas: 1.4.11 en Ignacio y Camila, 1.4.9 en Matías y Valentina)

    | Perfil | ρ | NDCG@10 | Precisión@10 | MAE | R² |
    |---|---|---|---|---|---|
    | Ignacio Araya | **0,931** ± 0,001 (0,920) | 0,978 (0,970) | 0,620 (0,460) | 0,789 (0,834) | 0,848 (0,832) |
    | Camila Rojas | **0,905** ± 0,002 (0,885) | 0,957 (0,944) | 0,100 (0,130) | 0,911 (0,991) | 0,802 (0,769) |
    | Matías Fuentes | **0,868** ± 0,006 (0,836) | 0,982 (0,973) | 0,590 (0,420) | 0,688 (0,716) | 0,758 (0,735) |
    | Valentina Soto | **0,865** ± 0,004 (0,814) | 0,954 (0,965) | 0,290 (0,290) | 1,196 (1,294) | 0,708 (0,647) |

    * El ρ medio de los cuatro perfiles pasa de 0,864 a 0,892 y el MAE medio, de 0,959 a 0,896. Las notas de la Verdad Base son las mismas de antes, así que la comparación es pareja: la mejora es del modelo. Entre las dos versiones solo cambia la etapa 1.

    * La ganancia de ρ es mayor donde el modelo rendía menos: Valentina +0,051 (unas diez desviaciones entre repeticiones), Matías +0,032, Camila +0,020 e Ignacio +0,011. Es aproximadamente entre una quinta parte y un tercio de la brecha que había con la cota que da el diagnóstico de la etapa 1 (ρ de 0,97 a 0,98 si las afinidades fueran las reales de Gemini; cota aproximada, porque parte del error puede ser ruido de las notas).

    * Matías y Valentina quedan casi empatados (0,868 contra 0,865, con desviaciones de 0,006 y 0,004), mientras que antes los separaban 0,022. El resto del orden se mantiene (*Ignacio > Camila > Matías > Valentina*): Camila contra Matías pasa de 0,049 a 0,037 e Ignacio contra Valentina, de 0,106 a 0,066.

    * Valentina tiene un NDCG@10 algo menor (de 0,965 a 0,954) y Camila una precisión@10 también menor (de 0,13 a 0,10). Las dos métricas dependen de las pocas películas del tope y se mueven mucho entre repeticiones, a diferencia del ρ. La precisión@10 de Ignacio y de Matías subió bastante (de 0,46 a 0,62 y de 0,42 a 0,59), pero no sirve para comparar por los empates en el tope.

    * Las reglas aprendidas (etapa 2) son las mismas de antes en los cuatro perfiles, porque se entrenan con los puntajes reales de Gemini y no dependen de la etapa 1. En cada modelo el predictor léxico quedó en 15 criterios (5 afinidades, 5 filtros y 5 excepciones) y la etapa 1 pasó a tener 161 570 coeficientes Ridge.

    * Coincide con lo medido durante el afinado, con 2 repeticiones (ρ de 0,870, 0,870, 0,931 y 0,905 y MAE de 1,192, 0,687, 0,791 y 0,910 en Valentina, Matías, Ignacio y Camila).

### [1.4.11] - 28-11-2026
> Ignacio y Camila: las 189 películas originales con reseñas se reevaluaron con Gemini Hydrogen y nivel «Alto», como en la 1.4.9 con Matías y Valentina, y reemplazan a sus notas antiguas.

* Cambios

    * Reevaluación: 189 películas por perfil (las 190 originales menos *Nickel Boys*, que no tiene reseñas) en 9 tandas de 21, con Hydrogen y nivel «Alto», el formato `film_id` — título, director y un chat nuevo por perfil. Cada respuesta se validó (ids y orden, 17 columnas, notas de 0 a 10, excepciones 0 o 1 y la regla global del perfil) y se comprobó con un hash. Las dos reglas globales se cumplen con las notas nuevas: entre las 189, con *Resistencia Femenina* de 9 o más (48 películas) la nota global es de 7,5 o más en Ignacio, y con *Atmósfera y Dread* de 9 o más (25), en Camila.

    * Dónde se aplicó: Camila tiene sus 632 películas en `evaluaciones_adicionales.csv` y se reemplazaron 189 filas ahí. Ignacio las tiene repartidas: 129 estaban en `dataset_maestro.csv`, que tiene prioridad sobre las adicionales, y 60 en `evaluaciones_adicionales.csv`. Las 129 se reemplazaron en la planilla, en su mismo formato (puntajes enteros sin decimales y `*` junto al puntaje de un filtro cuando su excepción aplica), y las 60, en las adicionales. *Nickel Boys* no cambia.

    * Notas nuevas contra antiguas (189 películas): en Ignacio la nota global media pasa de 7,41 a 7,06 (ρ 0,92 entre ambas); en Camila, de 7,18 a 5,51 (ρ 0,82), cerca de la media de las 442 (5,21). Los filtros son lo menos estable (ρ medio 0,74 en Ignacio y 0,55 en Camila). Más detalle en el punto 2 de «Cambios pendientes».

    * Datos: `matriz_perdida.csv` regenerada con la opción 5 (632 filas en cada perfil); las otras 443 películas (las 442 y *Nickel Boys*) quedaron idénticas, y las 189 coinciden con las notas nuevas de Gemini. Cada carpeta de perfil tiene `evaluaciones_adicionales.sin_calibrar.csv` (las notas antiguas) y `reevaluacion_hydrogen.json` (las películas reemplazadas y dónde); la de Ignacio, además, `dataset_maestro.sin_calibrar.csv`. Para volver a las notas antiguas, copiar cada `sin_calibrar` sobre su archivo (sin ese sufijo) y ejecutar la opción 5. Cambiar `dataset_maestro.csv` dispara el workflow `analisis.yml` al subir los cambios.

    * Modelos: `modelo_reglas_multilingual-e5-base.joblib` de Ignacio y de Camila reentrenados con la opción 7 (28-11-2026), con las cifras de abajo. Los de Matías y Valentina también se volvieron a entrenar con la opción 7 (antes se habían guardado con otra versión de scikit-learn) y dieron los mismos resultados de la 1.4.9. Código y pruebas: sin cambios.

    * Experimentos de la etapa 1 (sin cambios de código, corridos con las notas nuevas de los cuatro perfiles): una proyección compartida entre criterios y perfiles empeoró el ρ en los cuatro, y modelar los filtros en dos partes mejoró el ρ entre 0,000 y 0,005, dentro del ruido. No se incorporó ninguna. Detalle en el punto 4 de «Cambios pendientes».

* Resultados (e5, modelo de reglas, validación cruzada de 10 repeticiones, 631 películas con reseñas; opción 7)

    * Ignacio: ρ de Spearman 0,920 ± 0,002, NDCG@10 0,970, precisión@10 0,460, MAE 0,834 y R² 0,832 (antes: 0,912, 0,958, 0,210, 0,908 y 0,813).

    * Camila: ρ 0,885 ± 0,004, NDCG@10 0,944, precisión@10 0,130, MAE 0,991 y R² 0,769 (antes: 0,890, 0,967, 0,340, 0,953 y 0,783).

    * El ρ de una versión no es comparable con el de otra, porque las notas de las 189 cambiaron. En las 442, que no cambiaron (validación cruzada de 3 repeticiones): Ignacio de 0,928 a 0,929 y Camila de 0,913 a 0,905. A diferencia de Matías y Valentina, reevaluar no mejoró la predicción de las 442; sí hizo más predecibles las 189 (ρ contra sus propias notas, de 0,81 a 0,86 en Ignacio y de 0,75 a 0,86 en Camila). La precisión@10 se mueve mucho porque hay muchas películas con notas altas empatadas en el tope.

    * La tabla, las reglas aprendidas y su lectura están en la segunda actualización del 28-11-2026 del punto 2 de «Cambios pendientes».

### [1.4.10] - 28-11-2026
> Mejoras de código sin cambiar resultados: validación de las evaluaciones que se importan, instrucciones con título y director, y versión de scikit-learn registrada en el modelo guardado.

* Cambios

    * Importación (`ingest_maestro.py`, opción 5): `validar_evaluaciones` revisa las filas que pasan de `pendientes_evaluar.csv` a `evaluaciones_adicionales.csv` y avisa de puntajes fuera de 0-10, excepciones distintas de 0 o 1, criterios sin completar (se admite que una fila traiga solo la nota global), películas repetidas en el archivo y evaluaciones que reemplazan a una anterior, útil al reevaluar como en la 1.4.9. Solo avisa: no cambia ni descarta datos. Las `evaluaciones_adicionales.csv` actuales de los cuatro perfiles pasan la revisión sin avisos.

    * Instrucciones (`gt_matrix_pipeline.py` e `instrucciones.py`, opción 6): la lista de películas pasa de solo `film_id` a `film_id` — título, director, tomados de las reseñas filtradas (con el año cuando alguna versión del título lo trae), y pide una fila por película en el mismo orden. Es el formato con que se hicieron las reevaluaciones de la 1.4.7 a la 1.4.9. Las películas sin título se listan solo por `film_id`, y una lista de `film_id` sueltos sigue funcionando.

    * Modelo guardado (`scoring.py`, `recommend.py`): el `.joblib` registra la versión de scikit-learn con que se entrenó y la opción 8 avisa si la instalada es otra, porque un modelo entrenado con otra versión puede fallar o predecir distinto. Los modelos guardados antes no traen la versión y no generan aviso.

    * Pruebas: 63 en total (antes 53). Nuevas: validación e importación de evaluaciones, lista de instrucciones, aviso de versión y el pipeline completo con 1 a 6 afinidades y 1 a 5 filtros, que resuelve con datos sintéticos el punto pendiente sobre la regla genérica. `pyflakes` sin avisos.

    * Datos y modelos: sin cambios; los resultados siguen siendo los de la 1.4.9.

### [1.4.9] - 28-11-2026
> Matías y Valentina: las 190 películas originales se reevaluaron con Gemini Hydrogen y nivel «Alto», las mismas condiciones de las 442 posteriores, y reemplazan a sus notas antiguas.

* Cambios

    * Motivo: las 190 películas originales se evaluaron en una sesión temprana de Gemini y las 442 posteriores con Hydrogen y nivel «Alto» (1.4.8), y las escalas no coincidían. En las 189 originales con reseñas, la nota global media pasó de 7,98 a 6,58 en Matías y de 7,67 a 5,31 en Valentina al reevaluarlas. Ignacio y Camila no se tocaron.

    * Primer intento, un desplazamiento de medias: se reevaluaron 30 películas de ancla y se sumó a las originales la diferencia media (nueva − antigua) en afinidades, filtros y nota global, con recorte a [0, 10] y sin tocar las excepciones. Matías: −0,4333 en afinidades, +0,4733 en filtros y −0,7933 en la nota global; Valentina: −2,05, −0,0933 y −2,3833. Con 30 películas la estimación resultó imprecisa: al reevaluar las 189 se vio que la nota global de Matías bajaba 1,40 (no 0,79) y que las afinidades de Valentina bajaban 0,82 en promedio, entre 0 y 1,64 según el criterio (no 2,05).

    * Reevaluación: 189 películas por perfil (las 190 originales menos *Nickel Boys*, que no tiene reseñas) en 9 tandas de 21, con Hydrogen y nivel «Alto», el mismo formato de la 1.4.7 (`film_id` — título, director) y un chat nuevo por perfil. Cada respuesta se validó como en la 1.4.8 y se comprobó con un hash. Las notas nuevas reemplazan en `evaluaciones_adicionales.csv` a las antiguas y a su desplazamiento (*Nickel Boys* conserva el valor desplazado; no entra al modelo). La nota global nueva coincide con la antigua con ρ de 0,717 en Matías y 0,533 en Valentina; cada película tiene una sola pasada de Gemini, así que no se sabe cuánto de la diferencia es ruido de Gemini.

    * Datos: `matriz_perdida.csv` regenerada con la opción 5 (632 filas en cada perfil). Cada carpeta de perfil tiene `evaluaciones_adicionales.sin_calibrar.csv` (las notas antiguas), `calibracion_desplazamiento.json` (el desplazamiento, vigente solo para *Nickel Boys*) y `reevaluacion_hydrogen.json` (las películas reevaluadas). Para volver a las notas antiguas, copiar `sin_calibrar` sobre `evaluaciones_adicionales.csv` y ejecutar la opción 5.

    * Modelos: `modelo_reglas_multilingual-e5-base.joblib` reentrenado en Matías y Valentina (opción 7). Código y pruebas: sin cambios.

* Resultados (e5, modelo de reglas, validación cruzada de 10 repeticiones, 631 películas con reseñas)

    * Matías: ρ de Spearman 0,836 ± 0,006, NDCG@10 0,973, precisión@10 0,420, MAE 0,716 y R² 0,735 (1.4.8: 0,715, 0,933, 0,300, 1,095 y 0,559).

    * Valentina: ρ 0,814 ± 0,005, NDCG@10 0,965, precisión@10 0,290, MAE 1,294 y R² 0,647 (1.4.8: 0,703, 0,951, 0,310, 1,811 y 0,479).

    * El ρ de una versión no es comparable con el de otra, porque las notas de las 189 originales cambiaron. La comparación pareja es sobre las 442, cuyas notas son las mismas en las tres versiones (validación cruzada de 4 repeticiones, fuera de la opción 7): ρ de Matías ≈ 0,80 sin corregir, 0,831 con el desplazamiento y 0,861 con la reevaluación; ρ de Valentina ≈ 0,77, 0,808 y 0,836. La mejora real es de unos 0,06 en Matías y 0,07 en Valentina, repartida más o menos a mitades entre el desplazamiento y la reevaluación, y el MAE en las 442 baja de 0,825 a 0,716 en Matías y de 1,404 a 1,322 en Valentina (desplazamiento contra reevaluación).

    * Sobre las 189 originales, el modelo con las notas antiguas (con el desplazamiento) las ordenaba con ρ de 0,53 en Matías y 0,36 en Valentina; con las notas nuevas, contra ellas mismas, 0,78 y 0,71. La tabla, las reglas aprendidas y su lectura están en la actualización del 28-11-2026 del punto 2 de «Cambios pendientes».

    * La limitación sigue en la etapa 1: con los puntajes reales de Gemini, la etapa 2 tiene MAE de 0,22 a 0,28 en Matías y de 0,32 a 0,39 en Valentina.

### [1.4.8] - 27-11-2026
> Verdad Base de 632 películas en los cuatro perfiles: se evaluaron las 442 pendientes de Matías, Valentina y Camila y se reentrenaron los cuatro modelos.

* Cambios

    * Evaluación: las 442 películas pendientes de Matías Fuentes, Valentina Soto y Camila Rojas se evaluaron con Gemini igual que las de Ignacio (1.4.7): 22 tandas de 20 o 21 películas, con las mismas películas y el mismo orden en los cuatro perfiles, un chat nuevo por perfil con las instrucciones de su carpeta y el nivel de pensamiento «Alto». Cada respuesta se validó antes de guardarse (mismos `film_id` y orden que la lista enviada, 17 columnas, puntajes de 0 a 10, excepciones 0 o 1 y la regla global del perfil: si la primera afinidad llega a 9 o más, la nota global es de 7,5 o más) y se comprobó con un hash que lo escrito en `pendientes_evaluar.csv` fuera idéntico a lo que mostró Gemini.

    * Datos: tras la opción 5 con cada perfil, `evaluaciones_adicionales.csv` quedó con 502 filas en Ignacio (60 + 442; las otras 130 salen de su `dataset_maestro.csv`) y con 632 en los otros tres (190 + 442; no tienen `dataset_maestro.csv`). `matriz_perdida.csv` quedó con 632 filas sin repetidos y con los mismos `film_id` en los cuatro (631 con reseñas procesadas; falta *Nickel Boys*). Cada `pendientes_evaluar.csv` quedó solo con el encabezado, porque la opción 5 mueve las filas evaluadas.

    * Modelos: `modelo_reglas_multilingual-e5-base.joblib` reentrenado en los cuatro perfiles (opción 7, 631 películas con reseñas).

    * Embeddings de perfil: la primera corrida de la opción 7 con Ignacio omitió sus cinco filtros, porque sus embeddings guardados no coincidían con el texto actual del perfil. Se resolvió ejecutando la opción 3 y repitiendo la 7; en las corridas finales de los cuatro perfiles aparecen los 10 criterios, sin avisos. La opción 3 solo vectoriza el perfil, así que no tiene el costo de horas de las opciones 2 a 4. Se agregó una nota a las opciones 3 y 7 de la guía.

    * Código y pruebas: sin cambios.

* Resultados (e5, modelo de reglas, validación cruzada de 10 repeticiones, 631 películas con reseñas)

    * Ignacio: ρ de Spearman 0,912 ± 0,002, NDCG@10 0,958, precisión@10 0,210, MAE 0,908 y R² 0,813 (con 190 películas, ρ 0,797).

    * Camila: ρ 0,890 ± 0,003, NDCG@10 0,967, precisión@10 0,340, MAE 0,953 y R² 0,783 (con 190, ρ 0,694).

    * Matías: ρ 0,715 ± 0,005, NDCG@10 0,933, precisión@10 0,300, MAE 1,095 y R² 0,559 (con 190, ρ 0,520).

    * Valentina: ρ 0,703 ± 0,006, NDCG@10 0,951, precisión@10 0,310, MAE 1,811 y R² 0,479 (con 190, ρ 0,450).

    * La mejora de ρ no es del todo comparable con la de las 190 películas: las 442 se evaluaron en otra sesión de Gemini y amplían el rango de notas. La comparación, las reglas aprendidas y su lectura están en el punto 2 de "Cambios pendientes".

### [1.4.7] - 26-11-2026
> Instrucciones de evaluación para Gemini: la lista de películas lleva título y director para que Gemini reconozca la película correcta.

* Cambios

    * Evaluación de las películas nuevas (Verdad Base de Ignacio Araya): las 442 películas pendientes que genera la opción 6 se evalúan con Gemini en 22 tandas de 20 o 21 películas.

    * Instrucciones: el texto de los criterios (filtros, afinidades, regla global y formato de respuesta) es el mismo que genera la opción 6. Solo cambió la sección «Películas a evaluar»: cada película aparece como `film_id` — título, dirección, y se agregó una línea que pide una fila por película, en el mismo orden y con el mismo `film_id`. El motivo es que los ids son ambiguos (por ejemplo `jack`, `the-boy` o `wonder-woman`, que en los datos es *Wonder Woman 1984*) y así a Gemini le resulta más fácil reconocer la película. Las 190 películas evaluadas antes se evaluaron con la lista solo de ids.

    * Los títulos y directores salen de los CSV filtrados. En `the-life-aquatic-with-steve-zissou`, cuyas reseñas vienen tituladas «Reviews of Moonrise Kingdom (2012)» y sin director, se escribió a mano *The Life Aquatic with Steve Zissou (2004)*, Wes Anderson.

    * El código de la opción 6 (`src/loss/instrucciones.py`) no se modificó: el cambio se hizo solo en el texto de cada tanda.

### [1.4.6] - 17-11-2026
> Una carpeta de Verdad Base por perfil: ya no hay que mover archivos para cambiar de perfil.

* Cambios

    * `src/config.py`: se quitaron las rutas fijas (`RUTA_DATASET_MAESTRO`, `RUTA_GT`, `RUTA_PENDIENTES`, `RUTA_SIN_RESENIAS`, `RUTA_ADICIONALES`, `RUTA_INSTRUCCIONES` y `RUTA_MODELO`) y se agregaron `slug_perfil()` y `rutas_perfil()`, que entregan los archivos de un perfil en `src/loss/perfil_<nombre>/` (nombre sin tildes, en minúsculas y con `_`).

    * Opciones 5 y 6 (`ingest_maestro.py`, `gt_matrix_pipeline.py`): piden el perfil y leen y escriben solo en su carpeta. `dataset_maestro.csv` pasa a ser opcional: sin él, la matriz se arma solo con `evaluaciones_adicionales.csv`. `pendientes_resenias.csv` pasa de uno solo en la raíz de `src/loss/` a uno por perfil.

    * Opción 7 (`scoring.py`) guarda el modelo en la carpeta del perfil. Opción 8 (`recommend.py`) pide el perfil, carga su modelo y rechaza uno entrenado con otro perfil. `analisis.py`, `sondas_filtros.py` y los scripts de `docs/informe/` (que usan los datos de Ignacio) leen las rutas del perfil.

    * Datos: cada perfil tiene su carpeta `src/loss/perfil_<nombre>/` con su `matriz_perdida.csv`, su `evaluaciones_adicionales.csv`, su `pendientes_evaluar.csv`, sus instrucciones, su `pendientes_resenias.csv` y su modelo. Los archivos se copiaron sin cambios, así que no se reentrenó ni cambiaron los resultados de la 1.4.5. Las carpetas `ignacio/`, `matias/`, `valentina/` y `camila/` y los archivos sueltos de la raíz de `src/loss/` (`pendientes_evaluar.csv`, `pendientes_resenias.csv` e `instrucciones_evaluacion*.md`) quedaron sin uso: el código ya no los lee.

    * Pruebas: `tests/test_rutas_perfil.py` (nuevo, 11 pruebas) y ajuste de `tests/test_ingesta.py`; 53 pruebas en total (antes 42).

    * Workflow `analisis.yml`: se dispara al cambiar `src/loss/perfil_ignacio_araya/dataset_maestro.csv` (antes `src/loss/dataset_maestro.csv`).

### [1.4.5] - 17-11-2026
> Ignacio Araya normalizado a las mismas 190 películas que los otros tres perfiles.

* Cambios

    * `src/loss/evaluaciones_adicionales.csv` (el que lee la opción 5): de 118 a 60 filas. Se quitaron las 58 candidatas del paso 3 (las películas que no están en las matrices de Camila, Matías y Valentina) y quedan las 60 películas nuevas de la 1.4.4. Tras la opción 5, `src/loss/matriz_perdida.csv` quedó con 190 filas (130 de `dataset_maestro.csv` + 60), el mismo conjunto de `film_id` que los otros tres perfiles y valores idénticos a los de la versión de 248 para esas películas. Nota global: 7,42 ± 2,44 (7,54 ± 2,25 con 248).

    * La versión de 248 películas se guardó primero en `src/loss/ignacio/`, pero esa carpeta se reemplazó después por la de 190 (ver 1.4.6): la de 248 queda solo en una copia de respaldo aparte.

* Resultados (e5, modelo de reglas, validación cruzada de 10 repeticiones)

    * Ignacio (190 películas, 189 con reseñas): ρ de Spearman 0,797 ± 0,004, NDCG@10 0,960, precisión@10 0,280, MAE 1,080 y R² 0,650. Con 248 películas era ρ 0,756 ± 0,007, NDCG@10 0,948, precisión@10 0,190, MAE 1,054 y R² 0,617.

    * Etapa 2 con los puntajes reales de Gemini: MAE 0,40 de la regla contra 0,44 de la regresión lineal (promedio de 5 particiones). Los cinco filtros de Ignacio quedan activos en la regla, y las afinidades pesan entre 0,08 y 0,23 (*Vanguardia y Simbolismo*, la mayor).

    * Películas con puntaje ≥ 6 en cada filtro de Ignacio: 20 / 46 / 41 / 28 / 39 (con 248: 24 / 56 / 41 / 29 / 46).

    * La comparación con los otros tres perfiles, las reglas aprendidas y su lectura están en el punto 2 de "Cambios pendientes".

### [1.4.4] - 11-11-2026
> Verdad Base ampliada con 60 películas nuevas.

* Cambios

    * Nuevo csv filtrado unificado, `filtrado_reviews_2026-11-11_21-50-36.csv` en `src/db/filtered/result/` (25.839 reseñas de 240 películas): contiene las películas del filtrado anterior (`filtrado_reviews_2026-10-18_23-28-49.csv`) más las 60 películas nuevas, con las mismas columnas (`film_id, film_title, director, rating, lang, likes, review_text`). La opción 4 lo toma como el lote más reciente de la fuente `reviews`: reutiliza los embeddings de los chunks idénticos, vectoriza solo lo nuevo y elimina el lote anterior (`embeddings_previos.py`). Los embeddings de reseñas no dependen del perfil, así que se generan una sola vez para los cuatro.

    * Las 60 películas nuevas se evaluaron con Gemini por perfil, en 3 tandas de 20 con las instrucciones de la opción 6 (`instrucciones_evaluacion_<perfil>.md`). Antes de agregarlas, las respuestas se validaron: 17 valores por fila (5 filtros, 5 excepciones, 5 afinidades y la nota global), mismo orden y mismos ids canónicos que la plantilla, ninguna película repetida o ya evaluada, excepciones solo 0 o 1 y puntajes entre 0 y 10.

    * **Ignacio Araya**: 188 → 248 películas (opción 5 sobre `pendientes_evaluar.csv`; la plantilla quedó vacía). **Matías Fuentes**: 130 → 190 películas; sus archivos se actualizaron directamente en `src/loss/matias/` (`evaluaciones_adicionales.csv`, `evaluacion_gemini_matias.csv` y `matriz_perdida.csv`), con las 130 filas anteriores intactas. **Valentina Soto** y **Camila Rojas**: pendientes (130 películas).

    * Cada perfil guarda su Verdad Base en `src/loss/<perfil>/`; para entrenar uno hay que copiar su `matriz_perdida.csv` a `src/loss/` y ejecutar antes la opción 3 con su nombre (ver el punto 5 de "Cambios pendientes").

    * `.gitignore`: ahora se versionan `src/db/profiles/perfiles.json` (antes lo excluía la regla `*.json`) y los modelos `src/loss/**/*.joblib` (antes los excluía `*.joblib`; pesan unos 400 KB cada uno y, en el de Matías que se revisó, solo hay parámetros y nombres de columnas, sin texto de reseñas). Siguen excluidos las bases de reseñas, los csv filtrados y los embeddings `chroma_*/`.

* Resultados (e5, modelo de reglas, validación cruzada)

    * Ignacio (248 películas, 247 con reseñas): ρ de Spearman 0,756 ± 0,007, NDCG@10 0,948, precisión@10 0,190, R² 0,617 y MAE 1,054 (la línea base que predice el promedio da 1,755, así que el error relativo a ella es de 60 %). Con 188 películas era ρ 0,686 ± 0,010.

    * Matías (190 películas, 189 con reseñas): ρ 0,520 ± 0,017, NDCG@10 0,886, precisión@10 0,320, MAE 0,787 (línea base 0,93) y R² 0,284; entrenado con rasgos de similitud en sus 10 criterios. Sus 60 notas nuevas tienen media 7,03 (mínimo 2,0, máximo 9,8; 26 de 60 con 8 o más), contra 8,42 (mínimo 6,5) de las 130 anteriores.

    * Valentina (190 películas, 189 con reseñas): ρ 0,450 ± 0,020, NDCG@10 0,912, precisión@10 0,060, MAE 1,340 (línea base 1,50) y R² 0,243. Sus 60 notas nuevas tienen media 5,64 (mínimo 1,0), contra 8,62 (mínimo 6,2) de las 130 anteriores.

    * Camila (190 películas, 189 con reseñas): ρ 0,694 ± 0,010, NDCG@10 0,953, precisión@10 0,420, MAE 1,170 (línea base 1,70) y R² 0,543. Sus 60 notas nuevas tienen media 4,95 (mínimo 1,0), contra 8,22 (mínimo 6,5) de las 130 anteriores.

    * La comparación de los tres perfiles, con las reglas aprendidas, está en el punto 2 de "Cambios pendientes".

* Limitación conocida: 60 películas sin orden por likes

    * El csv de las 60 películas nuevas no traía las reseñas ordenadas por likes y no se alcanzó a reordenarlas, así que en el csv unificado quedaron en el orden de su archivo original (las películas anteriores conservan el orden por likes que les dejó `filter.py`).

    * `pooling.cargar_chunks`, que usa `scoring.py` (en `entradas_peliculas`) al entrenar y al recomendar, le asigna a cada reseña un rango dentro de su película a partir del orden del lote y supone que el rango 0 es la reseña con más likes. Para esas 60 películas el rango no refleja los likes.

    * Hoy no cambia ningún resultado: `scoring.py` y la opción 9 usan todas las reseñas de cada película (`max_resenias=None`), y `likes`, `lang` y `rating` solo se usan en `filter.py`. Sí afectaría a cualquier experimento que se limite a las N reseñas con más likes (parámetro `max_resenias` de `pooling.representar` y `pooling.rasgos_frases`): en esas 60 películas tomaría N reseñas sin criterio.

    * Para corregirlo: ordenar por `likes` descendente las reseñas de cada película nueva en el csv unificado y volver a ejecutar la opción 4, que reutiliza los embeddings y solo reemplaza el lote.

* Problema del informe del 26-09-2026 resuelto en el código

    * Problema: los embeddings de las reseñas se promediaban en un solo vector por película y la similitud de coseno con los filtros se calculaba contra ese promedio, que diluye el rasgo cuando solo algunas reseñas hablan de él. Lo que debía hacerse es calcular, para cada filtro, la similitud con todos los embeddings de la película y quedarse con un percentil.

    * Solución (`pooling.rasgos_frases`, usada por `scoring.py` y `recommend.py`): para cada criterio (filtro o afinidad) se mide la similitud de coseno de **cada chunk** de las reseñas de la película con su descripción y con sus `frases_resenia`, y de esa distribución se guardan dos rasgos: la fracción de chunks cuya similitud supera el percentil 95 de esa similitud entre todos los chunks (el umbral se calcula con una muestra de 20.000 chunks de todas las películas, sin usar notas, y se guarda con el modelo para medir igual al recomendar) y el percentil 90 de la similitud de la película. Se calculan para todos los criterios (`RASGOS_DESCRIPCION=1`, por defecto) y se entregan a la etapa 1 junto con el embedding promedio, que sigue como entrada base.

    * Esto exige haber ejecutado la opción 3 para el perfil: sin sus embeddings, el modelo se entrena sin rasgos de similitud y avisa. En la opción 9, `pooling.csv` compara además el promedio con la variante "promedio + percentiles 50/75/90/máximo de la similitud con cada término del perfil".

    * Efecto medido (1.4.3, e5): aportan poco, +0,004 ± 0,004 de ρ con frases de reseña, y mejoran la etapa 1 de algunos filtros (Insoportabilidad, Control y Caos), no de otros. Que el cálculo ya sea el correcto no garantiza que el cuello de botella de la etapa 1 esté resuelto (ver "Problemas que motivan estos cambios").

### [1.4.3] - 18-10-2026
> Embeddings de reseñas incrementales.

* Cambios

    * Al llegar una versión nueva de `reviews.db`, la opción 4 ya no vuelve a codificar todas las reseñas: reutiliza el vector de cada chunk cuyo texto ya está en la colección y solo codifica los nuevos. Después elimina el lote anterior de la misma fuente, que antes quedaba junto al nuevo y duplicaba sus reseñas en el promedio de cada película. La lógica está en `embeddings_previos.py`, con pruebas en `tests/test_embeddings_previos.py`.

    * El workflow de análisis restaura la base de embeddings de la versión anterior de `reviews.zip` cuando la actual no está en caché (antes partía de cero, unas 2 horas), descomprime la base con fecha actual para que siempre se vuelva a filtrar, y la base publicada en el release solo incluye el filtrado vigente.

    * `reviews.zip` actualizado con las reseñas de 28 de las 29 películas pendientes (falta *Nickel Boys*). En la primera corrida incremental, e5 codificó 7.117 chunks y reutilizó 55.685 (89 %), y el workflow bajó de 1 h 50 a 45 min.

    * Chroma no libera espacio al eliminar el lote reemplazado, así que la base publicada de e5 quedó del doble de tamaño (540 MB). `compactar_chroma.py` copia la base a una nueva sin lo eliminado; el workflow la compacta después del análisis (así también el caché) y reemplaza en el release la base de la misma versión si la nueva es bastante más chica.

* Resultados (e5, reglas con frases, 10 repeticiones)

    * Películas evaluadas con reseñas: de 101 a 129. ρ de Spearman 0,674 ± 0,024 → 0,739 ± 0,012; R² 0,40 → 0,53; precisión@10 0,28 → 0,31. Etapa 1 (R² medio): afinidades 0,45 → 0,53, filtros 0,22 → 0,34.

    * El MAE sube de 0,61 a 0,95 porque las notas ahora tienen mucha más dispersión (las películas que no gustan): la línea base que predice el promedio pasa de 0,86 a 1,53, así que el error relativo a ella baja de 72 % a 62 %.

    * mpnet: ρ 0,721, MiniLM: ρ 0,718; e5 sigue siendo el mejor.

    * Las frases de reseña casi dejaron de aportar: con e5, +0,004 ± 0,004 en ρ (mejor en 6 de 10 repeticiones; antes +0,008 en 10 de 10), y con MiniLM empeoran levemente. Mejoran la etapa 1 de Insoportabilidad, Control y Caos, y no ayudan en Camaradería ni Diorama.

    * La curva de aprendizaje casi se aplana (ρ 0,63 con 26 películas, 0,71 con 52, 0,73 con 77 y 0,74 con 103): más películas parecidas a las actuales rendirán poco.

    * `docs/informe/informe.pdf` actualizado con estos resultados. `docs/informe/calculos.py` calcula los datos del informe que necesitan la base de embeddings; el workflow de análisis lo corre con e5 al lanzarlo a mano con la opción `calculos_informe`.

### [1.4.2] - 17-10-2026
> Verdad Base ampliada con películas que no gustan.

* Cambios

    * `dataset_maestro.csv` pasa de 110 a 130 películas: 20 nuevas evaluadas por Gemini, la mayoría con notas bajas (Green Book, Bohemian Rhapsody, The Blind Side, Joker, American Sniper, entre otras), y nueva evaluación para 9 que ya estaban (Elvis, Marty Supreme, Oppenheimer, Frankenstein, etc.). La nota media baja de 8,63 a 8,05, las películas bajo 6 pasan de 6 a 18 y todos los filtros tienen más películas donde aplican con fuerza (puntaje ≥ 6: Control de 18 a 29, Diorama de 12 a 24, Caos de 14 a 19, Insoportabilidad de 19 a 23, Camaradería de 1 a 3).

    * La ingesta (opción 5) acepta "REPROBADA" como nota global y le asigna `NOTA_REPROBADA = 2.0`, justo bajo la peor nota aprobada (2,5).

    * `evaluaciones_anteriores.csv` guarda la evaluación anterior de las 9 películas reevaluadas y `explicaciones_gemini.csv` la explicación de Gemini de cada evaluación nueva. Entre ambas evaluaciones, la nota global tiene ρ 0,95 y los puntajes por criterio ρ 0,83 (los filtros varían más: 2,3 puntos en promedio en Insoportabilidad y 2,1 en Diorama).

    * El workflow de análisis también corre al cambiar `dataset_maestro.csv`.

* Pendiente

    * Las 20 películas nuevas no tienen reseñas en `reviews.db` (o tienen menos de 20): por ahora solo entrenan la etapa 2 (la regla global). Para que entren a la etapa 1 hay que descargar sus reseñas con el scraper y reemplazar `reviews.zip` en el release en borrador. La opción 6 ahora genera `src/loss/pendientes_resenias.csv` con las películas evaluadas sin reseñas suficientes y su slug de Letterboxd (hoy 29: las 20 nuevas, 8 de las reevaluadas y *Nickel Boys*). Se completaron los slugs que faltaban en `dataset_maestro.csv` (solo *Nickel Boys* usa el que se deduce del título).

### [1.4.1] - 26-09-2026
> Informe del pipeline y pruebas automáticas.

* Añadido

    * Informe en LaTeX/PDF (`docs/informe/`), con sus datos agregados y los scripts que generan figuras y tablas.

    * 30 pruebas unitarias con datos sintéticos (`tests/`, se corren con `python -m pytest tests`) y el workflow `tests.yml`, que las ejecuta junto con `pyflakes` en cada push y pull request.

* Resultados

    * Curva de aprendizaje con e5 y frases (validación cruzada, 10 repeticiones): ρ 0,45 con 20 películas de entrenamiento, 0,60 con 40, 0,65 con 61 y 0,675 con 81. Todavía sube, pero cada vez menos.

### [1.4.0] - 26-09-2026
> Las opciones 7 y 8 usan el modelo de reglas con frases de reseña.

* Cambios

    * La opción 7 entrena el modelo de reglas en dos etapas en vez de la regresión lineal, con las frases de reseña del perfil (modo `ponderar`: sus rasgos se agregan al embedding con la misma varianza total). Informa ρ de Spearman, NDCG@10, precisión@10 y MAE con validación cruzada y muestra las reglas aprendidas. El modelo se guarda en `modelo_reglas_<modelo>.joblib` junto con el pooling, las frases y sus umbrales de similitud; hay que volver a ejecutar la opción 7 antes de la 8.

    * La opción 8 aplica ese modelo, preparando las películas igual que al entrenar.

    * La opción 9 compara el modelo de reglas con la regresión lineal anterior (`nota_modelo` y `nota_lineal` en `ranking.csv` y `peliculas.csv`) y lista las películas peor predichas por el modelo de reglas.

    * Las métricas del modelo de reglas son el promedio de 10 repeticiones de la validación cruzada, con su desviación: el ρ de una sola partición varía ~±0,05 con ~100 películas.

* Resultados (validación cruzada, promedio de 10 repeticiones)

    * Con e5, el modelo de las opciones 7 y 8 ordena las películas con ρ 0,674 ± 0,026 (0,667 sin frases de reseña; la regresión lineal anterior, 0,55) y se equivoca en la nota en 0,58 puntos (MAE; 0,82 prediciendo siempre el promedio). Con MiniLM, ρ 0,605; con mpnet-base, 0,651.

### [1.3.0] - 26-09-2026
> e5 como modelo de embeddings por defecto y métricas de ranking.

* Cambios

    * El modelo de embeddings por defecto pasa a ser `intfloat/multilingual-e5-base`, con sus embeddings en `src/db/embeddings/chroma_multilingual-e5-base/`. MiniLM conserva `chroma/` y se sigue pudiendo usar con `MODELO_EMBEDDINGS`. Hay que generar los embeddings de e5 (opciones 2 a 4, varias horas en CPU) o descargarlos del release en borrador `datos-resenas` (ver "¿Cómo ejecutar el programa?").

    * `filter.py` toma por defecto 100 reseñas por película en vez de 200 (rinden igual y reducen a la mitad el tiempo de generar embeddings), y ya no crea un csv filtrado nuevo si el resultado es idéntico al anterior, para que la opción 4 no duplique embeddings.

* Añadido

    * Variable de entorno `POOLING_RESENIAS` para elegir cómo se resumen las reseñas de cada película (`media` por defecto, o `pXX`). El modelo guardado por la opción 7 recuerda con cuál se entrenó y la opción 8 usa el mismo.

    * Métricas de ranking en la opción 9 (`src/metricas.py`): ρ de Spearman como métrica principal, más NDCG@10 y precisión@10, además del MAE. Las comparaciones de pooling y de frases se ordenan por ρ, con su diferencia contra la referencia en las mismas particiones y en cuántas de 10 repeticiones la superan.

    * El workflow de análisis publica la base de embeddings de e5 en el release en borrador, una vez por cada versión de las reseñas.

* Resultados con ρ de Spearman como métrica principal (modelo de reglas, promedio de 10 repeticiones de la validación cruzada; con un orden al azar ρ = 0)

    * Modelos de embeddings: MiniLM ρ 0,60 (0,62 con 100 reseñas por película, que ordena mejor que 200 en las 10 repeticiones), mpnet-base 0,64 y e5-base 0,67.

    * Con e5 ningún pooling ordena mejor que el promedio: los percentiles 50 y 90 empatan (Δ ρ ±0,001) y el 75 y el 95 empeoran.

    * Con e5, las frases de reseña mejoran el orden en las 10 repeticiones: ρ 0,665 → 0,678 usando solo los rasgos de frases para los filtros, y 0,674 ponderadas junto al embedding (que además baja el MAE de 0,586 a 0,581). El control con solo la descripción sube menos (0,672). Con MiniLM y mpnet las frases no superan al control. Las frases se eligieron después de leer reseñas, así que la ganancia puede ser algo optimista.

    * El modelo de reglas ordena mucho mejor que la regresión lineal de las opciones 7 y 8 (con e5, ρ 0,66 contra 0,55; con MiniLM, 0,64 contra 0,46).

* Corregido

    * El workflow de análisis tomaba el primer `.zip` del release: al agregarse la base de embeddings de e5, una corrida descargó esa en vez de `reviews.zip`, quedó sin reseñas y reemplazó la base publicada por una incompleta. Ahora descarga solo el zip de reseñas y no reemplaza una base publicada por otra de menos de la mitad del tamaño.

### [1.2.0] - 26-09-2026
> Frases de reseña en el perfil y experimentos sobre los filtros.

* Añadido

    * Campo opcional `frases_resenia` en cada filtro y afinidad del perfil: frases como las escribiría alguien en Letterboxd (ej. "Oscar bait designed to make you cry"). Se editan en la opción 1, la opción 3 las vectoriza y la opción 9 compara el modelo de reglas con y sin ellas (`frases_resenia.csv`), repitiendo con 5 particiones distintas. El perfil de ejemplo trae frases para sus 5 filtros.

    * `src/experimentos/sondas_filtros.py` (workflow `sondas.yml`): mide qué tan bien detecta cada filtro su descripción y distintas frases sonda, con la correlación de Spearman entre la fracción de chunks muy similares y el puntaje de Gemini. Solo publica números e ids de chunks.

* Resultados (MiniLM, 101 películas)

    * Las frases detectan mejor los filtros que la descripción, escrita en otro registro: Insoportabilidad ρ 0,53 contra 0,39; Control Emocional 0,40 contra −0,04; Diorama 0,28 contra 0,03. En Caos gana la descripción (0,30) y Camaradería no se puede aprender (una sola película con nota ≥ 6).

    * Agregadas al embedding en la etapa 1, suben el R² de los filtros de 0,119 a 0,135 (Insoportabilidad de 0,14 a 0,18), pero la nota global casi no cambia: MAE −0,003 ± 0,002 en 5 repeticiones. Usar solo las frases o darles más peso empeora el resultado. El modelo de reglas principal sigue sin frases.

    * Repetir la validación cruzada con varias particiones muestra que el MAE del modelo de reglas es ~0,63; el 0,608 de una sola partición era optimista.

    * Modelos de embeddings (modelo de reglas, promedio de 5 repeticiones, sin frases): MiniLM (384 dimensiones, 200 reseñas por película) MAE 0,629 y R² 0,29; `paraphrase-multilingual-mpnet-base-v2` (768, 100 reseñas) MAE 0,602 y R² 0,36; `intfloat/multilingual-e5-base` (768, 100 reseñas) MAE 0,592 y R² 0,38, el mejor sobre todo en filtros (R² etapa 1 0,19 contra 0,12). Los modelos grandes tardan unas 3 veces más por chunk en generar embeddings. Se eligen con la variable de entorno `MODELO_EMBEDDINGS`.

    * Pooling (5 repeticiones, percentiles 50, 75, 90 y 95 por dimensión): ningún percentil mejora de forma consistente al promedio. El mejor cambia según el modelo y sus diferencias (≤ 0,008) son del tamaño de su variación entre repeticiones; con e5 el promedio es el mejor. La ventaja del percentil 90 que se veía con una sola partición (0,584 contra 0,606 con e5) era ruido. Usar solo 50 reseñas por película empeora con los tres modelos; 100 o 200 rinden igual.

### [1.1.0] - 25-09-2026
> Ejecución completa del pipeline en un paso y datos para analizar el modelo.

* Añadido

    * Opción 9 del menú (`src/analisis.py`): ejecuta las opciones 2 a 8 sin preguntas y guarda en `analisis/<fecha_hora>/` métricas con validación cruzada, datos por película, pesos, ranking y similitud entre los términos del perfil. "Salir" pasó a ser la opción 10.

    * Modelo de reglas en dos etapas (`src/modelo_reglas.py`), evaluado en la opción 9 junto a la regresión lineal. Con los puntajes reales de Gemini, su etapa 2 explica la nota global con R² 0.89 en validación cruzada. Se compararon otras técnicas para esa etapa (regresión lineal, GAM, gradient boosting con y sin restricciones monótonas, random forest y una regla corregida con boosting): los árboles solos rinden peor con 110 películas, y el híbrido regla + boosting mejora apenas (MAE 0,280 contra 0,293) a cambio de perder legibilidad, así que se mantuvo la regla simple. Las opciones 7 y 8 siguen usando la regresión lineal hasta validar el modelo nuevo con embeddings reales.

    * Las opciones 3 a 7 aceptan el perfil (y qué hacer con los datos antiguos) como parámetros, para poder ejecutarse sin preguntas; desde el menú siguen preguntando igual que antes.

* Cambios

    * `scoring.py` estandariza las similitudes antes de construir las interacciones. Como varían muy poco entre películas, los productos quedaban diminutos y la regresión les asignaba pesos de cientos de miles; ahora los pesos son comparables entre variables. El modelo guardado cambió de formato: hay que reentrenar (opción 7).

    * `procesing_reviews.py` codifica todos los chunks en una sola pasada por tandas, con barra de progreso, en vez de llamar al modelo una vez por reseña.

### [1.0.4] - 24-09-2026
> Embeddings del perfil sin contaminación y excepciones incorporadas al modelo.

* Arreglado

    * `procesing_profiles.py` vectorizaba cada filtro junto con su nivel, severidad, afinidades corrompidas y excepción, lo que acercaba su vector a los conceptos opuestos (ej. "Camaradería Masculina Rancia" quedaba con similitud 0.65 con "Resistencia Femenina"). Ahora solo se vectoriza el nombre y la descripción; el resto queda como metadatos.

    * `perfiles.ejemplo.json`: descripciones reescritas en positivo, porque los embeddings no distinguen bien las negaciones ("sin superioridad moral" acercaba "Humanismo Social" a "Insoportabilidad Prolongada"). La nota de "Camaradería Masculina Rancia" pasó a ser su excepción.

* Añadido

    * Cada excepción tiene su propio embedding, y `scoring.py` incorpora la cadena afinidad ← filtro ← excepción como términos de interacción de la regresión.

    * Campo `regla_global` en el perfil (se edita desde la opción 1) con las instrucciones para calcular la nota global, que no es un promedio. La opción 6 genera con el perfil las instrucciones de evaluación para Gemini (`src/loss/instrucciones.py`).

    * Columnas `gt_excepcion_*` en la Verdad Base y en la plantilla de pendientes, para registrar si la excepción de cada filtro aplica. En `dataset_maestro.csv` se obtienen del asterisco que acompaña al puntaje, que antes se descartaba.

    * La opción 2 lee también `src/db/raw/reviews.db` (base del scraper de Letterboxd, fuera del repositorio) y exporta sus reseñas como un lote filtrado más. Con ella, 101 de las 110 películas evaluadas tienen reseñas para entrenar (antes eran 2).

    * `procesing_reviews.py` guarda en ChromaDB en tandas de 5.000 chunks: un lote grande superaba el máximo por llamada de Chroma y fallaba.

    * Columna `film_slug` en `dataset_maestro.csv` con el identificador de Letterboxd de cada película, usada como `film_id`. Antes el id se deducía del título, lo que fallaba con los títulos cortados en la planilla ("A Woman Under the...") y con tildes ("Cléo"). Con esto, 104 de las 110 películas evaluadas cruzan con la base de reseñas; las 6 restantes no tienen reseñas extraídas y quedan sin slug.

    * Campo opcional `encabezado` en cada filtro/afinidad del perfil (se pide al crearlo o editarlo en la opción 1). `ingest_maestro.py` arma con él el mapeo de columnas de la planilla, en vez del diccionario `MAPEO_ENCABEZADOS` fijo en el código que solo servía para un perfil.

* Cambios

    * El modelo guardado incluye la estructura del perfil; un modelo de la versión anterior pide reentrenar (opción 7). Tras actualizar hay que volver a ejecutar las opciones 3 y 7.

### [1.0.3] - 23-09-2026
> Integridad de los embeddings en ChromaDB y cierre del ciclo de evaluación de películas pendientes.

* Arreglado

    * `procesing_reviews.py`: el id de cada chunk no incluía el lote, así que reseñas de lotes distintos en la misma fila se sobrescribían. Ahora el id incluye el lote, y se ofrece eliminar los chunks con el formato antiguo.

    * La opción 4 solo vectorizaba el `.csv` filtrado más reciente; ahora procesa todos los lotes que aún no están en ChromaDB.

    * `profiles.py`: al renombrar un perfil no se aplicaba `.title()`, y un perfil renombrado ya no se podía vectorizar ni eliminar. Los nombres se buscan ahora sin distinguir mayúsculas, y ya no se puede renombrar un perfil con el nombre de otro existente (antes lo sobrescribía).

    * `procesing_profiles.py`: los embeddings de filtros eliminados y de perfiles borrados o renombrados quedaban en ChromaDB. Ahora cada perfil se reemplaza completo al vectorizarlo, y se ofrece limpiar los perfiles huérfanos.

* Añadido

    * `ingest_maestro.py` importa las evaluaciones completadas en `pendientes_evaluar.csv` hacia `evaluaciones_adicionales.csv`, que se une a la Verdad Base.

    * `gt_matrix_pipeline.py` no sobrescribe `pendientes_evaluar.csv` si tiene evaluaciones sin importar.

    * `src/db/profiles/perfiles.ejemplo.json`: perfil de Ignacio Araya reconstruido desde ChromaDB (reproduce exactamente los textos de sus embeddings), para poder correr el pipeline sin crear el perfil a mano.

### [1.0.2] - 23-09-2026
> Corrección del entrenamiento del modelo, soporte real para elegir perfil y rutas independientes del directorio de ejecución.

* Arreglado

    * `scoring.py` comparaba el id compuesto de cada chunk (`pelicula::review_N::chunk_M`) contra el `film_id` de la Verdad Base, así que la opción 7 nunca lograba cruzar datos. Ahora promedia los embeddings por película, igual que `recommend.py`.

    * `scoring.py` y `recommend.py` buscaban el embedding de cada filtro solo por nombre, pudiendo tomar el de otro perfil que tuviera un filtro con el mismo nombre. Ahora filtran por persona.

    * La opción 8 reentrenaba su propio modelo en vez de usar el de la opción 7. Ahora la opción 7 guarda el modelo (`modelo_regresion.joblib`) y la opción 8 lo carga.

    * `procesing_profiles.py` fallaba con `TypeError` al ejecutarse directamente (llamaba `main(nombre)` con un `main()` sin parámetros).

    * `ingest_maestro.py` fallaba con `KeyError` si al dataset maestro le faltaba alguna columna; ahora la omite con un aviso, y también avisa de columnas sin mapeo.

    * `filter.py` volvía a filtrar todos los CSV crudos en cada ejecución, duplicando archivos en `result/`. Ahora omite los que ya fueron filtrados y no han cambiado (el nombre de salida incluye el nombre del crudo).

* Cambios

    * Las rutas se centralizan en `config.py` y se resuelven relativas a los archivos del proyecto, no a `Path.cwd()`: el programa ya no depende del directorio desde donde se ejecuta.

    * `normalizacion.py`: `cargar_perfil_actual()` (que tomaba siempre el primer perfil de `perfiles.json`) se reemplazó por `seleccionar_perfil()`, que pregunta cuál usar cuando hay más de uno.

    * `scoring.py` avisa cuando hay menos películas que filtros (modelo sobreajustado, métricas no confiables).

* Añadido

    * `requirements.txt` con las dependencias del proyecto.

### [1.0.1] - 17-09-2026
>Arreglos menores sobre verificación de datos por medio de los inputs para mantener el flujo de datos correcto y sin guardados fantasmas.

* Arreglado

    * Se agregaron verificaciones a las variables para los nombre en `procesing_profiles.py` para evitar cargar el modelo si no se introduce un nombre válido.

    * En la gestión de perfiles de `profiles` se agregó verificaciones para que no se introduzcan valores nulos en afinidad y restriccion, además de que el guardado de datos se va a realizar una vez que pase todo el ingreso de datos sin problemas.

* Cambios

    * Se hicieron pequeños cambios de interfaces para que sea un poco más precisa la información que se muestra en pantalla por medio de la consola.

### [1.0.0] - 17-09-2026
> Corrección de bugs críticos de rutas y del pipeline de ground-truth, reorganización del menú principal, nuevo módulo de recomendaciones, y desacople del perfil activo en vez de mapeos fijos por código.

* Arreglado

    * `perfiles.json` apuntaba a la raíz del proyecto en `profiles.py`, `procesing_profiles.py` y `matrix.py`, pero el archivo real vive en `src/db/profiles/perfiles.json`. Corregidas las tres rutas.

    * `src/loss/gt_matrix_pipeline.py` no tenía su lógica real: por error contenía una copia del menú de `main.py`, con un import que se importaba a sí mismo. Reescrito para cruzar (álgebra de conjuntos, con `film_id` canonicalizado) las películas con reseña procesada contra la Verdad Base, reportar los nombres de las pendientes y generar `pendientes_evaluar.csv`.

    * `visuals.py` tenía `mostrar_menu_principal()` definida dos veces (código muerto); eliminada la duplicada.

    * `procesing_profiles.py` y `procesing_reviews.py` forzaban `device="cuda"` sin verificar disponibilidad; ahora detectan automáticamente con `torch.cuda.is_available()` y usan CPU si no hay GPU.

* Añadido

    * `src/recommend.py`: nuevo módulo que aplica el modelo ya entrenado (regresión lineal) sobre las películas con reseña procesada que todavía no tienen nota de Gemini, y muestra un único ranking (evaluadas + candidatas) con columnas Película / Nota Modelo / Nota de Gemini (`NaN` cuando no hay nota de Gemini todavía).

    * `src/normalizacion.py`: `cargar_perfil_actual()`, `obtener_filtros_del_perfil()` y `nombre_columna_gt()`, para armar dinámicamente el orden y los nombres de columna de los filtros/afinidades del perfil activo.

    * Opción 8 del menú ("Recomendar películas según el perfil").

    * Sección "Guía del menú principal" en este README, con la descripción de cada opción.

* Cambios

    * `main.py` y `visuals.py`: menú reorganizado — opción 6 ahora ejecuta el pipeline de pendientes, opción 7 el entrenamiento (regresión lineal), opción 8 las recomendaciones, y opción 9 pasó a ser "Salir".

    * `scoring.py` y `recommend.py`: el diccionario fijo de filtros (`filterMapping`) fue reemplazado por las funciones dinámicas de `normalizacion.py`, para que agregar un perfil nuevo o cambiarle los filtros a uno existente no requiera editar código.

    * Librerías utilizadas actualizadas: agregadas `pandas`, `scikit-learn` y `torch`, que ya se usaban en el código pero no estaban documentadas.

### [0.2.0] - 20-08-2026
> Sincronización completa de todos los módulos a través de `main.py`, con persistencia real de embeddings y corrección de bugs de integración entre archivos.

* Añadido

    * `src/normalizacion.py`: nuevo módulo compartido con `parse_film_id()` (migrada desde `ingest_maestro.py`) y la nueva `canonicalizar_film_id()`, para poder cruzar el `film_id` de las reseñas contra el del ground-truth sin importar si trae o no el año.

    * Persistencia real de embeddings en **ChromaDB**: tanto los perfiles como las reseñas se guardan ahora en colecciones (`perfiles`, `resenias`) dentro de `src/db/embeddings/chroma/`, usando `upsert` para que reprocesar un perfil o un lote no genere duplicados.

    * `procesing_reviews.py`: agregadas `obtener_csv_mas_reciente()`, `cargar_resenias()` (con validación de columnas requeridas) y `guardar_coleccion()`.

    * `main.py`: nuevas opciones de menú para generar embeddings de reseñas y para revisar qué películas siguen pendientes de evaluación (la función de `gt_matrix_pipeline.py` ya estaba importada desde antes, pero nunca se usaba en ningún lado del menú).

    * `visuals.py` ahora también centraliza los menús que antes vivían directamente dentro de `profiles.py`.

* Cambios

    * `profiles.py` reestructurado con una función `main()` y su guardia `if __name__ == '__main__':`, para poder importarse desde `main.py` sin que el menú se dispare automáticamente al hacer `import`.

    * Unificados los nombres de campo del perfil (`descripcion_texto`/`excepcion_texto` → `descripcion`/`excepcion`) para que filtros restrictivos y afinidades usen el mismo esquema, tanto en `perfiles.json` como en `profiles.py`.

    * `perfiles.json`: migrado el perfil real de Ignacio Araya (antes vivía hardcodeado dentro de `procesing_profiles.py`); se eliminaron los campos `descripcion_fragmentos`/`excepcion_fragmentos` por ser innecesarios, ya que los embeddings se generan a partir de la descripción completa.

    * `procesing_profiles.py` ahora recibe el nombre del perfil como parámetro (`main(nombre_perfil)`) y lo lee desde `perfiles.json`, en vez de tener un perfil fijo hardcodeado dentro del propio archivo.

    * `procesing_reviews.py`: reemplazado el recorrido por índice (`for i in range(len(...))`) por `iterrows()`, y el `.csv` fijo hardcodeado por selección dinámica del lote filtrado más reciente (según fecha real de modificación del archivo).

    * `ingest_maestro.py` ahora importa `parse_film_id` desde `src/normalizacion.py` en vez de definirla localmente.

    * `gt_matrix_pipeline.py`: la comparación de películas pendientes ahora canonicaliza el `film_id` antes de cruzarlo contra el ground-truth, y además reporta los nombres de las películas pendientes (antes solo mostraba el conteo).

    * `main.py` reescrito por completo: el menú quedó reducido a las 7 acciones realmente funcionales hasta el momento, cada una con su mensaje de estado antes de ejecutarse.

* Arreglado

    * Bug en `procesing_profiles.py` que usaba f-strings con comillas dobles anidadas, sintaxis válida solo desde Python 3.12+ (impedía incluso importar el archivo en versiones anteriores).

    * Bug en `profiles.py` donde `menu_afinidades()` dependía de la variable `es_nuevo` como si fuera global, sin recibirla como parámetro.

    * Bug en `profiles.py` donde, al crear un perfil nuevo, `datos[nombre_perfil] = {"restrictivos": {}}` quedaba sobreescrito inmediatamente por `datos[nombre_perfil] = {"afinidad": {}}`.

    * Bug de cruce de datos entre `gt_matrix_pipeline.py` y `ingest_maestro.py`: el `film_id` de las reseñas (a veces con sufijo de año, según si Letterboxd necesitó desambiguar el título) no coincidía con el del ground-truth (que siempre lo omite), generando falsos positivos de "película pendiente de evaluar".

    * Ruta hardcodeada con backslashes de Windows en `procesing_reviews.py`, reemplazada por manejo de rutas con `pathlib` para que funcione en cualquier sistema operativo.

    * Import roto en `main.py` (`import src.embeddings`, que apuntaba a un archivo inexistente).

### [0.1.1] - 18-08-2026

* Cambios
    
    * Reajustada selección de `.csv` utilizado como ground-truth.

    * Archivo `main.py` refactorizado para acomodar las modificaciones realizadas.

* Añadido
    
    * Archivo `ingest_maestro.py` para procesar el archivo de ground-truth `dataset_maestro.csv`

### [0.1.0] - 03-08-2026
> Conseguida versión funcional del programa con todas las funcionalidades principales.

* Cambios
    
    * Añadido mecanismo básico de ingesta para el oráculo con `ingest_oraculo.py`.

    * Concretada estructura base de la función `main.py` para acceder a las funcionalidades del programa.

    * Implementada base de datos final utilizando sqlite3 para guardar las calificaciones (manuales) finales de las películas en `ground_truth.db`.

    * Refactorizados archivos `embeddings.py` y `profiles.py` para definir una función maestra local (main) y así poder importar la misma a través del archivo principal del programa, `main.py`.

    * Cambios generales para permitir sincronización y estabilidad con Google Colab: Adaptar localización de rutas con Path.cwd, acceder a sub-directorios de forma más explícita, etc.

### **Versión 0.0.1** (14-07-2026)
> Implementacion temprana de chunking para los perfiles de usuario.

* Parche 0.0.5 (31-07-2026)
    > Creado módulo `loss/` e implementadas funcionalidades principales de Ground truth:
    
    * Creación dinámica de la matriz de Verdad Base mediante `matrix.py`.

    * Script despachador `gt_matrix_pipeline` para controlar el flujo de la base de datos.

    * Utilizada álgebra de conjuntos en el *pipeline* para rastrear películas pendientes y obviar aquellas ya evaluadas.
    * Implementación de sistema generador de chunks y embedings para las reseñas
    * Correcion al sistema de generacion de usuarios

* Parche 0.0.4 (31-07-2026)

    * Añadido nuevo filtro para el procesado de la base de datos: ahora se eliminan reseñas con textos tanto completamente vacíos como con números (*presuntamente*) fuera de contexto, es decir, sin ningún tipo de texto además de los propios números.

    * Actualizada serialización de archivos extraídos desde (`extract.ipynb`) de tal forma que los archivos csv resultantes sean guardados correctamente dentro de la carpeta (`raw`) y siguiendo la convención: **prefijo**_YY-MM-DD_HH-MM-SS.

* Parche 0.0.3 (30-07-2026)
    > Implementación de base de datos: extracción y filtrado.

    * Estructuración inicial del módulo de base de datos (`db/`) para aislar la lógica de ingesta de la lógica de procesamiento.

    * Implementación del archivo de extracción (`extract.ipynb`) para la captura y guardado automatizado dentro de la carpeta de archivos crudos (`raw`).

    * Desarrollado motor de sanitización y normalización (`filter.py`) para depurar los datos extraídos, prepararlos para su vectorización y almacenarlos dentro de la carpeta de archivos procesados (`result`).

* Parche 0.0.2
    > Implementacion de sistema de embeddings para los perfiles de usuario.
    * Creación y finalización de entorno de creación de perfiles cinéfilos de usuarios (nombre perfil, filtros, afinidades)