# Exercici 1 — El teu primer informe reproduïble

**Sessió 2 · Individual · 90 min (1a: 15 min a classe, 1b: 30 min a classe, la resta a casa)**
**Lliurable:** un fitxer `.Rmd` i el seu `.html` al teu repo personal, amb un `commit` que els contingui.
**Lliurament:** dimecres 02/12/2026, 23:59 · Pràctica 1 (vegeu «Lliurament i avaluació» al final).

## Què has de fer

Construeix un informe en R Markdown que respongui, amb dades reals de vulnerabilitats, tres preguntes. L'informe ha de teixir-se (`knit`) a HTML **d'una sola passada**, sense tocar res a mà, des d'una sessió d'R nova.

## Punt de partida

Fes servir la plantilla de l'assignatura (`templates/dds-template.Rmd`; còpia al teu repo). Les dades són la taula `cve.nist` del paquet `mitre`, branca `dds-2026` (versió `1.0.0.9100`; **no** la de CRAN). Instal·lació i comprovació: la guia d'instal·lació de [`01-S1`](../../01-S1/guia-instalacio.md).

Comprova-ho abans de res:

```r
packageVersion("mitre")   # 1.0.0.9100
nrow(mitre::cve.nist)     # 210804
```

Si et surt `1.0.0` o una taula amb 25 files, tens el paquet de CRAN: desinstal·la'l i segueix el kit.

Per consultar la sintaxi d'R Markdown (capçalera YAML, *chunks*, opcions), tens el [full de referència de Posit](https://opensource.posit.co/resources/cheatsheets/rmarkdown/rmarkdown.pdf).

## 1a — Teixeix la plantilla i fes-la teva

La plantilla ja porta un informe mínim que funciona: un histograma de la puntuació CVSS v3, una taula de resum i tres limitacions. No l'has d'escriure de zero; l'has de **teixir, entendre i modificar**.

1. Copia la plantilla al teu repo, posa el teu nom a `params$equip` i fes **Knit** sense tocar res més. Ha de funcionar tal qual.
2. Canvia l'amplada de barra de l'histograma (`binwidth`) i torna a teixir. Deixa la que ensenyi millor la forma i digues per què en una frase.
3. El README de `mitre` fa el mateix gràfic amb una sola línia, `hist(mitre::cve.nist$cvss3.score)`. Prova-la a la consola: què fa amb els CVE que no tenen puntuació v3, i on ho diu?
4. Escriu **dues frases** que interpretin la forma de la distribució. Les xifres que hi citis (quants CVE hi ha al gràfic, quants s'han exclòs) han de venir de **codi en línia** (`` `r ...` ``), no d'haver-les copiat a mà.

> Pista: no tots els CVE tenen puntuació v3. La plantilla els exclou amb un `filter()`; el teu text ha de dir quants són.

## 1b — Ampliació: CVE per any i CWE més freqüents

1. **CVE per any de publicació.** Treu l'any de `published.date` amb `lubridate::year()`, **fixant abans la zona horària a UTC** (`lubridate::with_tz(published.date, "UTC")`), i compta quants CVE hi ha cada any. Ja ho vas fer a l'exercici 0 amb `table()`; ara ha de quedar en un gràfic i en una taula dins de l'informe. Sense fixar la zona, l'any d'un centenar de CVE depèn de l'ordinador que teixeix, i el teu resultat no seria el mateix que el d'algú en un altre fus horari.
2. **Top 10 de CWE.** La columna `problem.type` és una cadena de text amb format JSON, per exemple `["CWE-20","CWE-400","CWE-502"]`. Extreu-ne els identificadors amb `stringr::str_extract_all(cve.nist$problem.type, "CWE-\\d+")`, desa'ls en un sol vector i compta'ls amb `table()`. Mostra els deu més freqüents en una taula amb `knitr::kable()`, amb el nom de cada CWE. El nom és a `mitre::cwe.weaknesses`; enllaçar dues taules (un *join*) és matèria de la S3, i per això aquí tens la línia feta (`taula` és el resultat de `table()` ordenat de més a menys):

   ```r
   top10 <- tibble(cwe = names(taula)[1:10], mencions = as.integer(taula[1:10])) |>
     left_join(mitre::cwe.weaknesses |> transmute(cwe = paste0("CWE-", ID), nom = Name), by = "cwe")
   ```

3. **El cas.** Cerca a `cve.nist` els dos CVE del cas del curs (`CVE-2021-44228` i `CVE-2017-5645`) i mostra'n el `cve.id`, el `problem.type` i la puntuació v3 en una taula.
4. **Limitacions.** Escriu tres punts sobre què **no** et diu aquest informe (vegeu les preguntes de sota).

## Preguntes que has de respondre al text

- Quants CVE tens en total, quants tenen puntuació v3 i quants tenen almenys un CWE? (Tres xifres, totes amb codi en línia.)
- El 2025 té menys CVE que el 2024. Vol dir que hi ha menys vulnerabilitats? Què diu `max(published.date)`?
- Mira els anys anteriors al 2017. Et sembla que la xifra descriu la realitat o el *sample*? Com ho podries comprovar?
- Els CWE que has comptat, són CWE per **CVE** o per **menció**? Quina diferència fa?

## Les quatre regles, aplicades

Abans de lliurar, comprova que el teu informe les compleix:

| Regla | Comprovació |
|---|---|
| Projecte portable | Cap ruta absoluta (`C:\...`); cap `setwd()`. |
| Cap manipulació manual de dades | Cap número copiat de la consola al text; res d'Excel pel mig. |
| Resultats connectats amb el text | Cada xifra del text és codi en línia. |
| Control de versions | `git log` mostra el `.Rmd` i el `.html` en un `commit`. |

## Com es valida

1. Tanca RStudio, obre'l de nou, **Knit**. Si falla o canvia el resultat, no és reproduïble.
2. Algú altre (el docent, un company) ha de poder fer el mateix amb el teu repo i obtenir el mateix HTML llevat de la data.
3. La secció *Procedència* (`sessionInfo()`) ha de dir la versió de `mitre`.

## Criteris

| Criteri | Pes |
|---|---|
| Teixeix sense errors des d'una sessió nova | 30 % |
| Gràfic i taula de CVE per any i taula del top 10 de CWE, correctes (el gràfic i la taula que ja porta la plantilla no compten) | 25 % |
| Xifres del text connectades amb el codi | 20 % |
| Interpretació i limitacions honestes | 15 % |
| Versionat a git, sense rutes absolutes | 10 % |

## Lliurament i avaluació

- **Data límit:** dimecres 02/12/2026, 23:59.
- **Com:** segueix «Com es lliura cada exercici» del README del repositori d'alumnes (repo privat, docent com a col·laborador, enllaç al *commit* per missatge del campus (My_Tech_Space > Missatges) amb l'assumpte `[DDS] S2-E1 Nom Cognom`).
- **Avaluació:** aquest exercici és el 20 % de la **Pràctica 1**, que val el 20 % de l'assignatura. La Pràctica 1 la formen l'exercici 1 (S2, 20 %), l'exercici 2 (S3, 30 %), l'exercici 3 (S4, 20 %) i l'exercici-pont (30 %).
