# Ficha de compliance: una página

**Equipo:** … · **Sistema / reto:** … · **Nivel:** Construir / Dissenyar (diseñar) · **Fecha:** …

La ficha responde a una pregunta: *¿quién responde de este sistema, con qué datos y con qué evidencia?* Una frase por campo; si un campo es «no lo sé», escríbelo y di qué haría falta saber. Cierra el hilo de las cuatro sesiones: responsabilidad (S5), inventario (S6), procedencia (S7), gobernanza aplicada (S8).

| Campo | Qué va | Tu ficha |
|---|---|---|
| **Finalidad** | Para qué sirve el sistema y para quién; qué *no* debe hacer | *…* |
| **Datos** | Qué datos usa o genera, de dónde salen (fuente y versión) y si hay alguno personal | *…* |
| **Decisiones afectadas** | Qué decisión humana influye la salida del sistema y qué pasa si es errónea | *…* |
| **Supervisión humana** | Dónde revisa una persona, quién es y qué puede detener o corregir | *…* |
| **Evidencias que se conservan** | Qué queda registrado para poder reconstruir una respuesta: identificador, fuente, versión del grafo, consulta, log | *…* |
| **Responsable** | Una persona o rol concreto, no «el equipo» ni «el sistema» | *…* |

## Ejemplo sobre el caso (una línea por campo)

Sistema de ejemplo: *asistente que responde las cinco preguntas de un CVE con el grafo KGCS publicado (`dataset-v1.2.1`) y cita la procedencia*; CVE: `CVE-2021-44228` (Log4Shell), con `CVE-2017-5645` de control.

| Campo | Ejemplo |
|---|---|
| Finalidad | Ayudar a un analista de vulnerabilidades a ver la cadena CVE → CWE → CAPEC → ATT&CK de un CVE; **no** decide prioridades ni dice si la organización está afectada. |
| Datos | Solo estándares públicos (NVD, MITRE CWE/CAPEC/ATT&CK) del grafo KGCS publicado, versión de `BuildMetadata`; ningún dato personal ni inventario. |
| Decisiones afectadas | Qué CVE se investiga primero; una cadena incompleta (p. ej. CWE-917 sin CAPEC) puede hacer creer que no hay técnicas asociadas. |
| Supervisión humana | El analista revisa cada respuesta antes de usarla en un informe; el sistema marca «el grafo no llega» en lugar de rellenar el hueco. |
| Evidencias que se conservan | Por afirmación: identificador, fuente, versión del grafo, consulta ejecutada y hora; log de las llamadas a herramientas. |
| Responsable | Responsable de vulnerabilidades del equipo (rol), que firma el informe. |

*(Los datos del ejemplo son ilustrativos: no son tu sistema. Bórralos y escribe los tuyos.)*
