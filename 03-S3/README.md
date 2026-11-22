# S3 — Dades elegants = estàndards

Dimarts 01/12/2026 · Docent: Humbert

| Fitxer | Què |
|---|---|
| [`tools/README.md`](tools/README.md) | Inventari de programari del teu portàtil (Windows) — **executa'l abans de la sessió**; l'inventari no surt del teu equip |
| [`tools/collect-software.ps1`](tools/collect-software.ps1) | Script d'inventari (PowerShell, sense dependències) |
| [`tools/data-sample/inventory-sample.json`](tools/data-sample/inventory-sample.json) | Mostra anònima (82 programes) per a qui no pot o no vol executar l'script |
| [`deck/S3-deck.html`](deck/S3-deck.html) | Presentació de la sessió |
| [`exercici-2/ENUNCIAT.md`](exercici-2/ENUNCIAT.md) | Exercici 2: del teu inventari a dades elegants (2a) i el cas Log4Shell amb CWE i plataformes (2b) |
| [`equips-plantilla.md`](equips-plantilla.md) | Equips de 3–4 persones (s'omple a l'aula; valen per al pont i la S8) |

Plantilla de l'informe: [`templates/dds-template.Rmd`](../templates/dds-template.Rmd).

Lliurament de l'exercici 2: diumenge 06/12/2026, 23:59 (Pràctica 1). Abans del primer *commit*, posa al teu repo personal el `.gitignore` de [`templates/personal-repo.gitignore`](../templates/personal-repo.gitignore).

**Opcional:** [`win-audit-lab`](https://github.com/DDS-MCSM/win-audit-lab), l'auditoria de només lectura que es va presentar a la S1, serveix per conèixer el teu equip. **L'exercici 2 no la fa servir**: parteix del JSON de `collect-software.ps1` o de la mostra. Si l'executes, el seu `inventory.csv` porta el nom de l'equip i tampoc es puja.
