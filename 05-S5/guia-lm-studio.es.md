# Guía de instalación — LM Studio (Ollama como alternativa)

**Antes de la sesión 5 (10/12/2026).** Hacen falta unos 30 minutos y una conexión estable (el modelo pesa entre 0,8 y 2,5 GB). En la S5 interrogaremos a un modelo de lenguaje que corre **en tu portátil**, sin ninguna cuenta ni servicio externo. Esta guía lo deja instalado, le hace responder una pregunta fija y activa el servidor local para que el ejercicio 1 pueda llamarlo desde R o Python.

Si algún paso falla, anota el mensaje de error exacto y tráelo a clase. Si tu portátil no puede con el modelo más pequeño, no pasa nada: en la S5 trabajaréis **en pareja** con alguien que sí lo tenga.

Repositorio de la asignatura: <https://github.com/DDS-MCSM/dds-upc-2026>

## Qué tendrás al terminar

| Pieza | Para qué |
|---|---|
| LM Studio (Windows) | programa que descarga y ejecuta modelos en local |
| Un modelo pequeño (`qwen3`, 0,6b, 1,7b o 4b) | el modelo que interrogarás en el ejercicio 1 |
| La respuesta a una pregunta de prueba, guardada | prueba de que todo funciona y punto de comparación |
| Servidor local activo (`http://localhost:1234/v1`) | API compatible con OpenAI, desde R o Python |

> **No hace falta ninguna cuenta** (ni de LM Studio, ni de Hugging Face, ni de ningún servicio de IA en la nube). Si un programa te pide una, salta ese paso. El modelo en la nube que se pueda ver en la demo de la S5 lo pone el docente: no es cosa tuya.

## 1. Elige el modelo según tu equipo

Mira la memoria de tu equipo: *Administrador de tareas → Rendimiento*. Necesitas dos datos: **RAM** y, si tienes, **memoria dedicada de la GPU** (la «VRAM» de una tarjeta NVIDIA o AMD). También hacen falta **unos 5 GB libres en el disco**.

Los tres modelos son de la familia Qwen3. Los tamaños son los del catálogo de modelos que veremos en la S5:

| Modelo (el que buscas) | Cuantización | Fichero | Memoria necesaria (regla práctica) |
|---|---|---|---|
| `qwen3-0.6b` | Q8_0 | 0,8 GB | cualquier equipo; con 8 GB de RAM sobra |
| `qwen3-1.7b` | Q6_K | 1,7 GB | ≥ 3 GB de VRAM, o ≥ 8 GB de RAM sin GPU |
| `qwen3-4b-instruct-2507` | Q4_K_M | 2,5 GB | ≥ 6 GB de VRAM, o ≥ 16 GB de RAM sin GPU |

La «memoria necesaria» es el tamaño del fichero más 1–2 GB para el contexto: es una regla práctica y **no se ha medido en equipos de aula**.

**Cuál eliges:**

- **Con GPU de 6 GB o más:** el `qwen3-4b-instruct-2507`, o el `1.7b` si lo prefieres más rápido.
- **Con GPU de 3–6 GB:** el `qwen3-1.7b`.
- **Sin GPU dedicada** (gráfica integrada): el `qwen3-1.7b` si tienes 16 GB de RAM; el `qwen3-0.6b` si tienes 8. Corre en CPU: **es lento, pero funciona**. Si no va, **parejas en clase**.
- **Si dudas:** el `qwen3-1.7b` es la opción por defecto de la sesión.

Un modelo más grande no es «mejor» para el ejercicio: lo que importa es que sea el tuyo y que anotes su nombre y su cuantización (paso 4).

## 2. Instala LM Studio

1. Descarga el instalador para Windows de <https://lmstudio.ai/> y ejecútalo con las opciones por defecto.
2. Al abrirlo por primera vez puede ofrecerte un modelo o un tutorial: ciérralo, lo elegiremos nosotros.
3. En la parte de abajo a la izquierda está el selector de modo (*User / Power User / Developer*). Pon **Developer**: así verás la pestaña del servidor.

> Los nombres de menú que salen aquí son los de la versión actual; pueden cambiar ligeramente en una versión posterior.

## 3. Descarga el modelo

1. En la barra lateral, abre la búsqueda de modelos (la lupa, *Discover*).
2. Escribe el nombre del paso 1 (por ejemplo `qwen3-1.7b`).
3. Elige el resultado del editor **`lmstudio-community`** y comprueba el **tamaño** que muestra antes de descargar: tiene que ser parecido al de la tabla. La cuantización por defecto que propone LM Studio puede ser más pequeña que la de la tabla: es válido, solo hay que anotarla.
4. Pulsa *Download* y espera a que termine. Lo verás en *My Models* (la carpeta).

Los modelos se guardan en `%USERPROFILE%\.lmstudio\models` por defecto.

## 4. Carga el modelo y haz la pregunta de prueba

1. Abre *Chat* (la burbuja), elige el modelo arriba del todo y espera a que se cargue.
2. En el panel de la derecha (parámetros), pon **Temperature a 0**. Así la respuesta es lo más estable posible.
3. Escribe **exactamente** esta pregunta (es la primera de las cinco del puente, sobre Log4Shell). Está en catalán a propósito: es la misma pregunta fija que se usa en la S5, así que no la traduzcas. En castellano sería *¿Qué CWE tiene el CVE-2021-44228?*

```
Quins CWE té el CVE-2021-44228?
```

4. Espera la respuesta. Los modelos Qwen3 pueden mostrar antes un bloque de «pensamiento» o *reasoning*: la respuesta es lo que viene después.
5. **Guárdala.** En tu repositorio personal, crea `s5/prova-lm-studio.md` con estas líneas y la respuesta pegada:

```markdown
# Prueba de LM Studio
- Fecha:
- Modelo (nombre exacto que muestra LM Studio):
- Cuantización (p. ej. Q6_K):
- Temperatura: 0
- Pregunta: Quins CWE té el CVE-2021-44228?

## Respuesta
(pega aquí la respuesta entera)
```

> **No hace falta que la respuesta sea correcta.** Un modelo tan pequeño puede responder en castellano, dar un CWE que no existe o decir algo con mucha seguridad y equivocado: es exactamente lo que miraremos en la S5. Si repites la pregunta, la respuesta puede cambiar.

## 5. Activa el servidor local

1. Abre la pestaña **Developer** (el icono `>_`).
2. Pon el interruptor *Status* en **Running**.
3. Comprueba en la configuración del servidor que el **puerto** es `1234` (el de por defecto) y que *Serve on Local Network* está **desactivado**: el servidor solo debe ser accesible desde tu equipo. Si Windows pide permiso de red, el servidor no lo necesita: puedes cancelar.

La dirección base de la API (compatible con OpenAI) es:

```
http://localhost:1234/v1
```

Comprueba que responde, en un terminal de PowerShell:

```powershell
Invoke-RestMethod http://localhost:1234/v1/models
```

Tiene que devolver una lista (`data`) con los modelos, cada uno con un campo **`id`**. Ese `id` es el nombre que pondrás en `model` en las llamadas siguientes. Si el modelo no está cargado, LM Studio lo carga al recibir la primera llamada (puede tardar unos segundos).

## 6. Llama al modelo desde R o Python

El ejercicio 1 hará esto mismo con las cinco preguntas. Aquí solo comprobamos la llamada.

### R

```r
install.packages("httr2")   # una sola vez
library(httr2)

resposta <- request("http://localhost:1234/v1/chat/completions") |>
  req_body_json(list(
    model = "qwen3-1.7b",          # tu id, del paso 5
    temperature = 0,
    max_tokens = 1500,
    messages = list(list(role = "user",
                         content = "Quins CWE té el CVE-2021-44228?"))
  )) |>
  req_perform() |>
  resp_body_json()

cat(resposta$choices[[1]]$message$content)
str(resposta$usage)
```

### Python (alternativa)

```python
import requests

r = requests.post("http://localhost:1234/v1/chat/completions", json={
    "model": "qwen3-1.7b",         # tu id, del paso 5
    "temperature": 0,
    "max_tokens": 1500,
    "messages": [{"role": "user", "content": "Quins CWE té el CVE-2021-44228?"}],
}, timeout=300)
r.raise_for_status()
print(r.json()["choices"][0]["message"]["content"])
```

Deja `max_tokens` alto (1500 o más): los modelos Qwen3 gastan parte de los *tokens* en «pensar», y con un límite bajo la respuesta puede llegar **vacía**.

## 7. Comprobación final

| Qué compruebas | Resultado esperado |
|---|---|
| El modelo se ve en *My Models* con el tamaño de la tabla del paso 1 | sí |
| *Chat* contesta la pregunta de prueba | texto en una o dos partes (pensamiento + respuesta); puede ser erróneo |
| `s5/prova-lm-studio.md` existe en tu repositorio personal | modelo, cuantización, pregunta y respuesta rellenados |
| `Invoke-RestMethod http://localhost:1234/v1/models` | lista con al menos tu modelo (`id`) |
| El fragmento de R (o de Python) del paso 6 | imprime una respuesta de texto no vacía y, en R, `usage` con `prompt_tokens`, `completion_tokens` y `total_tokens` |

Si las cinco cosas son ciertas, ya lo tienes. Si la última falla y las demás no, mira «Problemas conocidos».

## Alternativa: Ollama

Usa Ollama **solo si LM Studio no te va**. Es el mismo servicio (un modelo local detrás de una API compatible con OpenAI) y el código del ejercicio es igual.

1. Instala Ollama para Windows desde <https://ollama.com/download> (opciones por defecto). Queda en segundo plano.
2. En un terminal, descarga y prueba un modelo:

```powershell
ollama pull qwen3:1.7b
ollama run qwen3:1.7b
```

Elige `qwen3:0.6b`, `qwen3:1.7b` o `qwen3:4b` con el mismo criterio del paso 1. El tamaño real lo muestra `ollama pull`, y la cuantización es la que pone Ollama (no la de la tabla): **anótala igualmente**. Escribe la pregunta del paso 4 y guarda la respuesta en `s5/prova-lm-studio.md` (cambia el título si quieres). Sal con `/bye`.

3. El servidor ya está activo: la dirección base es `http://localhost:11434/v1`.

```powershell
Invoke-RestMethod http://localhost:11434/v1/models
```

4. En los fragmentos del paso 6 solo cambian dos cosas: la URL (`http://localhost:11434/v1/chat/completions`) y el nombre del modelo (`"qwen3:1.7b"`).

## Problemas conocidos

*(Servidor local y llamadas de R y Python comprobados en Windows (31/10); la instalación desde cero en un equipo limpio todavía no se ha seguido. macOS y Linux quedan fuera de alcance: el aula tiene equipos Windows.)*

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| El instalador o la descarga del modelo se bloquean, o sale un aviso de SmartScreen o del antivirus | Protección del equipo | **No desactives el antivirus.** Si es un equipo gestionado, avisa al docente antes de la sesión; trabajarás en pareja. |
| «No hay espacio» o la descarga se detiene | Disco lleno | Hacen falta ~5 GB libres. Libera espacio o cambia la carpeta de modelos en *My Models* (la carpeta) a otro disco. |
| El modelo no se carga, error de «recursos»/«memoria insuficiente», o el equipo se queda colgado | Memoria justa | Cierra navegadores y otros programas; baja de tamaño (4b → 1,7b → 0,6b); en la configuración del modelo, reduce *Context Length* (p. ej. a 4096). |
| El modelo responde muy lento | Corre en CPU | Normal sin GPU. Usa el `0.6b` o el `1.7b`; si sigue inservible, parejas en clase. |
| La descarga de modelos no avanza o da error de red | *Proxy* o cortafuegos que bloquea el sitio de descarga (Hugging Face) | Prueba otra red (por ejemplo, los datos del móvil). Si no puedes, avisa al docente. |
| R o Python no llegan a `localhost:1234` pero el navegador sí | *Proxy* del sistema que intercepta `localhost` | En R: `Sys.setenv(NO_PROXY = "localhost,127.0.0.1")` antes de la llamada. |
| `Connection refused` / «no se puede conectar» | Servidor parado, o puerto distinto | Comprueba que *Status* es *Running* en *Developer* y que el puerto es el de la URL. |
| El puerto `1234` ya está en uso | Otra aplicación lo usa | Cambia el puerto en la configuración del servidor y el mismo número en la URL. |
| «model not found» o error con el nombre del modelo | El valor de `model` no es un `id` válido | Copia el `id` tal como sale en `/v1/models`. |
| La respuesta de la API llega vacía | `max_tokens` demasiado bajo: todo se ha gastado en «pensar» | Sube `max_tokens` a 1500 o más. |
| El modelo responde en castellano o inglés aunque la pregunta sea en catalán | Modelos pequeños | Normal. No es un error tuyo; anótalo en la respuesta. |
| Windows pide permiso de red al activar el servidor | Aviso habitual del cortafuegos | No hace falta: el servidor es local. Puedes cancelar. |

---

**Datos.** Todo lo que preguntes al modelo corre en tu equipo. No subas al repositorio nada que no sea tu prueba y tu tabla de errores; y recuerda que los datos de inventario de la S3 no salen de tu ordenador.
