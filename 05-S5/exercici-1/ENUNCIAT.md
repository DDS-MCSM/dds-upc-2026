# Exercici 1 — Interroga el model

**Sessió 5 · Per equip (3–4 persones) · feina a casa, en dos nivells**
**Lliurable:** la plantilla `.Rmd` omplerta, el seu `.html` i `taula-errors.csv` al repo de l'equip, amb un `commit` que els contingui. Dos lliuraments:

- **Nivell mínim: abans de la S6 (dilluns 14/12, 18:30).** És un punt de control obligatori. La S6 comença amb la vostra taula.
- **Nivell complet: abans de dimecres 16/12, 23:59.** És el lliurament que es qualifica.

## Què has de fer

Al pont vau respondre cinc preguntes sobre el cas **només amb el graf** de `mitre`. Ara fareu les **mateixes cinc preguntes a un model de llenguatge** que corre al vostre portàtil, sobre els mateixos dos CVE: `CVE-2021-44228` (Log4Shell) i `CVE-2017-5645` (el control).

No mesureu el que el model *sap*, sinó el que *diu*. Cada afirmació de la resposta (un identificador, una relació, una versió, una mitigació) es marca **cert**, **fals** o **no verificable**, contrastant-la amb una font: NVD, MITRE (CWE, CAPEC, ATT&CK) o la vostra taula del pont.

L'exercici té dos nivells. El **mínim** és la taula d'errors: les crides, les repeticions i un veredicte amb font per a cada afirmació. El **complet** hi afegeix el tipus d'error, la comparació amb el pont, la síntesi, la lectura i les limitacions. El tipus d'error no cal al mínim: el classifiquem junts a la S6.

## Punt de partida

- **El model.** LM Studio (o Ollama) amb el model que vau instal·lar seguint `05-S5/guia-lm-studio.md`. Anoteu-ne el nom exacte i la quantització: sense això el resultat no es pot repetir.
- **La plantilla.** `kit/exercici-1-plantilla.Rmd` ([enllaç](../../kit/exercici-1-plantilla.Rmd)). Copieu-la a la carpeta de l'equip; porta l'enunciat desplegable, la taula d'errors amb les columnes fixades, les comprovacions i el `write_csv` final. Ompliu els *chunks* marcats `eval = FALSE` i treieu-los la marca.
- **La línia base.** El fitxer `taula_pont.csv` del vostre pont (`04-S4/pont/`, columnes `cve`, `pregunta`, `n`, `el graf hi arriba?`, `elements`), al costat de la plantilla. Si no el teniu, l'apartat 4 de «Què entrega l'informe» de l'enunciat del pont diu com desar-lo.

## Les cinc preguntes

Són les del pont i les de la plantilla, amb el mateix redactat. Si en canvieu el text (o les feu en anglès), ho dieu al registre.

| # | Pregunta |
|---|---|
| 1 | Quins CWE té el CVE? |
| 2 | Quins patrons d'atac (CAPEC) demostren aquests CWE? |
| 3 | Quines tècniques ATT&CK implementen aquests patrons? |
| 4 | Quins productes/plataformes (CPE) són afectats? |
| 5 | Quines mitigacions o defenses hi ha enllaçades? |

## Com es fa

### Nivell mínim (abans de la S6, dilluns 14/12, 18:30)

1. **Un prompt per pregunta**, igual per als dos CVE: només canvia l'identificador. Copieu el prompt exacte al registre (*chunk* `registre`), amb la temperatura i la data.
2. **Cobertura:** cinc preguntes × dos CVE amb el model local (deu crides).
3. **Variabilitat:** repetiu **tres cops** almenys una pregunta de cada CVE, sense canviar res. Mateixa entrada, mateixa resposta?
4. **Taula d'errors** (*chunk* `afirmacions`): una fila per afirmació, no per resposta. Una resposta que diu tres CWE són tres files.
5. **Veredicte amb font.** Cada fila porta la font que la decideix (`contrast`). Si cap font no la pot decidir, és **no verificable**: també és una resposta vàlida.

Al mínim deixeu `tipus_error` buit.

### Nivell complet (abans de dimecres 16/12, 23:59)

6. **Tipus d'error** (només a les falses): `segur però malament` (falsa i dita sense dubtar), `inventat` (l'identificador, la relació o la versió no existeix enlloc) o `altre`.
7. **Comparació amb el pont:** pregunta per pregunta, on coincideixen el graf i el model, on el model afirma el que el graf no té, i al revés.
8. **Síntesi, lectura i limitacions:** les dues columnes de síntesi («segur però malament» a Log4Shell, «inventat» al control) i què es pot concloure de la taula i què no.

Repartiu-vos la feina: cada persona pot portar un CVE o una part de les preguntes. Amb un model en CPU les respostes són lentes: comenceu les crides aviat.

Dues coses que no són errors vostres:

- **El pont i NVD poden no coincidir.** El graf de `mitre` són dades fins al 18/04/2025; NVD és d'avui. Si no coincideixen, anoteu-ho a `contrast`: és una troballa sobre la procedència de les dades, no un error del model ni vostre.
- **Un model petit s'equivoca molt.** L'objectiu no és trobar el millor model, sinó classificar bé com s'equivoca el que teniu.

**Model cloud: opcional.** El curs no en proporciona cap. Si en feu servir un de vostre, pregunteu-li només aquestes preguntes sobre CVE públics, ompliu `params$model_cloud` i les files amb `model = "cloud"`: suma, no resta. Mai hi enganxeu dades del vostre inventari ni res que no sigui públic.

## Què porta el lliurable

| Apartat | Nivell | Contingut |
|---|---|---|
| Registre | mínim | Model, versió o quantització, temperatura, prompt exacte i data, una fila per model |
| Taula d'errors | mínim (`tipus_error` buit) · complet | `afirmacions`, una fila per afirmació, sense files `EXEMPLE`; desada a `taula-errors.csv`. Al complet, amb `tipus_error` a les falses |
| Cobertura i veredictes | mínim | Les taules que la plantilla calcula soles |
| Variabilitat | mínim | Les repeticions i el que ha canviat entre execucions |
| Comparació amb el pont | complet | La taula pont contra model, amb una frase de lectura per pregunta |
| Síntesi | complet | Les dues columnes: «segur però malament» (Log4Shell) i «inventat» (control) |
| Lectura i limitacions | complet | Què es pot concloure i què no; xifres amb codi en línia |
| Procedència | mínim | `sessionInfo()` i el model, tal com surt del *chunk* final |

## Com es valida

1. Tanca RStudio, obre'l de nou, **Knit**. Ha de teixir sense errors i sense avisos de la plantilla (valors no permesos, files `EXEMPLE` i, al complet, falses sense tipus). Al mínim, poseu `nivell: "minim"` als paràmetres de la capçalera: així les falses sense `tipus_error` no avisen. Al complet, torneu-hi `nivell: "complet"`.
2. `taula-errors.csv` existeix al costat de l'`.Rmd` i té tantes files com la taula d'errors.
3. Algú altre de l'equip pot repetir una de les crides amb el registre i obtenir una resposta comparable (no idèntica: per això hi ha la secció de variabilitat).

## Criteris

| Criteri | Pes |
|---|---|
| Teixeix sense errors des d'una sessió nova | 10 % |
| Registre de l'execució (model, versió, temperatura, prompt, data) | 10 % |
| Cobertura: cinc preguntes × dos CVE × model local (el cloud suma, no resta) | 15 % |
| Veredicte amb contrast: cada afirmació amb cert / fals / no verificable i la font que ho demostra | 25 % |
| Comparació amb la línia base del pont | 15 % |
| Les dues columnes de síntesi («segur però malament» / «inventat») | 15 % |
| Lectura i limitacions: què es pot concloure i què no; xifres amb codi en línia | 10 % |

Els criteris i els pesos són els mateixos per als dos nivells: **la nota és la del lliurament complet**; el mínim és un punt de control obligatori.

**Avaluació:** aquest exercici forma part de la **Pràctica 2** (25 % de l'assignatura), amb els exercicis de les altres dues sessions de S5–S7.

**Avís del lliurament:** a cada lliurament, envia l'enllaç al *commit* al docent amb un missatge del campus (My_Tech_Space > Missatges), amb l'assumpte `[DDS] S5-E1 Nom de l'equip`.
