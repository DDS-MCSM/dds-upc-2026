# Ejercicio 3 — Exploración visual del caso

**Sesión 4 · Por equipo (3–4 personas) · 20 min en clase, el resto en casa**
**Entregable:** un fichero `.Rmd` y su `.html` en el repo del equipo (el de uno de los miembros, el mismo del 2b), con un `commit` que los contenga. Se entrega el mismo día que el puente (09/12, 23:59).

## Qué tienes que hacer

Mirar el caso del curso con **gráficos**, no con tablas. Partes del ejercicio 2b: el caso (Log4Shell y el CVE de control) y el recuento de plataformas ya los tienes; **no los rehagas**, reutilízalos. Después haces **al menos tres gráficos con `ggplot2`** sobre `cve.nist` y los interpretas.

El informe tiene que tejerse (`knit`) de una sola pasada, desde una sesión de R nueva, como en los ejercicios 1 y 2.

## Punto de partida

- Plantilla de la asignatura (`templates/dds-template.es.Rmd`) y `mitre` de la rama `dds-2026` (`packageVersion("mitre")` tiene que dar `1.0.0.9100`). Paquetes: `tidyverse` (trae `ggplot2`, `dplyr`, `tidyr`, `stringr`) y `lubridate`.
- Para consultar la sintaxis de R Markdown (cabecera YAML, *chunks*, opciones), tienes la [hoja de referencia de Posit](https://opensource.posit.co/resources/cheatsheets/rmarkdown/rmarkdown.pdf).
- **La tabla del caso del 2b.** Copia en tu `.Rmd` los *chunks* `cas` y `plataformes` del ejercicio 2b (filtrar `cve.nist` a `CVE-2021-44228` y `CVE-2017-5645`, y contar las entradas `apache:log4j` con `str_count()`). Es el punto de entrada: aquí no se rehace. (`cas` y `plataformes` son las palabras catalanas para «caso» y «plataformas»: solo son nombres de chunk, iguales en los tres idiomas.)
- **Columnas que usarás** (todas están en `cve.nist`):

  | Columna | Contenido |
  |---|---|
  | `cvss3.score` | nota CVSS v3 (0–10); `NA` si el CVE no tiene |
  | `cvss3.vector` | el vector de la nota (`CVSS:3.1/AV:N/AC:L/…`); está en la S4 y en el puente, aquí es opcional |
  | `published.date` | fecha y hora de publicación (zona horaria: conviértela a UTC, como en la S2) |
  | `description` | texto de la descripción |
  | `problem.type` | cadena con los CWE (`["CWE-20","CWE-400","CWE-502"]`) |

## Los gráficos

Tres gráficos, uno por cada pregunta. Cada uno con **título, etiquetas de eje con unidades** y el tipo de gráfico que corresponde al tipo de variable (una cuantitativa: histograma; una cuantitativa por categorías: diagrama de caja; el tiempo en el eje X: puntos o línea).

1. **El CVSS de Log4Shell frente a la distribución global.** Distribución de `cvss3.score` de todos los CVE con nota, con el lugar de los dos CVE del caso marcado. Quita los `NA` y explica en una frase cuántos son.
2. **Los CVE que comparten CWE con el caso.** Pasa `problem.type` a una fila por pareja CVE–CWE (la misma expresión regular del 2b y `tidyr::unnest_longer()`), quédate con los CWE de Log4Shell y mira la nota CVSS de los CVE de **cada** CWE, con los dos CVE del caso resaltados.
3. **La línea temporal de los CVE que hablan de `log4j`.** Filtra `description` con `grepl("log4j", description, ignore.case = TRUE)` y dibújalos por fecha de publicación, con la nota en el eje Y y los dos CVE del caso etiquetados.

*Un cuarto gráfico es opcional* (no suma puntos, pero el docente lo leerá): por ejemplo, el mismo gráfico 3 con color según si la configuración vulnerable lleva `apache:log4j` (el recuento del 2b aplicado a todos los CVE del filtro).

## Preguntas que tienes que responder en el texto

Una frase por gráfico, en dos partes: **qué se ve** y **qué no se puede concluir**. Todas las cifras, con código en línea (ningún número escrito a mano).

- Gráfico 1: ¿cuántos CVE tienen exactamente la nota de Log4Shell, y qué % de los CVE con nota tienen 9,0 o más?
- Gráfico 2: ¿cuántos CVE comparten al menos un CWE con Log4Shell? ¿Cuántos comparten los tres?
- Gráfico 3: ¿cuántos CVE mencionan `log4j`? ¿Cuántos se publican entre diciembre de 2021 y enero de 2022? ¿Están todos porque afectan a Log4j?
- *Un gráfico sugiere tres nuevas.* Escribe **una** pregunta que el gráfico que más te ha sorprendido te deje abierta.

## Qué lleva el entregable

| Apartado | Contenido |
|---|---|
| Entrada | Los *chunks* `cas` y `plataformes` del 2b, reutilizados |
| Gráficos | Los tres (o cuatro) gráficos, con el código visible (`echo = TRUE`) |
| Texto | Las respuestas de arriba, con limitaciones honestas |
| Procedencia | `sessionInfo()` con la versión de `mitre` y de `ggplot2` |

## Cómo se valida

1. Cierra RStudio, ábrelo de nuevo, **Knit**. Si falla o cambia el resultado, no es reproducible.
2. Otra persona del equipo tiene que poder hacer lo mismo con el repo y obtener el mismo HTML salvo la fecha.
3. Cada gráfico se entiende **sin leer el código**: título, ejes con unidades, leyenda si hay color.

## Criterios

| Criterio | Peso |
|---|---|
| Se teje sin errores desde una sesión nueva | 20 % |
| Gráfico 1 · CVSS del caso frente a la distribución: geom adecuado, `NA` tratados, casos marcados, título y ejes | 15 % |
| Gráfico 2 · CVE con los mismos CWE: datos en filas tidy, un grupo por CWE, casos resaltados | 15 % |
| Gráfico 3 · Línea temporal de los CVE de `log4j`: fecha en UTC, casos etiquetados, filtro por texto correcto | 15 % |
| Entrada: reutiliza la tabla del caso del 2b (no la rehace) | 10 % |
| Lectura: por gráfico, qué se ve y qué no se puede concluir; cifras con código en línea | 15 % |
| Reproducibilidad y versionado: sin rutas absolutas ni cifras escritas a mano, con `commit` | 10 % |

## Entrega y evaluación

- **Fecha límite:** miércoles 09/12/2026 (el mismo día que el puente), 23:59.
- **Cómo:** sigue «Com es lliura cada exercici» del README del repositorio de alumnos (el README está en catalán; en resumen: repo privado, el docente como colaborador y el enlace al *commit* por mensaje del campus (My_Tech_Space > Missatges) con el asunto `[DDS] S4-E3 Nombre del equipo`).
- **Evaluación:** este ejercicio es el 20 % de la **Práctica 1**, que vale el 20 % de la asignatura. La Práctica 1 la forman el ejercicio 1 (S2, 20 %), el ejercicio 2 (S3, 30 %), el ejercicio 3 (S4, 20 %) y el ejercicio-puente (30 %).

Este entregable continúa el 2b y prepara el puente.
