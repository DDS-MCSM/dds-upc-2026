# Data Driven Security — UPC, edició 2026

Material de l'assignatura *Data Driven Security* del màster de ciberseguretat de la UPC. Aquest repositori és públic i conté només el que necessites com a alumne: el material de cada sessió, la plantilla d'exercici i les instruccions per lliurar.

Fil de l'assignatura: *les dades de ciberseguretat són els estàndards* (CVE, CPE, CWE, CAPEC, ATT&CK) → *un model sol no n'hi ha prou; un sistema fonamentat en aquests estàndards, sí*. Un mateix cas, `CVE-2021-44228` (Log4Shell), travessa les vuit sessions.

## Calendari

Vuit sessions de 3 h (18:30–21:30).

| Sessió | Data | Docent | Carpeta |
|---|---|---|---|
| S1 Data Science i entorn | dj 19/11 | Humbert | [`01-S1`](01-S1/) |
| S2 Anàlisi reproduïble | dl 30/11 | Humbert | [`02-S2`](02-S2/) |
| S3 Dades elegants = estàndards | dt 01/12 | Humbert | [`03-S3`](03-S3/) |
| S4 Exploració, gràfics i ML | dj 03/12 | Humbert | [`04-S4`](04-S4/) |
| S5 Quatre generacions de model | dj 10/12 | Humbert | [`05-S5`](05-S5/) |
| S6 Del model al sistema | dl 14/12 | Humbert | [`06-S6`](06-S6/) |
| S7 Fonamentar en coneixement: KGCS | dt 15/12 | Humbert | [`07-S7`](07-S7/) |
| S8 Hackathon | dj 17/12 | Humbert | [`08-S8`](08-S8/) |

Entre S4 i S5 hi ha un exercici-pont (festiu 07–08/12, lliurament el 09/12).

## Requisits de l'entorn

- **R ≥ 4.4**
- **RStudio**
- **git**
- **Des de la S5: LM Studio amb un model local.** La guia és a [`05-S5/guia-lm-studio.md`](05-S5/guia-lm-studio.md).
- **El paquet `mitre` de la branca `dds-2026`.** No instal·lis el de CRAN: porta una mostra molt petita i no conté el cas de l'assignatura. La guia d'instal·lació (via GitHub i via tarball) arriba amb el material de [`01-S1`](01-S1/). El tarball i el seu `SHA256SUMS` es publiquen a les [*releases*](https://github.com/DDS-MCSM/dds-upc-2026/releases).

## Com es lliura cada exercici

1. Parteix de la plantilla [`templates/dds-template.Rmd`](templates/dds-template.Rmd) i copia-la al teu repositori personal.
2. Abans del primer *commit*, copia [`templates/personal-repo.gitignore`](templates/personal-repo.gitignore) al teu repositori amb el nom `.gitignore`: evita que hi pugis inventaris o resultats per error.
3. Escriu l'anàlisi al `.Rmd` i genera'n l'`.html` (*Knit*).
4. Puja al repositori el **`.Rmd` i l'`.html`**, amb un *commit* amb missatge clar.
5. El repositori és **privat**: afegeix-hi el docent com a col·laborador, amb l'usuari de GitHub `humbertcostas` (*Settings > Collaborators > Add people*).
6. Envia l'enllaç al *commit* al docent amb un missatge del campus (My_Tech_Space > Missatges), amb l'assumpte `[DDS] S<sessió>-E<exercici> Nom Cognom`; per exemple, `[DDS] S2-E1 Nom Cognom`. Als exercicis d'equip, el nom de l'equip.

Els exercicis **individuals** van al teu repositori personal. Els **d'equip** (des de la S3) van al repositori d'un dels membres, que hi afegeix la resta de l'equip i el docent: és «el repo de l'equip».

### Lliuraments i avaluació

Tres pràctiques (20 %, 25 % i 25 %) i un examen (30 %); cal un mínim de 5 a cada part.

| Sessió | Exercici | Qui | Pràctica | Pes dins la pràctica | Data límit |
|---|---|---|---|---|---|
| S1 | Exercici 0 · entorn | individual | no s'avalua | — | — |
| S2 | Exercici 1 · primer informe reproduïble | individual | P1 | 20 % | dc 02/12, 23:59 |
| S3 | Exercici 2 · l'inventari i el cas | 2a individual, 2b equip | P1 | 30 % | dg 06/12, 23:59 |
| S4 | Exercici 3 · exploració visual del cas | equip | P1 | 20 % | dc 09/12, 23:59 |
| S4 → S5 | Exercici-pont · el graf del cas | equip | P1 | 30 % | dc 09/12, 23:59 |
| S5 | Exercici 1 de la S5 · interroga el model | equip | P2 | es dirà a la S6 | mínim dl 14/12, 18:30 · complet dc 16/12, 23:59 |
| S6 | Exercici 2 de la S6 | vegeu l'enunciat | P2 | s'indica a la sessió | s'indica a la sessió |
| S7 | Exercici 3 de la S7 | vegeu l'enunciat | P2 | s'indica a la sessió | s'indica a la sessió |
| S8 | Hackathon | equip | P3 | 100 % | a l'aula, dj 17/12 |

Els exercicis de S5–S7 tornen a numerar-se de l'1 al 3: anomena'ls sempre amb la sessió («exercici 1 de la S5»).

Els exercicis de S2 a S4 i el pont van tenir al final un termini únic, el dimecres 09/12 a les 23:59, sense penalització (avís del 06/12 pel campus). L'exercici 1 de la S5 es lliura en dos nivells; l'enunciat diu què porta cadascun.

## Dades i privadesa

Els inventaris de programari i qualsevol dataset personal **no es pugen mai** (vegeu [`data/`](data/)). Queden al teu portàtil.

## Estructura

```
01-S1 … 08-S8/   Una carpeta per sessió
kit/             Plantilles dels exercicis S5–S8, fitxa de compliance i rúbrica
templates/       Plantilla d'exercici (.Rmd)
data/            Sense dades: vegeu-hi el perquè
releases/        Sobre la publicació del paquet mitre
```

## Llicències

- **Material** (text, enunciats, presentacions): [CC BY-SA 4.0](LICENSE).
- **Codi**: [MIT](LICENSE-CODE).
