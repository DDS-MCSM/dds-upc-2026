# Ejercicio 2 — El inventario y el caso

**Sesión 3 · 2a individual, 2b por equipo (3–4 personas) · 2a: 25 min en clase · 2b: 30 min en clase, el resto en casa**
**Entregable:** dos informes, cada uno con su `.Rmd`, su `.html` y un `commit`: el **2a** en tu repo personal; el **2b**, uno por equipo, en el repo de uno de los miembros (el «repo del equipo»).
**Entrega:** domingo 06/12/2026, 23:59 · Práctica 1 (ver «Entrega y evaluación» al final).

## Qué tienes que hacer

Dos tareas con datos distintos y una conclusión común:

- **2a (individual).** Convertir el inventario de software de tu portátil (un JSON) en un data frame **tidy**.
- **2b (por equipo).** Describir Log4Shell y su CVE de control con los datos de `mitre`, y después **casar tu inventario con los CPE** y medir cuánto queda sin casar.

Cada informe tiene que tejerse (`knit`) de una sola pasada, desde una sesión de R nueva, como en el ejercicio 1.

## Punto de partida

- Plantilla de la asignatura (`templates/dds-template.es.Rmd`) y `mitre` de la rama `dds-2026` (`packageVersion("mitre")` tiene que dar `1.0.0.9100`). El mismo kit del ejercicio 1.
- Para consultar la sintaxis de R Markdown (cabecera YAML, *chunks*, opciones), tienes la [hoja de referencia de Posit](https://opensource.posit.co/resources/cheatsheets/rmarkdown/rmarkdown.pdf).
- Paquetes: `jsonlite`, `tidyr`, `dplyr`, `stringr` (todo esto viene con `tidyverse`, más `jsonlite`).
- **El inventario.** Dos opciones:
  1. **Tu inventario (recomendado):** ejecuta `03-S3/tools/collect-software.ps1` en tu portátil Windows antes de clase. Las instrucciones, qué recoge y qué no, y la regla de privacidad están en [`03-S3/tools/README.es.md`](../tools/README.es.md). Resultado: `outputs\raw-software.json`.
  2. **La muestra anónima** (82 programas de un PC Windows): `03-S3/tools/data-sample/inventory-sample.json`. Es la vía si tienes macOS o Linux, o no quieres ejecutar nada.

**Regla: el JSON no se sube a ningún sitio.** El inventario es un perfil de tu máquina y de ti. El fichero se queda en tu portátil. El `.gitignore` del repositorio de alumnos lo excluye, pero **tu repo personal no tiene ninguno hasta que se lo pongas**: copia en él `templates/personal-repo.gitignore` con el nombre `.gitignore` antes del primer `commit`. En el entregable solo van **agregados** (recuentos, porcentajes) y **una muestra de 20 filas elegidas por ti**; nunca los títulos crudos enteros.

Pon la ruta del inventario en un parámetro del YAML (`params: inventari: ...`) y hazla **relativa**: así cambiar de la muestra a tu inventario es cambiar una línea, y el proyecto sigue siendo portable (ningún `C:\...`, ningún `setwd()`). (`inventari` es «inventario» en catalán: es solo un nombre, y el código es el mismo en los tres idiomas.)

## 2a — Del inventario a un data frame tidy

El JSON tiene cinco bloques: `CollectedAt`, `Tools` (herramientas de línea de órdenes), `Appx` (paquetes de la Store), `Programs` (programas instalados) y `Errors`. Léelo con `jsonlite::fromJSON()`.

1. **Una fila por programa.** Junta `Programs` y `Appx` en **un solo** data frame con estas columnas:

   | Columna | Contenido |
   |---|---|
   | `vendor` | el editor, de `Publisher`, limpio |
   | `product` | el nombre, de `DisplayName` (o `Name` en `Appx`), sin versión ni arquitectura |
   | `version` | `DisplayVersion` (o `Version`) |
   | `source` | `programs` o `appx` |

   Pistas: `Tools` no entra. En `Appx` el editor es un certificado (`CN=…, O=…, L=…`): `tidyr::extract()` o una expresión regular sacan la organización. `tidyr::unnest()` sirve para apilar dos tablas.
2. **Limpieza.** `product` no tiene que llevar la versión (`7-Zip 26.05 (x64 edition)` → `7-zip`) ni la arquitectura (`x64`, `64-bit`). Escribe las reglas como funciones y di en el texto cuáles son.
3. **Los casos difíciles se quedan.** Cualquier campo puede ser `null` (`NA` en R): no se borran filas ni se inventan valores. `Errors` puede venir vacío y no es ningún problema.
4. **Describe el resultado** con tres cifras (todas con código en línea): cuántas filas, cuántas de cada `source`, cuántas con `vendor` o `version` a `NA`.

Con el inventario propio el resultado tiene **el mismo formato** que con la muestra: las mismas cuatro columnas.

## 2b — El caso y el casamiento con CPE

### El caso (Log4Shell y el control)

Filtra `cve.nist` a `CVE-2021-44228` y `CVE-2017-5645`.

1. **CWE.** Extráelos de `problem.type` con `stringr::str_extract_all(problem.type, "CWE-\\d+")`; deja **una fila por par CVE–CWE** (`tidyr::unnest_longer()`) y añade el nombre de cada CWE desde `mitre::cwe.weaknesses`.
2. **Plataformas.** Cuenta las entradas `apache:log4j` de cada CVE con `str_count(vulnerable.configuration, "cpe:2.3:a:apache:log4j")`. **No parsees el JSON**: Log4Shell tiene unos 49 KB, y contar la cadena basta. Explica en una frase qué cuenta realmente este número.
3. **Gravedad.** CVSS v3 (`cvss3.score`, `cvss3.severity`).
4. **Tabla del caso:** CVE, CWE, plataformas (`apache:log4j`) y CVSS, con `knitr::kable()`.

### El inventario y `cpe.nist`

El 2b es **un solo informe por equipo**, pero cada inventario se queda en el portátil de su dueño. El informe del equipo parte del código del 2a de uno de los miembros (copiad sus *chunks* de lectura y limpieza) y tiene que tejer con la **muestra pública** (`params$inventari` apunta a ella por defecto). Después, cada miembro lo teje en su portátil con su inventario y aporta al equipo **solo sus dos porcentajes**; el informe los recoge en una tabla (un `tibble` escrito a mano, una fila por miembro). Son las únicas cifras del informe que no salen del código: decidlo en el texto.

`cpe.nist` tiene 1,39 millones de filas (una por versión) y ocupa unos 400 MB en memoria. **No hagas el join directamente con ella.**

1. Redúcela a pares únicos: `distinct(cpe.nist, vendor, product)` (unos 140.000).
2. Escribe `vendor` y `product` del inventario como lo hace CPE (minúsculas, guiones bajos) y haz un `left_join` del inventario de 2a con estos pares.
3. Calcula el **% de filas casadas** (las que tienen par en CPE) y, aparte, el % de filas en las que **al menos el vendor** existe en CPE.
4. **Un resultado en el que la mayoría de filas quedan a `NA` es lo esperado.** No es un error: es el punto de partida de la S6. Aquí se trata de **medirlo y explicarlo**, no de arreglarlo.

## Preguntas que tienes que responder en el texto

- ¿Cuántos CWE cita cada CVE del caso? ¿Cuál es común? (Cifras con código en línea.)
- ¿Cuántas entradas `apache:log4j` tiene cada CVE, y por qué no quiere decir «cuántos productos vulnerables»?
- ¿Qué % de las filas del inventario casan con un par *vendor-product* de CPE, y qué % tienen al menos el vendor en CPE? ¿Qué te dice la diferencia?
- Da **tres motivos concretos**, con ejemplos de tu inventario, por los que un título no casa.
- *¿De quién es este inventario?* ¿Qué dice de ti y qué puedes publicar? (Dos frases.)

## Qué lleva el entregable

| Apartado | Contenido |
|---|---|
| 2a (individual) | El data frame tidy: **estructura** (`str()` o `glimpse()`), recuentos y una **muestra de 20 filas elegidas por ti** (con una línea de por qué las has elegido). Ninguna tabla con todo el inventario |
| 2b (por equipo) | La tabla del caso (CVE, CWE con nombre, plataformas, CVSS) y el % de filas casadas con CPE: calculado con la muestra, más la tabla con los porcentajes de cada miembro |
| Texto | Las respuestas de arriba, con limitaciones honestas |
| Procedencia | `sessionInfo()` con la versión de `mitre`; `params$inventari` sin ruta absoluta |

El entregable **no incluye** los títulos crudos del inventario, ni el JSON, ni el nombre de usuario o de la máquina.

## Las reglas de privacidad, aplicadas

| Regla | Comprobación |
|---|---|
| El JSON no se sube | `git status` no muestra `outputs/` ni ningún `.json` de inventario; el repo tiene el `.gitignore` de `templates/personal-repo.gitignore` |
| Solo agregados y 20 filas elegidas | Ningún `print(inventari)` ni tabla entera en el `.html` |
| Ninguna ruta absoluta | `params$inventari` es relativo; ninguna ruta de unidad de disco ni de carpeta de usuario en el texto |

## Cómo se valida

1. Cierra RStudio, ábrelo de nuevo, **Knit**. Si falla o cambia el resultado, no es reproducible.
2. Cambia `params$inventari` de la muestra a tu JSON (o al revés): el informe tiene que tejer igual, con otras cifras.
3. Otra persona tiene que poder hacer lo mismo con tu repo (con la muestra, que es pública) y obtener el mismo HTML salvo la fecha.

## Criterios

| Criterio | Peso |
|---|---|
| Teje sin errores desde una sesión nueva, con la muestra y con el inventario propio | 20 % |
| 2a · Data frame tidy: una fila por programa, cuatro columnas, `source`, limpieza con reglas escritas | 25 % |
| 2b · Tabla del caso correcta: CWE con nombre, plataformas `apache:log4j`, CVSS | 20 % |
| 2b · Casamiento con CPE: join contra pares únicos, % de filas casadas y diagnóstico | 15 % |
| Interpretación: por qué casan tan pocas y qué dice el inventario de ti | 10 % |
| Privacidad y versionado: sin JSON ni títulos crudos, sin rutas absolutas, con `commit` | 10 % |

## Entrega y evaluación

- **Fecha límite:** domingo 06/12/2026, 23:59.
- **Cómo:** sigue «Com es lliura cada exercici» del README del repositorio de alumnos (el README está en catalán; en resumen: repo privado, el docente como colaborador y el enlace al *commit* por mensaje del campus (My_Tech_Space > Missatges) con el asunto `[DDS] S3-E2 Nombre Apellido` para el 2a y `[DDS] S3-E2 Nombre del equipo` para el 2b).
- **Evaluación:** este ejercicio es el 30 % de la **Práctica 1**, que vale el 20 % de la asignatura. La Práctica 1 la forman el ejercicio 1 (S2, 20 %), el ejercicio 2 (S3, 30 %), el ejercicio 3 (S4, 20 %) y el ejercicio-puente (30 %).

Este entregable es la entrada de la S4 y del puente.
