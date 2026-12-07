# Ejercicio 1 — Tu primer informe reproducible

**Sesión 2 · Individual · 90 min (1a: 15 min en clase, 1b: 30 min en clase, el resto en casa)**
**Entregable:** un archivo `.Rmd` y su `.html` en tu repo personal, con un `commit` que los contenga.
**Entrega:** miércoles 02/12/2026, 23:59 · Práctica 1 (véase «Entrega y evaluación» al final).

## Qué tienes que hacer

Construye un informe en R Markdown que responda, con datos reales de vulnerabilidades, tres preguntas. El informe tiene que tejerse (`knit`) a HTML **de una sola pasada**, sin tocar nada a mano, desde una sesión de R nueva.

## Punto de partida

Usa la plantilla de la asignatura (`templates/dds-template.es.Rmd`; copia en tu repo). Los datos son la tabla `cve.nist` del paquete `mitre`, rama `dds-2026` (versión `1.0.0.9100`; **no** la de CRAN). Instalación y comprobación: la guía de instalación de [`01-S1`](../../01-S1/guia-instalacio.es.md).

Compruébalo antes de nada:

```r
packageVersion("mitre")   # 1.0.0.9100
nrow(mitre::cve.nist)     # 210804
```

Si te sale `1.0.0` o una tabla con 25 filas, tienes el paquete de CRAN: desinstálalo y sigue la guía.

Para consultar la sintaxis de R Markdown (cabecera YAML, *chunks*, opciones), tienes la [hoja de referencia de Posit](https://opensource.posit.co/resources/cheatsheets/rmarkdown/rmarkdown.pdf).

## 1a — Teje la plantilla y hazla tuya

La plantilla ya lleva un informe mínimo que funciona: un histograma de la puntuación CVSS v3, una tabla de resumen y tres limitaciones. No la tienes que escribir de cero; la tienes que **tejer, entender y modificar**.

1. Copia la plantilla en tu repo, pon tu nombre en `params$equip` y haz **Knit** sin tocar nada más. Tiene que funcionar tal cual.
2. Cambia el ancho de barra del histograma (`binwidth`) y vuelve a tejer. Deja el que enseñe mejor la forma y di por qué en una frase.
3. El README de `mitre` hace el mismo gráfico con una sola línea, `hist(mitre::cve.nist$cvss3.score)`. Pruébala en la consola: ¿qué hace con los CVE que no tienen puntuación v3, y dónde lo dice?
4. Escribe **dos frases** que interpreten la forma de la distribución. Las cifras que cites (cuántos CVE hay en el gráfico, cuántos se han excluido) tienen que venir de **código en línea** (`` `r ...` ``), no de haberlas copiado a mano.

> Pista: no todos los CVE tienen puntuación v3. La plantilla los excluye con un `filter()`; tu texto tiene que decir cuántos son.

## 1b — Ampliación: CVE por año y CWE más frecuentes

1. **CVE por año de publicación.** Saca el año de `published.date` con `lubridate::year()`, **fijando antes la zona horaria a UTC** (`lubridate::with_tz(published.date, "UTC")`), y cuenta cuántos CVE hay cada año. Ya lo hiciste en el ejercicio 0 con `table()`; ahora tiene que quedar en un gráfico y en una tabla dentro del informe. Sin fijar la zona, el año de un centenar de CVE depende del ordenador que teje, y tu resultado no sería el mismo que el de alguien en otro huso horario.
2. **Top 10 de CWE.** La columna `problem.type` es una cadena de texto con formato JSON, por ejemplo `["CWE-20","CWE-400","CWE-502"]`. Extrae los identificadores con `stringr::str_extract_all(cve.nist$problem.type, "CWE-\\d+")`, guárdalos en un solo vector y cuéntalos con `table()`. Muestra los diez más frecuentes en una tabla con `knitr::kable()`, con el nombre de cada CWE. El nombre está en `mitre::cwe.weaknesses`; enlazar dos tablas (un *join*) es materia de la S3, y por eso aquí tienes la línea hecha (`taula` es el resultado de `table()` ordenado de más a menos):

   ```r
   top10 <- tibble(cwe = names(taula)[1:10], mencions = as.integer(taula[1:10])) |>
     left_join(mitre::cwe.weaknesses |> transmute(cwe = paste0("CWE-", ID), nom = Name), by = "cwe")
   ```

   (`taula`, `mencions` y `nom` son palabras en catalán que significan «tabla», «menciones» y «nombre»: son solo nombres, y el código es el mismo en los tres idiomas.)

3. **El caso.** Busca en `cve.nist` los dos CVE del caso del curso (`CVE-2021-44228` y `CVE-2017-5645`) y muestra su `cve.id`, su `problem.type` y su puntuación v3 en una tabla.
4. **Limitaciones.** Escribe tres puntos sobre lo que este informe **no** te dice (véanse las preguntas de abajo).

## Preguntas que tienes que responder en el texto

- ¿Cuántos CVE tienes en total, cuántos tienen puntuación v3 y cuántos tienen al menos un CWE? (Tres cifras, todas con código en línea.)
- El 2025 tiene menos CVE que el 2024. ¿Quiere decir que hay menos vulnerabilidades? ¿Qué dice `max(published.date)`?
- Mira los años anteriores a 2017. ¿Te parece que la cifra describe la realidad o la *muestra*? ¿Cómo lo podrías comprobar?
- Los CWE que has contado, ¿son CWE por **CVE** o por **mención**? ¿Qué diferencia hay?

## Las cuatro reglas, aplicadas

Antes de entregar, comprueba que tu informe las cumple:

| Regla | Comprobación |
|---|---|
| Proyecto portable | Ninguna ruta absoluta (`C:\...`); ningún `setwd()`. |
| Ninguna manipulación manual de datos | Ningún número copiado de la consola al texto; nada de Excel por en medio. |
| Resultados conectados con el texto | Cada cifra del texto es código en línea. |
| Control de versiones | `git log` muestra el `.Rmd` y el `.html` en un `commit`. |

## Cómo se valida

1. Cierra RStudio, ábrelo de nuevo, **Knit**. Si falla o cambia el resultado, no es reproducible.
2. Otra persona (el docente, un compañero) tiene que poder hacer lo mismo con tu repo y obtener el mismo HTML salvo la fecha.
3. La sección *Procedencia* (`sessionInfo()`) tiene que decir la versión de `mitre`.

## Criterios

| Criterio | Peso |
|---|---|
| Se teje sin errores desde una sesión nueva | 30 % |
| Gráfico y tabla de CVE por año y tabla del top 10 de CWE, correctos (el gráfico y la tabla que ya lleva la plantilla no cuentan) | 25 % |
| Cifras del texto conectadas con el código | 20 % |
| Interpretación y limitaciones honestas | 15 % |
| Versionado en git, sin rutas absolutas | 10 % |

## Entrega y evaluación

- **Fecha límite:** miércoles 02/12/2026, 23:59.
- **Cómo:** sigue «Com es lliura cada exercici» del README del repositorio de alumnos (el README está en catalán; en resumen: repo privado, el docente como colaborador y el enlace al *commit* por mensaje del campus (My_Tech_Space > Missatges) con el asunto `[DDS] S2-E1 Nombre Apellido`).
- **Evaluación:** este ejercicio es el 20 % de la **Práctica 1**, que vale el 20 % de la asignatura. La Práctica 1 la forman el ejercicio 1 (S2, 20 %), el ejercicio 2 (S3, 30 %), el ejercicio 3 (S4, 20 %) y el ejercicio-puente (30 %).
