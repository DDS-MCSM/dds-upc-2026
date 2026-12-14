# Ejercicio 2: cpe-ops sobre tu inventario

**Sesión 6 · Individual · 30 min en clase (20:35–21:05) y el resto en casa**
**Entregable:** `exercici-2.md` en tu repo, con un `commit`. **Límite: domingo 20/12, 23:59.** El aviso va por el mensajero del campus, con el asunto `[DDS] S6-E2 Nombre Apellido` y el enlace al commit.

## El problema

> Dado el título en bruto de un programa de tu inventario, devuelve el CPE correcto.

Ya lo conoces: al casar el inventario con el diccionario de CPE, casi ningún par de vendor y producto casaba. Después viste cómo se equivoca un modelo solo. Ahora usas un sistema que combina el diccionario, un modelo local y un validador: **el modelo propone, el código valida**.

## Antes de empezar

Debes tener hechos los pasos 1 a 4 del README de [`cpe-ops-lab`](https://github.com/DDS-MCSM/cpe-ops-lab): la herramienta instalada (`cpeops --version` responde `cpeops 0.3.0`), el diccionario descargado y LM Studio con el servidor local en marcha.

**Regla: el inventario no sale del portátil.** Es un perfil de tu máquina y de ti. Todo lo que genera la herramienta va a la carpeta `out\`, que no se versiona. En el entregable van recuentos y tres casos elegidos, nunca la lista de títulos ni ningún fichero de `out\`.

## Pasos

1. **Carpeta de datos e inventario.** Desde la carpeta de `cpe-ops-lab`:

   ```powershell
   New-Item -ItemType Directory -Force out\meu\data
   Copy-Item -Recurse out\prova\data\cache out\meu\data\cache
   cpeops inventory --output out\meu\inventari.csv
   ```

   Apunta cuántos títulos ha encontrado.

2. **L0 sobre todo el inventario** (solo el diccionario, ninguna llamada al modelo):

   ```powershell
   cpeops --data out\meu batch --input out\meu\inventari.csv --origin meu --stage l0 --identity <tu-nombre>
   ```

   Apunta cuántos títulos quedan en cada estado (lo dice la última línea de la salida).

3. **L2 sobre 20 títulos** (con el modelo):

   ```powershell
   cpeops --data out\meu batch --input out\meu\inventari.csv --origin meu --stage l2 --identity <tu-nombre> --limit 20
   ```

   Apunta los estados (`RESOLVED`, `UNVERIFIED`, `UNRESOLVED`), el modelo que has usado y cuánto ha tardado. En un portátil sin GPU puede tardar bastante; si se interrumpe, vuelve a ejecutar la misma orden y continúa donde estaba.

4. **Mira el resultado** en el portal web (`cpeops --data out\meu web --identity <tu-nombre>`, en `http://127.0.0.1:8766/today`; en el selector de etapa deja `l2`) o expórtalo y ábrelo con R o con una hoja de cálculo:

   ```powershell
   cpeops --data out\meu export --results out\meu\results.csv
   ```

   Es normal que pocos títulos queden `RESOLVED`: en esta edición la búsqueda está desactivada y el sistema solo da por bueno lo que el diccionario confirma. Un `UNVERIFIED` no es un error de la herramienta; es una propuesta que debes juzgar tú.

5. **Veredicto a mano de 10 de esos 20 títulos.** Para cada uno decide: **correcto**, **incorrecto** o **no es software** (un controlador, una actualización, un paquete de idioma). Compruébalo en el diccionario oficial de NVD (<https://nvd.nist.gov/products/cpe/search>) y apunta solo el recuento.

6. **Tres casos comentados**, con el título y lo que ha devuelto la herramienta: uno que acierta, uno que propone mal y uno que no es software. Elige programas corrientes (un navegador, un editor) que no identifiquen tu máquina.

7. **Una frase:** ¿qué ha evitado el validador o el diccionario que el modelo solo habría dejado pasar?

## Qué tienes que entregar

Un fichero `exercici-2.md` con:

| Apartado | Contenido |
|---|---|
| Entorno | Modelo y si el portátil tiene GPU |
| Recuentos | Títulos del inventario · estados después de L0 · estados de los 20 títulos después de L2 · tiempo de L2 |
| Veredicto | De 10 títulos: cuántos correctos, incorrectos y «no es software» |
| Tres casos | Título, resultado de la herramienta, tu veredicto y por qué |
| Una frase | Qué ha evitado el sistema |
| Cómo lo he hecho | Qué has usado (IA incluida) y una cosa que funciona y todavía no entiendes |

## Si algo falla

| Síntoma | Qué hacer |
|---|---|
| `cpeops inventory` falla o devuelve cero títulos | Plan B: exporta desde R el data frame limpio del ejercicio del inventario con una sola columna `title` (por ejemplo `paste(vendor, product, version)`), con `write.csv(..., row.names = FALSE, fileEncoding = "UTF-8")`, dentro de `out\meu\`, y pasa ese fichero a `--input` |
| `batch: zero records processed` | Falta el diccionario en `out\meu\data\cache`. Lo confirma `cpeops --data out\meu jobs` |
| L2 falla o es muy lento | LM Studio no tiene el servidor en marcha, o el `model:` de `config\providers.yml` no es el que tienes cargado |
| No consigues que funcione | Entrega igualmente: di hasta dónde has llegado, qué error sale y qué has probado. También cuenta |

## Cómo se valora

| Criterio | Peso |
|---|---|
| La herramienta ha funcionado sobre el inventario propio y los recuentos están | 30 % |
| Veredicto a mano de 10 títulos, comprobado contra el diccionario | 30 % |
| Tres casos comentados con criterio | 25 % |
| Privacidad (ningún fichero de `out\`, ninguna lista de títulos) y «Cómo lo he hecho» | 15 % |

Se puede usar IA. Lo que cuenta es que entiendas lo que entregas y que hayas comprobado lo que afirmas.
