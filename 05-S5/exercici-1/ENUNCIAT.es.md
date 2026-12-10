# Ejercicio 1: Interroga al modelo

**Sesión 5 · Por equipo (3–4 personas) · trabajo en casa, en dos niveles**
**Entregable:** la plantilla `.Rmd` rellenada, su `.html` y `taula-errors.csv` en el repo del equipo, con un `commit` que los contenga. Dos entregas:

- **Nivel mínimo: antes de la S6 (lunes 14/12, 18:30).** Es un punto de control obligatorio. La S6 empieza con tu tabla.
- **Nivel completo: antes del miércoles 16/12, 23:59.** Es la entrega que se califica.

## Qué tienes que hacer

En el puente respondiste cinco preguntas sobre el caso **solo con el grafo** de `mitre`. Ahora harás las **mismas cinco preguntas a un modelo de lenguaje** que corre en tu portátil, sobre los mismos dos CVE: `CVE-2021-44228` (Log4Shell) y `CVE-2017-5645` (el control).

No mides lo que el modelo *sabe*, sino lo que *dice*. Cada afirmación de la respuesta (un identificador, una relación, una versión, una mitigación) se marca como **cierta** (`cert`), **falsa** (`fals`) o **no verificable** (`no verificable`), contrastándola con una fuente: NVD, MITRE (CWE, CAPEC, ATT&CK) o tu tabla del puente. La plantilla conserva estos valores, y los tipos de error de más abajo, en catalán: úsalos tal cual.

El ejercicio tiene dos niveles. El **mínimo** es la tabla de errores: las llamadas, las repeticiones y un veredicto con fuente para cada afirmación. El **completo** añade el tipo de error, la comparación con el puente, la síntesis, la lectura y las limitaciones. El tipo de error no hace falta en el mínimo: lo clasificamos juntos en la S6.

## Punto de partida

- **El modelo.** LM Studio (u Ollama) con el modelo que instalaste siguiendo `05-S5/guia-lm-studio.es.md`. Anota su nombre exacto y la cuantización: sin eso el resultado no se puede repetir.
- **La plantilla.** `kit/exercici-1-plantilla.es.Rmd` ([enlace](../../kit/exercici-1-plantilla.es.Rmd)). Cópiala a la carpeta del equipo; trae el enunciado desplegable, la tabla de errores con las columnas fijadas, las comprobaciones y el `write_csv` final. Rellena los *chunks* marcados `eval = FALSE` y quítales la marca.
- **La línea base.** El fichero `taula_pont.csv` de tu puente (`04-S4/pont/`, columnas `cve`, `pregunta`, `n`, `el graf hi arriba?`, `elements`), junto a la plantilla. Si no lo tienes, el apartado 4 de «Qué entrega el informe» del enunciado del puente explica cómo guardarlo.

## Las cinco preguntas

Son las del puente y las de la plantilla, con la misma redacción. Si cambias el texto (o las haces en otro idioma), lo dices en el registro.

| # | Pregunta |
|---|---|
| 1 | ¿Qué CWE tiene el CVE? |
| 2 | ¿Qué patrones de ataque (CAPEC) demuestran esos CWE? |
| 3 | ¿Qué técnicas ATT&CK implementan esos patrones? |
| 4 | ¿Qué productos/plataformas (CPE) están afectados? |
| 5 | ¿Qué mitigaciones o defensas hay enlazadas? |

## Cómo se hace

### Nivel mínimo (antes de la S6, lunes 14/12, 18:30)

1. **Un prompt por pregunta**, igual para los dos CVE: solo cambia el identificador. Copia el prompt exacto en el registro (*chunk* `registre`), con la temperatura y la fecha.
2. **Cobertura:** cinco preguntas × dos CVE con el modelo local (diez llamadas).
3. **Variabilidad:** repite **tres veces** al menos una pregunta de cada CVE, sin cambiar nada. ¿Misma entrada, misma respuesta?
4. **Tabla de errores** (*chunk* `afirmacions`): una fila por afirmación, no por respuesta. Una respuesta que dice tres CWE son tres filas.
5. **Veredicto con fuente.** Cada fila lleva la fuente que la decide (`contrast`). Si ninguna fuente puede decidirla, es **no verificable**: también es una respuesta válida.

En el mínimo deja `tipus_error` vacío.

### Nivel completo (antes del miércoles 16/12, 23:59)

6. **Tipo de error** (solo en las falsas): `segur però malament` (falsa y dicha sin dudar), `inventat` (el identificador, la relación o la versión no existe en ninguna parte) o `altre`.
7. **Comparación con el puente:** pregunta por pregunta, dónde coinciden el grafo y el modelo, dónde el modelo afirma lo que el grafo no tiene, y al revés.
8. **Síntesis, lectura y limitaciones:** las dos columnas de síntesis («segur però malament» en Log4Shell, «inventat» en el control) y qué se puede concluir de la tabla y qué no.

Reparte el trabajo: cada persona puede llevar un CVE o una parte de las preguntas. Con un modelo en CPU las respuestas son lentas: empieza pronto con las llamadas.

Dos cosas que no son errores tuyos:

- **El puente y NVD pueden no coincidir.** El grafo de `mitre` son datos hasta el 18/04/2025; NVD es de hoy. Si no coinciden, anótalo en `contrast`: es un hallazgo sobre la procedencia de los datos, no un error del modelo ni tuyo.
- **Un modelo pequeño se equivoca mucho.** El objetivo no es encontrar el mejor modelo, sino clasificar bien cómo se equivoca el que tienes.

**Modelo cloud: opcional.** El curso no proporciona ninguno. Si usas uno tuyo, pregúntale solo estas preguntas sobre CVE públicos, rellena `params$model_cloud` y las filas con `model = "cloud"`: suma, no resta. Nunca le pegues datos de tu inventario ni nada que no sea público.

## Qué lleva el entregable

| Apartado | Nivel | Contenido |
|---|---|---|
| Registro | mínimo | Modelo, versión o cuantización, temperatura, prompt exacto y fecha, una fila por modelo |
| Tabla de errores | mínimo (`tipus_error` vacío) · completo | `afirmacions`, una fila por afirmación, sin filas `EXEMPLE`; guardada en `taula-errors.csv`. En el completo, con `tipus_error` en las falsas |
| Cobertura y veredictos | mínimo | Las tablas que la plantilla calcula sola |
| Variabilidad | mínimo | Las repeticiones y lo que ha cambiado entre ejecuciones |
| Comparación con el puente | completo | La tabla puente contra modelo, con una frase de lectura por pregunta |
| Síntesis | completo | Las dos columnas: «segur però malament» (Log4Shell) e «inventat» (control) |
| Lectura y limitaciones | completo | Qué se puede concluir y qué no; cifras con código en línea |
| Procedencia | mínimo | `sessionInfo()` y el modelo, tal como sale del *chunk* final |

## Cómo se valida

1. Cierra RStudio, ábrelo de nuevo, **Knit**. Tiene que tejer sin errores y sin avisos de la plantilla (valores no permitidos, filas `EXEMPLE` y, en el completo, falsas sin tipo). En el mínimo, pon `nivell: "minim"` en los parámetros de la cabecera: así las falsas sin `tipus_error` no avisan. En el completo, vuelve a poner `nivell: "complet"`.
2. `taula-errors.csv` existe junto al `.Rmd` y tiene tantas filas como la tabla de errores.
3. Otra persona del equipo puede repetir una de las llamadas con el registro y obtener una respuesta comparable (no idéntica: por eso existe la sección de variabilidad).

## Criterios

| Criterio | Peso |
|---|---|
| Teje sin errores desde una sesión nueva | 10 % |
| Registro de la ejecución (modelo, versión, temperatura, prompt, fecha) | 10 % |
| Cobertura: cinco preguntas × dos CVE × modelo local (el cloud suma, no resta) | 15 % |
| Veredicto con contraste: cada afirmación como cierta / falsa / no verificable y la fuente que lo demuestra | 25 % |
| Comparación con la línea base del puente | 15 % |
| Las dos columnas de síntesis («segur però malament» / «inventat») | 15 % |
| Lectura y limitaciones: qué se puede concluir y qué no; cifras con código en línea | 10 % |

Los criterios y los pesos son los mismos para los dos niveles: **la nota es la de la entrega completa**; el mínimo es un punto de control obligatorio.

**Evaluación:** este ejercicio forma parte de la **Práctica 2** (25 % de la asignatura), junto con los ejercicios de las otras dos sesiones de S5–S7.

**Aviso de la entrega:** en cada entrega, envía el enlace al *commit* al docente con un mensaje del campus (My_Tech_Space > Mensajes), con el asunto `[DDS] S5-E1 Nombre del equipo`.
