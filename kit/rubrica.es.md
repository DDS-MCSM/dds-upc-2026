# Rúbrica: seis criterios, 0–3

Una sola rúbrica para la Parte 2 (S5–S8). Se usa en el entregable del hackathon (S8) y, con los criterios que correspondan, en los ejercicios 1–3. Fuente: «Dos niveles, una rúbrica» de la ficha de la S8.

**Escala por criterio:** 0 · 1 · 2 · 3. Los descriptores del 0 y del 3 son los de la ficha. El 1 y el 2 son puntos intermedios: **1** = la intención es visible pero incompleta o genérica; **2** = completo pero con una carencia concreta (la devolución tiene que decir cuál). Puntuación máxima: 18 (6 × 3).

**Dos niveles.** *Construir*: prototipo funcional (R o Python a elección). *Dissenyar* (diseñar): arquitectura completa + plan de validación con cuatro casos + ficha de riesgos y controles, sin código y con la misma exigencia de razonamiento. La rúbrica es la misma; lo que cambia es la evidencia.

| # | Criterio | 0 | 3 | Evidencia que lo demuestra (sección de `plantilla-lliurable.es.Rmd`) |
|---|---|---|---|---|
| 1 | **Problema delimitado** | «un asistente de seguridad» | usuario, tarea, entrada, salida, límites | §1: los cinco campos rellenados con un caso de uso concreto (quién pregunta, qué, con qué entrada, qué recibe, qué queda fuera). *Construir y Dissenyar: igual.* |
| 2 | **Arquitectura justificada** | catálogo de piezas | cada pieza responde a una limitación concreta | §2: diagrama Mermaid + tabla «pieza → limitación que resuelve» (las limitaciones son las de la tabla de errores del ejercicio 1 y las de la comparación del ejercicio 2). Ninguna pieza sin limitación. |
| 3 | **Grounding y procedencia** | el modelo responde solo | cada afirmación lleva identificador, fuente, versión del grafo | §3 y §4: *Construir*: el ejemplo de ejecución muestra, por afirmación, identificador + fuente + versión del grafo (`BuildMetadata`). *Dissenyar*: el formato de respuesta diseñado lleva estos campos y dice de dónde sale cada uno. |
| 4 | **Validación con casos negativos** | solo el caso de éxito | los 4 casos, con resultado esperado y obtenido | §5: tabla con los cuatro casos (éxito, datos incompletos, caso ambiguo, respuesta incorrecta). *Construir*: esperado y **obtenido** (ejecutado). *Dissenyar*: esperado y **cómo se mediría**; el obtenido es una predicción marcada como tal. |
| 5 | **Riesgos y controles** | genéricos | ≥ 3 riesgos del propio sistema con control y responsable | §6 (y la ficha de compliance de §7): tres o más riesgos del sistema del equipo, no de «la IA» en general, cada uno con un control concreto y una persona o rol responsable. |
| 6 | **Limitaciones honestas** | ninguna | qué no hace, dónde falla, qué haría falta | §8: qué no hace el sistema, dónde falla (con un caso de §5 o del ejercicio 1 que lo muestre) y qué haría falta para arreglarlo. |

## Dónde se trabaja cada criterio en S5–S8

Orientativo; los ejercicios no se evalúan con los seis criterios, solo con los que corresponden.

| Sesión | Ejercicio | Criterios que toca |
|---|---|---|
| S5 | 1: Interroga al modelo | 4 (casos negativos: se buscan los errores), 6 (limitaciones del modelo) |
| S6 | 2: Ingeniería inversa de un sistema real | 2 (arquitectura justificada), 5 (riesgos y controles) |
| S7 | 3: Con y sin grounding | 3 (grounding y procedencia), 6 (dónde el grafo no responde) |
| S8 | Hackathon | los seis |

## Cómo se usa

- **Devolución por equipo:** una copia de esta tabla con la puntuación de 0 a 3 por criterio y una frase de evidencia (la sección del entregable donde se ve). La hoja de devolución parte de ella.
- **Un criterio sin evidencia en la sección que corresponde es un 0**, aunque el razonamiento esté en otra sección o se haya dicho en el aula.
- Puede formar parte de una práctica si la evaluación lo prevé: el peso dentro de la evaluación se anunciará en clase. Aquí no se fija ningún peso entre criterios.
