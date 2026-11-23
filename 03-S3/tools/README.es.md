# Herramientas de inventario de software (S3, ejercicio 2a)

Para el ejercicio 2a de la S3 necesitas un **inventario del software de tu portátil** en formato JSON. Esta carpeta tiene todo lo necesario:

| Fichero | Qué es |
|---|---|
| `collect-software.ps1` | Script para Windows: recoge el software instalado y escribe `outputs\raw-software.json` |
| `data-sample/inventory-sample.json` | Inventario anónimo de muestra de un PC Windows (82 programas), para quien no quiera ejecutar nada |

El script no necesita nada instalado. **Solo lee**: no modifica nada del sistema, no pide permisos de administrador y no envía nada por red.

**Si no tienes Windows** (macOS o Linux), trabaja con `data-sample/inventory-sample.json`: el ejercicio se hace igual.

## Regla: el JSON no se sube a ningún sitio

El inventario de software es un perfil de tu máquina y de ti (qué usas, qué versiones, qué rutas). Por eso:

- el fichero `outputs\raw-software.json` **se queda en tu portátil**: no lo subas al repo, ni lo compartas, ni lo pongas en el entregable;
- el `.gitignore` del repositorio de alumnos excluye `outputs/` y `*.json` (salvo la muestra anónima) para que no se suba por error; **tu repo personal no tiene ninguno**: copia en él `templates/personal-repo.gitignore` con el nombre `.gitignore`;
- en el entregable solo van **agregados** (recuentos, porcentajes) y una **muestra de 20 títulos elegidos por ti**.

## Cómo se ejecuta (Windows, PowerShell 5.1 o 7)

Desde la carpeta donde quieras que quede `outputs\`:

```powershell
powershell -ExecutionPolicy Bypass -File .\collect-software.ps1
```

O con una ruta de salida propia: `... -File .\collect-software.ps1 -OutputPath .\el-meu-inventari.json` (la carpeta se crea si hace falta). Si has descargado el fichero desde el navegador y Windows lo bloquea, haz clic derecho → Propiedades → «Desbloquear», o usa `-ExecutionPolicy Bypass` como arriba.

Salida por defecto: `.\outputs\raw-software.json`. Al acabar, el script escribe una línea con los recuentos.

## Estructura del JSON

Todos los campos pueden ser `null` (dato no disponible).

| Bloque | Contenido |
|---|---|
| `CollectedAt` | Fecha y hora local ISO 8601 con desfase (`2026-10-31T12:00:00.0000000+01:00`) |
| `Tools` | `Name`, `Available`, `Path`, `Version` de: git, python, node, npm, az, azd, docker, kubectl, rg, pwsh |
| `Appx` | Paquetes de la Microsoft Store: `Name`, `Version`, `Publisher`, `InstallLocation` |
| `Programs` | Programas del registro de *Uninstall*: `DisplayName`, `DisplayVersion`, `Publisher`, `InstallDate` (`AAAAMMDD` o `null`; muchos programas no la declaran) |
| `Errors` | Lista de `{Source, Message}`; vacía si todo ha ido bien |

`DisplayName` es lo que registró el instalador, y puede ser sucio (`vs_communityx64msi`, `${{arpDisplayName}}`) o localizado (`NVIDIA Controlador de gráficos`). Por eso casarlo con un CPE es difícil.

## Qué NO recoge

- **Programas instalados solo para el usuario** (clave `HKCU` del registro; p. ej. algunos Chrome, VS Code, Teams instalados «para mí»). Solo se lee `HKLM` (64 y 32 bits).
- **Aplicaciones portables** (un `.exe` descomprimido sin instalador) y programas copiados a mano.
- **Bibliotecas y paquetes de lenguaje**: `pip`, `npm`, paquetes de R, JARs… Solo aparecen las herramientas de la lista `Tools`, no lo que hay dentro.
- **Contenedores, máquinas virtuales y WSL**: el inventario es del sistema anfitrión. (Windows Subsystem for Linux aparece como un programa; su interior, no.)
- **Ficheros, usuarios, cuentas, configuración, servicios en marcha, puertos o claves de licencia.**
- **Actualizaciones de Windows** (*hotfixes*, KB) y controladores que no estén registrados como programa.
- **`Appx` de todos los usuarios**, si no eres administrador: el script recoge solo los de tu usuario y lo deja dicho en `Errors`. No es un error del inventario. El mensaje viene del sistema y puede salir en tu idioma.
- **Versión de las herramientas que no son `.exe`** (`.bat`, `.ps1`): `Version` queda a `null`.

## El dataset de muestra

`data-sample/inventory-sample.json` tiene el mismo formato que produce el script.

- **82 programas** en `Programs` (de 317 de un PC Windows de desarrollo), 15 paquetes de sistema en `Appx` y las 10 herramientas de `Tools`.
- Los títulos, versiones, editores y fechas de instalación son los reales de la máquina. Se ven las cosas que hacen difícil casar un título con un CPE: duplicados con versiones distintas, nombres internos, nombres localizados, versiones dentro del nombre (`7-Zip 26.05 (x64 edition)`), editores vacíos o que no son una empresa (`https://go.dev`), un nombre roto (`${{arpDisplayName}}`).
- **Anonimizado:** no hay nombre de usuario, nombres de máquina ni ninguna ruta personal (las rutas de `Tools` fuera de `Program Files` se han reducido a `C:\Tools\<fichero>`; las de `Appx`, a `C:\Program Files\WindowsApps\…`). Se han retirado los programas que perfilan a una persona (juegos, herramientas de identidad y claves, cuentas de nube). `CollectedAt` es una fecha fija, no la de la captura real. El orden de las filas es aleatorio.
- No es representativo de un PC de oficina: es un portátil con herramientas de desarrollo. Sirve para practicar el *tidy*, no para sacar conclusiones sobre «el software típico».

## Leerlo desde R

```r
library(jsonlite)
inv <- fromJSON("outputs/raw-software.json")   # o "data-sample/inventory-sample.json"
programs <- tibble::as_tibble(inv$Programs)
```

Los ficheros no llevan BOM y son UTF-8, así que `fromJSON()` los lee directamente.
