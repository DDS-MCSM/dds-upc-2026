# Ejercicio 3 — Con y sin grounding

**Sesión 7 · Por equipo · 15 min en clase (21:00–21:15) y el resto en casa**
**Entregable:** la plantilla `.Rmd` rellenada y su `.html` en el repo del equipo, con un `commit` que los contenga, **antes del jueves 17/12 a las 18:30**. Las tres columnas de este ejercicio son el punto de partida de la última sesión.

## Qué tienes que hacer

En el puente respondisteis cinco preguntas sobre el caso **solo con el grafo de `mitre`**; en el ejercicio 1 se las hicisteis a **un modelo de lenguaje solo**. Ahora se las hacéis a un **grafo de conocimiento**: el subgrafo del caso extraído del grafo KGCS publicado (`dataset-v1.2.1`). Podéis consultarlo con el explorer, sin instalar nada, o cargado en el Neo4j de vuestro portátil (guía en `07-S7/acces/guia-acces-kgcs.md`). Los mismos dos CVE: `CVE-2021-44228` (Log4Shell) y `CVE-2017-5645` (el control).

Para cada pregunta y cada CVE tenéis que dar **tres cosas**: la respuesta del grafo, la **consulta exacta** que la ha producido y los **identificadores** que ha devuelto. Después ponéis la respuesta al lado de las otras dos columnas (puente y modelo solo) y buscáis dónde el grafo **no** responde.

## Punto de partida

- **El grafo.** El subgrafo del caso. Sin instalar nada: el explorer (`07-S7/acces/explorer-kgcs-cas.html`), que se abre en el navegador. Con Neo4j: `kgcs-cas.dump` (release `kgcs-cas-1.0.0`) cargado siguiendo la guía; en ese caso, comprobad antes de empezar que la consulta de prueba da `cve = 2 · cwe = 4 · capec = 55 · tecniques = 7 · d3fend = 29 · plataformes = 1836`. Si no, no es el grafo del caso.
- **La versión del grafo.** En el explorer está en la cabecera; con Neo4j, la consulta 6 de las consultas de referencia (`MATCH (b:BuildMetadata) …`). Tiene que decir `specVersion` 1.2.1 y `buildTimestamp` 2026-11-27. Apuntadla en `params$versio_graf` de la plantilla: **sin versión, ninguna respuesta del grafo es citable**.
- **La plantilla.** `kit/exercici-3-plantilla.es.Rmd` ([enlace](../../kit/exercici-3-plantilla.es.Rmd)). Copiadla a la carpeta del equipo; trae el enunciado desplegable, la tabla de KGCS con las columnas fijadas, la comprobación de las 10 filas y la tabla de tres columnas. Dos notas sobre la plantilla: donde dice «el grafo KGCS», es vuestro subgrafo del caso (misma versión de `BuildMetadata`); y la clave del nodo CVE es **`cveId`** (`MATCH (v:Vulnerability {cveId: 'CVE-2021-44228'})`), no `id` como en la fila de ejemplo.
- **Las otras dos columnas.** `taula_pont.csv` de vuestro puente (`04-S4/pont/`) y `taula-errors.csv` de vuestro ejercicio 1, al lado del `.Rmd`. Si no tenéis alguna, la plantilla lo dice y la columna queda vacía: entregad igualmente.
- **Las consultas de referencia.** `07-S7/exercici-3/consultes-referencia.cypher`: una por pregunta (la 4 tiene dos versiones). Son la red de seguridad, no el punto de partida: ved «Cómo se hace».

## Las cinco preguntas

Son las del puente y las del ejercicio 1, con la misma redacción.

| # | Pregunta | En el grafo, la cadena que se espera |
|---|---|---|
| 1 | ¿Qué CWE tiene el CVE? | `Vulnerability` –`CAUSED_BY`→ `Weakness` |
| 2 | ¿Qué patrones de ataque (CAPEC) demuestran estos CWE? | `Weakness` –`DEMONSTRATED_BY`→ `AttackPattern` |
| 3 | ¿Qué técnicas ATT&CK implementan estos patrones? | `AttackPattern` –`IMPLEMENTS`→ `Technique` |
| 4 | ¿Qué productos/plataformas (CPE) están afectados? | `Vulnerability` –`HAS_CONFIGURATION`→ … –`MATCHES_PLATFORM`→ `Platform` (cuatro saltos), o `AFFECTS` (dos saltos) |
| 5 | ¿Qué mitigaciones o defensas hay enlazadas? | `Technique` –`MITIGATED_BY`→ `DefensiveTechnique` |

Claves de los nodos: `cveId`, `cweId`, `capecId`, `attackId`, `d3fendId`. El esquema completo (etiquetas y relaciones del subgrafo) está en la guía de acceso, paso 2.

## Cómo se hace

Hay tres vías. Decid cuál habéis usado en `params$acces`.

1. **Explorer (`07-S7/acces/explorer-kgcs-cas.html`).** No hay que instalar nada: se abre en el navegador y funciona sin red. Responde las cinco preguntas y muestra la versión del grafo, pero no ejecuta Cypher: en la columna `consulta` poned la consulta de referencia correspondiente y en `acces` «explorer».
2. **Neo4j Browser (`http://localhost:7474`).** Si tenéis el subgrafo cargado. Escribís el Cypher vosotros. Las consultas de referencia son el punto de partida; modificadlas si hace falta y apuntad la versión que habéis ejecutado.
3. **MCP (`mcp-neo4j-cypher`) con un asistente.** Si tenéis el subgrafo cargado y un asistente con MCP. Le hacéis la pregunta en lenguaje natural y **él genera el Cypher** y lo ejecuta contra vuestro grafo. Copiad en el entregable la consulta tal como la ha ejecutado (se ve en la llamada de la herramienta), no vuestra pregunta. Si el asistente responde sin ejecutar ninguna consulta, la respuesta **no vale**: pedidle que la ejecute. **`get_neo4j_schema` falla** con esta combinación de versiones (la guía lo dice): si el asistente necesita el esquema, pasadle las etiquetas y las claves de la tabla de arriba.

Reglas que valen para las tres vías:

- **Cada respuesta lleva la cadena.** Si una respuesta no dice por qué relaciones ha pasado, no es una respuesta fundamentada. En el grafo no hay ninguna arista `Vulnerability → Technique`: una respuesta que se salte CWE y CAPEC es inventada.
- **Vacío no quiere decir seguro.** Una consulta que devuelve cero filas quiere decir que el grafo **no tiene ese enlace**, no que no exista. Lo anotáis como respuesta, con la consulta.
- **Repartíos los CVE** o las preguntas. Una persona ejecuta, otra comprueba los identificadores contra la columna del puente.
- **Vigilad al asistente.** Si escribe una etiqueta o una relación que no existe en el esquema (`CWE`, `HAS_CWE`, `Mitigation`, `cve_id`…), pueden pasar dos cosas: error de sintaxis o resultado vacío que parece «no hay nada». Las dos van a la sección «consulta inventada». Para comprobar el esquema sin la herramienta que falla: `CALL db.labels()` y `CALL db.relationshipTypes()` en el Browser.

## Qué es igual y qué es diferente respecto al grafo completo

En clase la travesía en vivo se hace sobre el grafo KGCS completo publicado (7,2 millones de nodos); vosotros trabajáis sobre el subgrafo (2.993 nodos). Para las cinco preguntas sobre los dos CVE **las respuestas son idénticas** (mismos identificadores, mismos recuentos: 51/3/1/0 CAPEC por CWE, 7 técnicas, 29 defensas, 1.836 y 1.813 plataformas, 332 para el control). El subgrafo es deliberadamente más pequeño en todo lo que no es el caso: no hay ningún otro CVE (no se puede preguntar «cuántos CVE comparten CWE-502»; en el grafo completo son 3.753), ni CAR, SHIELD, Engage, tácticas, subtécnicas, consecuencias de CAPEC ni el módulo ATLAS. Si una pregunta vuestra necesita eso, el grafo responderá vacío: es un límite del subgrafo, no del caso, y hay que decirlo así. Una diferencia que **no** es del subgrafo sino del modelo: el grafo KGCS no tiene la jerarquía CWE → CWE que `mitre` sí tenía, así que el «camino alternativo a 5 pasos» del control que encontrasteis en el puente aquí no existe en ningún sitio.

## El caso en el que el grafo no responde

Tenéis que documentar **al menos uno**. El candidato natural: las mitigaciones (o los patrones CAPEC) de `CWE-917`, que en el grafo tiene cero `DEMONSTRATED_BY`. Pero el control también da alguno: `CAPEC-586` no implementa ninguna técnica, y el `CVE-2017-5645` no tiene ninguna defensa por la cadena. Para cada caso: la pregunta, qué devuelve el grafo (¿nada?, ¿una parte?), la consulta, y **por qué** (falta cobertura de la fuente, el enlace no existe, el dato no es actual, el esquema no modela lo que pedís, el subgrafo no lo incluye).

## Qué lleva el entregable

| Apartado | Contenido |
|---|---|
| Versión del grafo y acceso | `BuildMetadata` (`specVersion`, `buildTimestamp`) y la vía (`MCP`, `Browser`, `explorer`) |
| Columnas 1 y 2 | La tabla del puente y el resumen de la tabla de errores, tal como la plantilla las lee |
| Columna 3 (KGCS) | Diez filas: CVE, pregunta, respuesta, `n`, identificadores, consulta exacta, `cap_resposta` |
| Tabla de tres columnas | Travesía manual / LLM solo / KGCS, por pregunta y por CVE, con una frase de lectura por pregunta |
| Caso en el que el grafo no responde | Al menos uno, con la consulta y el porqué |
| Consulta inventada | Si habéis usado un asistente: su consulta, qué no existía, qué pasó y cómo lo corregisteis; o «ninguna» y qué habéis mirado para saberlo. Con el explorer o el Browser, «no aplica» |
| Lectura y limitaciones | Qué gana el grafo (identificadores, relaciones, procedencia) y qué no resuelve (cobertura, actualidad, latencia, coste); cifras con código en línea |
| Procedencia | `sessionInfo()` y la versión del grafo, tal como sale del *chunk* final |

## Cómo se valida

1. Cierra RStudio, ábrelo de nuevo, **Knit**. Tiene que tejer sin errores y sin avisos de la plantilla (filas `EXEMPLE`, filas que faltan, versión del grafo vacía).
2. Cada fila de la columna KGCS se puede repetir: otra persona del equipo ejecuta la consulta tal como está en el entregable y obtiene los mismos identificadores.
3. **Ninguna contraseña** del Neo4j ni ninguna ruta absoluta en el fichero ni en el repo.

## Criterios

| Criterio | Peso |
|---|---|
| Teje sin errores desde una sesión nueva | 10 % |
| Versión del grafo (`BuildMetadata`) y procedencia: cada respuesta de KGCS con identificadores y consulta | 20 % |
| Tabla de tres columnas completa: cinco preguntas × dos CVE | 25 % |
| Caso en el que el grafo no responde: la pregunta, qué devuelve y por qué (cobertura, enlace ausente, actualidad…) | 20 % |
| Consulta inventada (o por qué no ha habido ninguna) | 10 % |
| Lectura: qué gana el grafo, qué no resuelve; cifras con código en línea | 10 % |
| Reproducibilidad: sin credenciales ni rutas absolutas, con `commit` | 5 % |

**Evaluación:** este ejercicio forma parte de la **Práctica 2** (25 % de la asignatura), con los ejercicios de las otras dos sesiones de S5–S7.

**Aviso de la entrega:** envía el enlace al *commit* al docente con un mensaje del campus (My_Tech_Space > Missatges), con el asunto `[DDS] S7-E3 Nombre del equipo`.
