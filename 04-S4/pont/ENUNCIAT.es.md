# Ejercicio-puente S4 → S5 — El grafo del caso

**Por equipo (3–4 personas) · semana del 7/12 · entrega: miércoles 09/12, 23:59**
**Entregable:** un fichero `.Rmd` y su `.html` en el repo del equipo (el de uno de los miembros, el mismo del 2b), con un `commit` que los contenga. Se entrega el mismo día que el ejercicio 3.

## Qué tienes que hacer

En la Parte 1 has tratado el caso con tablas y gráficos. Aquí lo tratas como un **grafo**: los estándares (CVE, CWE, CAPEC, ATT&CK, CPE y las defensas) son nodos, y las relaciones entre ellos son aristas. Construyes el grafo del caso, lo recorres desde dos CVE (`CVE-2021-44228`, Log4Shell, y `CVE-2017-5645`, el CVE de control) y respondes **cinco preguntas fijadas, solo con el grafo**. Para cada pregunta tienes que decir si el grafo llega o no.

Esta tabla es la **línea base del ejercicio 1 de la S5**, que la contrasta con un modelo de lenguaje, y se compara con el grafo de conocimiento KGCS en la S7. Guárdala bien.

El informe tiene que tejerse (`knit`) de una sola pasada, desde una sesión de R nueva.

## Punto de partida

- Plantilla: `plantilla-pont.es.Rmd` (hecha a partir de `templates/dds-template.Rmd`). Tiene el Paso 0 ya escrito y el resto de apartados con *chunks* marcados `eval = FALSE`: escribes en ellos el código y quitas `eval = FALSE`.
- Para consultar la sintaxis de R Markdown (cabecera YAML, *chunks*, opciones), tienes la [hoja de referencia de Posit](https://opensource.posit.co/resources/cheatsheets/rmarkdown/rmarkdown.pdf).
- `mitre` de la rama `dds-2026` (`packageVersion("mitre")` tiene que dar `1.0.0.9100`). Paquetes: `tidyverse` e `igraph` (viene con `mitre`).
- **Memoria.** `build_network()` con las tablas completas tarda ≈ 8 s y llega a ≈ 1,5 GB de memoria (medido en Windows, R 4.6, en el equipo del docente). Cierra lo que no uses; con menos de 4 GB libres puede fallar. Si falla por memoria, díselo al docente: no es un problema de tu código.

## Paso 0 (obligatorio) — La lista `standards` del caso

`build_network()` **sin argumentos no sirve**: usa una muestra interna aleatoria (≈ 0,2 % de los CVE, 30 % de CWE y CAPEC) que no contiene el caso y donde la cadena queda rota. Tienes que construir tu propia lista `standards` a partir de las tablas completas y pasarla a `build_network(standards = …)`.

**Regla:** solo se **filtran CVE y CPE**. CWE, CAPEC, ATT&CK, SHIELD, Engage y CAR se pasan **completas**, con los nombres de elemento de `data-raw/build_data.R` del paquete.

- CVE: `CVE-2021-44228`, `CVE-2017-5645` y los CVE con `log4j` en `description`.
- CPE: `product == "log4j"`.

El código es el de la S4. **Cópialo tal cual**; no lo cambies (si lo cambias, el grafo no será el del caso). Sus comentarios están en catalán y forman parte del código copiado; el párrafo que sigue al bloque los explica:

```r
library(mitre)
cve <- dplyr::filter(cve.nist, cve.id %in% c("CVE-2021-44228", "CVE-2017-5645") |
                     grepl("log4j", description, ignore.case = TRUE))
# Sentinelles: build_cve2cwe_edges() (dds-2026) buida TOTES les arestes CVE-CWE si el conjunt
# no té cap 'NVD-CWE-noinfo' ni cap 'NVD-CWE-Other'. Les sentinelles no tenen arestes i el graf les descarta.
sent <- cve.nist[cve.nist$problem.type %in% c('["NVD-CWE-noinfo"]', '["NVD-CWE-Other"]') &
                 !cve.nist$cve.id %in% cve$cve.id, ]
cve <- rbind(cve, sent[!duplicated(sent$problem.type), ])
cpe <- dplyr::filter(cpe.nist, product == "log4j")
s <- list(
  cpe   = list(cpe.nist = cpe),
  cve   = list(cve.nist = cve),
  cwe   = list(cwe.views = cwe.views, cwe.categories = cwe.categories, cwe.weaknesses = cwe.weaknesses),
  capec = list(capec.views = capec.views, capec.categories = capec.categories,
               capec.patterns = capec.patterns, capec.relations = capec.relations),
  attck = list(attck.tactics = attck.tactics, attck.techniques = attck.techniques,
               attck.mitigations = attck.mitigations, attck.groups = attck.groups,
               attck.software = attck.software, attck.data_component = attck.data_component,
               attck.data_relations = attck.data_relations, attck.relations = attck.relations),
  shield = list(shield.tactics = shield.tactics, shield.techniques = shield.techniques,
                shield.procedures = shield.procedures, shield.use_cases = shield.use_cases,
                shield.opportunities = shield.opportunities, shield.relations = shield.relations),
  engage = list(engage.goals = engage.goals, engage.approaches = engage.approaches,
                engage.activities = engage.activities, engage.av = engage.av, engage.relations = engage.relations),
  car = list(car.analytics = car.analytics, car.model = car.model, car.coverage = car.coverage,
             car.implementations = car.implementations, car.sensors = car.sensors, car.relations = car.relations)
)
# build_capec_nodes() i build_cwe2cwe_edges() (dds-2026) llegeixen el 'standards' del paquet (la mostra)
# i no l'argument: sense això, CAPEC i CWE-CWE surten de la mostra i la cadena es trenca.
utils::assignInNamespace("standards", s, ns = "mitre")
net <- build_network(standards = s, as_igraph = TRUE)
```

**Por qué hay tres líneas que no esperabas** (los centinelas del `cve` y `assignInNamespace`). `build_network()` de la rama `dds-2026` tiene dos errores que solo se ven con una lista propia: (1) si el conjunto de CVE no tiene ningún `NVD-CWE-Other`, borra **todas** las aristas CVE → CWE; (2) los nodos CAPEC y las aristas CWE-CWE los lee del `standards` del paquete (la muestra) y no del argumento. Estas líneas lo evitan en el aula; no hace falta que las modifiques ni que corrijas el paquete.

**Comprobación del Paso 0.** El grafo tiene que tener **4.145 nodos y 30.230 aristas**. Si no, la lista no es la del caso: detente y revísala antes de continuar. Anota también el tiempo y la memoria que ha costado en vuestro equipo (en la plantilla está el código para el tiempo y el *heap* de R).

Los nodos de `igraph` llevan el identificador (`CVE-2021-44228`, `CWE-20`, `T1574.007`…) en `V(net)$label`; `name` es un número interno. La familia es `V(net)$group` (`cve`, `cwe`, `capec`, `attck`, `cpe`, `shield`, `engage`, `car`) y el tipo `V(net)$type`.

## Qué entrega el informe

1. **(a) El subgrafo del caso.** Los dos CVE y lo que llega a ellos en tres pasos; nodos y aristas, por familia.
2. **(b) Las listas encontradas.** Los CWE, los CAPEC y las técnicas ATT&CK que encuentra la cadena CVE → CWE → CAPEC → ATT&CK para cada CVE.
3. **(c) Las cinco preguntas**, para los **dos** CVE:

   | # | Pregunta |
   |---|---|
   | 1 | ¿Qué CWE tiene el CVE? |
   | 2 | ¿Qué patrones de ataque (CAPEC) demuestran esos CWE? |
   | 3 | ¿Qué técnicas ATT&CK implementan esos patrones? |
   | 4 | ¿Qué productos/plataformas (CPE) están afectados? |
   | 5 | ¿Qué mitigaciones o defensas hay enlazadas? |

4. **Una tabla base** (`taula_pont`): una fila por CVE y pregunta, con las columnas `cve`, `pregunta`, `n`, `el graf hi arriba?` y `elements`, **guardada también en `taula_pont.csv`** junto al `.Rmd` (`readr::write_csv(taula_pont, "taula_pont.csv")`) y subida al repo: los ejercicios de la S5 y la S7 la leen con este nombre. (Los nombres del objeto y de las columnas están en catalán y se quedan así en los tres idiomas: `taula_pont` = «tabla del puente», `pregunta` = «pregunta», `el graf hi arriba?` = «¿llega el grafo?», `elements` = «elementos».)
5. **Lectura**: por pregunta, qué dice el grafo y qué no se puede concluir.

## Solo con el grafo, y qué quiere decir «llega»

Las respuestas de (c) tienen que salir de `igraph` (`neighbors()`, `adjacent_vertices()`, `neighborhood()`, `distances()`, `shortest_paths()`), **no** de volver a filtrar `cve.nist` ni ninguna otra tabla. Las tablas solo entran en el Paso 0.

Para cada pregunta y cada CVE, la respuesta tiene **tres estados posibles**, y los tres son respuestas válidas si son ciertos:

- **Sí, llega:** el grafo da elementos para este salto. Di cuántos y cuáles.
- **No, no llega:** el grafo no da nada para este salto. Di hasta dónde llega la cadena (el último salto con elementos) y **por qué crees que se detiene** (¿falta una arista? ¿la fuente no lo enlaza?).
- **Llega por otro camino:** la cadena que se esperaba no está, pero el grafo conecta igualmente el CVE con la respuesta por otra vía. **Mídelo:** la distancia mínima (`igraph::distances()`), por dónde pasa el camino (`igraph::shortest_paths()`) y si ese camino es *evidencia sobre este CVE* o *herencia* de una categoría más general. Una distancia corta y una larga no son la misma respuesta.

Dos pistas sobre la dirección de las aristas: las preguntas 1–4 se responden siguiendo las aristas en sentido de salida (`mode = "out"`), pero algunas defensas (pregunta 5) cuelgan de las técnicas en sentido **entrante** (`mode = "in"`). Una respuesta «ninguna defensa» puede venir de haber mirado solo una dirección.

No vale responder «no» porque el código no ha dado nada sin mirar por qué.

## Qué lleva el entregable

| Apartado | Contenido |
|---|---|
| Objetivo y datos | Una frase de pregunta; paquete, versión y tablas; fecha de los datos |
| Paso 0 | La lista `standards` idéntica a la del enunciado, con la comprobación 4.145 / 30.230 y el coste (tiempo, memoria) en vuestro equipo |
| (a), (b) | El subgrafo y las listas, con el código visible (`echo = TRUE`) |
| (c) | Las cinco preguntas × dos CVE, cada una con su estado (sí / no / otro camino) |
| Tabla base | `taula_pont`, una fila por CVE y pregunta, y el fichero `taula_pont.csv` en el repo |
| Lectura y limitaciones | Qué no se puede concluir; cifras con código en línea |
| Procedencia | `sessionInfo()` con la versión de `mitre` y de `igraph` |

## Cómo se valida

1. Cierra RStudio, ábrelo de nuevo, **Knit**. Si falla o cambia el resultado, no es reproducible.
2. Otra persona del equipo tiene que poder hacer lo mismo con el repo y obtener el mismo HTML salvo la fecha.
3. El Paso 0 se compara con la lista del enunciado: tiene que ser la misma.

## Criterios

| Criterio | Peso |
|---|---|
| Se teje sin errores desde una sesión nueva | 15 % |
| Paso 0: lista idéntica a la del enunciado, comprobación 4.145 / 30.230 y coste anotado | 15 % |
| (a) y (b): subgrafo y listas de CWE, CAPEC y técnicas | 15 % |
| (c): las cinco preguntas × dos CVE, solo con el grafo, con la cifra correcta | 25 % |
| (c): para cada una, el estado honesto (sí / no / otro camino), y el caso del control tratado con criterio | 15 % |
| Tabla base: forma pedida y reutilizable | 5 % |
| Lectura y limitaciones: qué no se puede concluir; cifras con código en línea | 5 % |
| Reproducibilidad y versionado: sin rutas absolutas ni cifras escritas a mano, con `commit` | 5 % |

## Entrega y evaluación

- **Fecha límite:** miércoles 09/12/2026, 23:59.
- **Cómo:** sigue «Com es lliura cada exercici» del README del repositorio de alumnos (el README está en catalán; en resumen: repo privado, el docente como colaborador y el enlace al *commit* por mensaje del campus (My_Tech_Space > Missatges) con el asunto `[DDS] S4-PONT Nombre del equipo`).
- **Evaluación:** este ejercicio es el 30 % de la **Práctica 1**, que vale el 20 % de la asignatura. La Práctica 1 la forman el ejercicio 1 (S2, 20 %), el ejercicio 2 (S3, 30 %), el ejercicio 3 (S4, 20 %) y el ejercicio-puente (30 %).

El ejercicio 3 (S4) lo prepara; el ejercicio 1 de la S5 lo retoma.
