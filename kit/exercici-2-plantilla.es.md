# Ejercicio 2 (S6): Ingeniería inversa de un sistema real

**Por equipo (3–4 personas) · S6, lunes 14/12 · 45 min en clase (20:25–21:10): diseño a ciegas 25 min, contraste 20 min**
**Entregable:** este fichero rellenado, más el diagrama (Excalidraw exportado, Mermaid o foto del papel), en el repo del equipo, con un `commit`, **al final de la S6 (21:25)**. La S7 es al día siguiente y lo reutiliza en el aula, no en casa.

## Qué tienes que hacer

**Fase 1: Diseño a ciegas (25 min).** Sin mirar nada más. Enunciado: *dado el título en bruto de un programa de tu inventario (el que construiste antes en el curso), devuelve el CPE correcto; si no existe, propón uno.* Dibuja la arquitectura del sistema que lo resolvería (en la fase 2 la compararemos con un sistema real de código abierto): componentes, flujos, **dónde interviene el modelo y dónde no**, y los puntos de control. Herramienta libre: Excalidraw, Mermaid o papel fotografiado; los componentes los tienes que nombrar tú.

**Fase 2: Contraste (20 min).** En clase se destapa la arquitectura de un sistema real de código abierto que resuelve este problema; el nombre y los enlaces te los damos entonces. Compárala con tu diagrama y rellena la tabla de diferencias y, después, la de componente / riesgo / control **sobre el sistema real**.

Límite: en el aula solo la capa de código abierto del sistema real. Nada de negocio, clientes ni inventarios reales.

## Qué entrega el informe

1. El **diagrama propio** (fase 1), sin retocar después del contraste.
2. La **tabla de diferencias** (fase 2).
3. La tabla **componente / riesgo / control** sobre el sistema real, con **seis filas como mínimo**.

## Criterios

| Criterio | Peso |
|---|---|
| Diagrama propio: componentes nombrados, dónde interviene el modelo y dónde no, puntos de control; hecho antes del contraste y sin retocar | 25 % |
| Tabla de diferencias: cada diferencia clasificada y con el porqué del sistema real | 25 % |
| Tabla componente / riesgo / control: ≥ 6 filas sobre el sistema real, cada riesgo concreto y cada control verificable | 30 % |
| Honestidad: diferencias en las que tu diseño era mejor o igual de bueno, y lo que no has entendido | 10 % |
| Reutilizable en la S7: legible sin el equipo delante | 10 % |

Forma parte de la **Práctica 2** (25 % de la asignatura), junto con los ejercicios de la S5 y la S7.

---

## Equipo

**Equipo:** … · **Miembros:** … · **Fecha:** …

## 1. Diagrama propio (fase 1)

*Enlace o nombre del fichero del diagrama (`diagrama-equip.png`, `.svg`, `.excalidraw`, o el bloque Mermaid de abajo). Escribe en una línea qué hace cada flujo.*

```mermaid
flowchart LR
  E[Título en bruto] --> X[…]
  X --> S[CPE o propuesta]
```

## 2. Tabla de diferencias (fase 2)

*Una fila por diferencia entre tu diagrama y el sistema real. Rellena solo las columnas que correspondan a cada fila: **He puesto** (lo tenías y el sistema real también), **No hace falta** (lo tenías y el sistema real no lo tiene), **Me falta** (el sistema real lo tiene y tú no). La última columna es la que importa: por qué el sistema real lo hace así.*

| # | He puesto | No hace falta | Me falta | Por qué el sistema real lo hace así |
|---|---|---|---|---|
| 1 | *…* | | | *…* |
| 2 | | *…* | | *…* |
| 3 | | | *…* | *…* |

*(Añade filas. Borra las marcas de ejemplo de cada fila: solo sirven para mostrar qué columna se rellena.)*

## 3. Componente / riesgo / control (sobre el sistema real)

*Un componente del sistema real por fila (≥ 6), no de tu diagrama. **De dónde viene** dice la fuente del componente (código propio, fuente pública, modelo, persona…): esta columna es el inventario de piezas del sistema. El **riesgo** es concreto (qué puede salir mal en este componente), y el **control** es una medida que se puede comprobar (no «revisarlo»).*

| # | Componente | De dónde viene | Riesgo | Control |
|---|---|---|---|---|
| 1 | *…* | *…* | *…* | *…* |
| 2 | *…* | *…* | *…* | *…* |
| 3 | *…* | *…* | *…* | *…* |
| 4 | *…* | *…* | *…* | *…* |
| 5 | *…* | *…* | *…* | *…* |
| 6 | *…* | *…* | *…* | *…* |

*Formato de ejemplo, de un componente que no es del sistema real (borra esta fila): Registro de consultas (log) · código propio · el log guarda datos personales del usuario · retención limitada y seudonimización de los identificadores.*

## 4. Qué te llevas a la S7

*Dos o tres líneas: el riesgo que has encontrado más grave y el control que te gustaría ver en el grafo (S7). La S7 contrasta la tabla con los controles reales de `kgcs-server`.*

- *…*
