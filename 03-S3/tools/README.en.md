# Software inventory tools (S3, exercise 2a)

For exercise 2a of S3 you need an **inventory of the software on your laptop** in JSON format. This folder has everything you need:

| File | What it is |
|---|---|
| `collect-software.ps1` | Windows script: collects the installed software and writes `outputs\raw-software.json` |
| `data-sample/inventory-sample.json` | Anonymous sample inventory from a Windows PC (82 programs), for those who do not want to run anything |

The script needs nothing installed. **It only reads**: it does not change anything on the system, does not ask for administrator rights and does not send anything over the network.

**If you do not have Windows** (macOS or Linux), work with `data-sample/inventory-sample.json`: the exercise is done the same way.

## Rule: the JSON is not uploaded anywhere

The software inventory is a profile of your machine and of you (what you use, which versions, which paths). Therefore:

- the file `outputs\raw-software.json` **stays on your laptop**: do not upload it to the repo, do not share it and do not put it in the deliverable;
- the `.gitignore` of the student repository excludes `outputs/` and `*.json` (except the anonymous sample) so that it is not uploaded by mistake; **your personal repo has none**: copy `templates/personal-repo.gitignore` into it with the name `.gitignore`;
- only **aggregates** (counts, percentages) and a **sample of 20 titles chosen by you** go into the deliverable.

## How to run it (Windows, PowerShell 5.1 or 7)

From the folder where you want `outputs\` to end up:

```powershell
powershell -ExecutionPolicy Bypass -File .\collect-software.ps1
```

Or with an output path of your own: `... -File .\collect-software.ps1 -OutputPath .\el-meu-inventari.json` (the folder is created if needed). If you downloaded the file from the browser and Windows blocks it, right-click → Properties → “Unblock”, or use `-ExecutionPolicy Bypass` as above.

Default output: `.\outputs\raw-software.json`. When it finishes, the script prints one line with the counts.

## JSON structure

Every field can be `null` (data not available).

| Block | Content |
|---|---|
| `CollectedAt` | Local date and time, ISO 8601 with offset (`2026-10-31T12:00:00.0000000+01:00`) |
| `Tools` | `Name`, `Available`, `Path`, `Version` of: git, python, node, npm, az, azd, docker, kubectl, rg, pwsh |
| `Appx` | Microsoft Store packages: `Name`, `Version`, `Publisher`, `InstallLocation` |
| `Programs` | Programs from the *Uninstall* registry key: `DisplayName`, `DisplayVersion`, `Publisher`, `InstallDate` (`AAAAMMDD` or `null`; many programs do not declare it) |
| `Errors` | List of `{Source, Message}`; empty if everything went well |

`DisplayName` is whatever the installer registered, and it can be messy (`vs_communityx64msi`, `${{arpDisplayName}}`) or localised (`NVIDIA Controlador de gráficos`). That is why matching it to a CPE is hard.

## What it does NOT collect

- **Programs installed for the current user only** (registry key `HKCU`; e.g. some Chrome, VS Code or Teams installs done “for me”). Only `HKLM` is read (64 and 32 bits).
- **Portable applications** (an unzipped `.exe` with no installer) and programs copied by hand.
- **Libraries and language packages**: `pip`, `npm`, R packages, JARs… Only the tools in the `Tools` list appear, not what is inside them.
- **Containers, virtual machines and WSL**: the inventory is of the host system. (Windows Subsystem for Linux appears as a program; its inside does not.)
- **Files, users, accounts, configuration, running services, ports or licence keys.**
- **Windows updates** (*hotfixes*, KB) and drivers that are not registered as a program.
- **`Appx` for all users**, if you are not an administrator: the script collects only those of your user and records it in `Errors`. It is not an inventory error. The message comes from the system and may appear in your language.
- **Version of tools that are not `.exe`** (`.bat`, `.ps1`): `Version` stays `null`.

## The sample dataset

`data-sample/inventory-sample.json` has the same format the script produces.

- **82 programs** in `Programs` (out of 317 from a Windows development PC), 15 system packages in `Appx` and the 10 tools in `Tools`.
- The titles, versions, publishers and install dates are the real ones from the machine. They show the things that make matching a title to a CPE hard: duplicates with different versions, internal names, localised names, versions inside the name (`7-Zip 26.05 (x64 edition)`), empty publishers or publishers that are not a company (`https://go.dev`), a broken name (`${{arpDisplayName}}`).
- **Anonymised:** there is no user name, no machine names and no personal path (the `Tools` paths outside `Program Files` were reduced to `C:\Tools\<file>`; the `Appx` ones, to `C:\Program Files\WindowsApps\…`). Programs that profile a person (games, identity and key tools, cloud accounts) were removed. `CollectedAt` is a fixed date, not the one of the real capture. The order of the rows is random.
- It is not representative of an office PC: it is a laptop with development tools. It is for practising *tidy*, not for drawing conclusions about “typical software”.

## Reading it from R

```r
library(jsonlite)
inv <- fromJSON("outputs/raw-software.json")   # or "data-sample/inventory-sample.json"
programs <- tibble::as_tibble(inv$Programs)
```

The files have no BOM and are UTF-8, so `fromJSON()` reads them directly.
