# Exercici 3 — Amb i sense grounding

**Sessió 7 · Per equip · 15 min a classe (21:00–21:15) i la resta a casa**
**Lliurable:** la plantilla `.Rmd` omplerta i el seu `.html` al repo de l'equip, amb un `commit` que els contingui, **abans de dijous 17/12 a les 18:30**. Les tres columnes d'aquest exercici són el punt de partida de l'última sessió.

## Què has de fer

Al pont vau respondre cinc preguntes sobre el cas **només amb el graf de `mitre`**; a l'exercici 1 les vau fer a **un model de llenguatge sol**. Ara les feu a un **graf de coneixement**: el subgraf del cas extret del graf KGCS publicat (`dataset-v1.2.1`). El podeu consultar amb l'explorer, sense instal·lar res, o carregat al Neo4j del vostre portàtil (guia a `07-S7/acces/guia-acces-kgcs.md`). Mateixos dos CVE: `CVE-2021-44228` (Log4Shell) i `CVE-2017-5645` (el control).

Per a cada pregunta i cada CVE heu de donar **tres coses**: la resposta del graf, la **consulta exacta** que l'ha produïda i els **identificadors** que ha retornat. Després poseu la resposta al costat de les altres dues columnes (pont i model sol) i busqueu on el graf **no** respon.

## Punt de partida

- **El graf.** El subgraf del cas. Sense instal·lar res: l'explorer (`07-S7/acces/explorer-kgcs-cas.html`), que s'obre al navegador. Amb Neo4j: `kgcs-cas.dump` (release `kgcs-cas-1.0.0`) carregat seguint la guia; en aquest cas, comproveu abans de començar que la consulta de prova dona `cve = 2 · cwe = 4 · capec = 55 · tecniques = 7 · d3fend = 29 · plataformes = 1836`. Si no, no és el graf del cas.
- **La versió del graf.** A l'explorer és a la capçalera; amb Neo4j, la consulta 6 de les consultes de referència (`MATCH (b:BuildMetadata) …`). Ha de dir `specVersion` 1.2.1 i `buildTimestamp` 2026-11-27. Apunteu-la al `params$versio_graf` de la plantilla: **sense versió, cap resposta del graf és citable**.
- **La plantilla.** `kit/exercici-3-plantilla.Rmd` ([enllaç](../../kit/exercici-3-plantilla.Rmd)). Copieu-la a la carpeta de l'equip; porta l'enunciat desplegable, la taula de KGCS amb les columnes fixades, la comprovació de les 10 files i la taula de tres columnes. Dues notes sobre la plantilla: on diu «el graf KGCS», és el vostre subgraf del cas (mateixa versió de `BuildMetadata`); i la clau del node CVE és **`cveId`** (`MATCH (v:Vulnerability {cveId: 'CVE-2021-44228'})`), no `id` com a la fila d'exemple.
- **Les altres dues columnes.** `taula_pont.csv` del vostre pont (`04-S4/pont/`) i `taula-errors.csv` del vostre exercici 1, al costat de l'`.Rmd`. Si no en teniu una, la plantilla ho diu i la columna queda buida: lliureu igualment.
- **Les consultes de referència.** `07-S7/exercici-3/consultes-referencia.cypher`: una per pregunta (la 4 en té dues versions). Són la xarxa de seguretat, no el punt de partida: vegeu «Com es fa».

## Les cinc preguntes

Són les del pont i de l'exercici 1, amb el mateix redactat.

| # | Pregunta | Al graf, la cadena que s'espera |
|---|---|---|
| 1 | Quins CWE té el CVE? | `Vulnerability` –`CAUSED_BY`→ `Weakness` |
| 2 | Quins patrons d'atac (CAPEC) demostren aquests CWE? | `Weakness` –`DEMONSTRATED_BY`→ `AttackPattern` |
| 3 | Quines tècniques ATT&CK implementen aquests patrons? | `AttackPattern` –`IMPLEMENTS`→ `Technique` |
| 4 | Quins productes/plataformes (CPE) són afectats? | `Vulnerability` –`HAS_CONFIGURATION`→ … –`MATCHES_PLATFORM`→ `Platform` (quatre salts), o `AFFECTS` (dos salts) |
| 5 | Quines mitigacions o defenses hi ha enllaçades? | `Technique` –`MITIGATED_BY`→ `DefensiveTechnique` |

Claus dels nodes: `cveId`, `cweId`, `capecId`, `attackId`, `d3fendId`. L'esquema complet (etiquetes i relacions del subgraf) és a la guia d'accés, pas 2.

## Com es fa

Hi ha tres vies. Digueu quina heu fet servir a `params$acces`.

1. **Explorer (`07-S7/acces/explorer-kgcs-cas.html`).** No cal instal·lar res: s'obre al navegador i funciona sense xarxa. Respon les cinc preguntes i mostra la versió del graf, però no executa Cypher: a la columna `consulta` poseu la consulta de referència corresponent i a `acces` «explorer».
2. **Neo4j Browser (`http://localhost:7474`).** Si teniu el subgraf carregat. Escriviu el Cypher vosaltres. Les consultes de referència són el punt de partida; modifiqueu-les si cal i apunteu la versió que heu executat.
3. **MCP (`mcp-neo4j-cypher`) amb un assistent.** Si teniu el subgraf carregat i un assistent amb MCP. Li demaneu la pregunta en llenguatge natural i **ell genera el Cypher** i l'executa contra el vostre graf. Copieu al lliurable la consulta tal com l'ha executada (es veu a la crida de l'eina), no la vostra pregunta. Si l'assistent respon sense executar cap consulta, la resposta **no val**: demaneu-li que l'executi. **`get_neo4j_schema` falla** amb aquesta combinació de versions (la guia ho diu): si l'assistent necessita l'esquema, passeu-li les etiquetes i les claus de la taula de dalt.

Regles que valen per a les tres vies:

- **Cada resposta porta la cadena.** Si una resposta no diu per quines relacions ha passat, no és una resposta fonamentada. Al graf no hi ha cap aresta `Vulnerability → Technique`: una resposta que salti CWE i CAPEC és inventada.
- **Buit no vol dir segur.** Una consulta que torna zero files vol dir que el graf **no té aquest enllaç**, no que no existeixi. Ho anoteu com a resposta, amb la consulta.
- **Repartiu-vos els CVE** o les preguntes. Una persona executa, una altra comprova els identificadors contra la columna del pont.
- **Vigileu l'assistent.** Si escriu una etiqueta o una relació que no existeix a l'esquema (`CWE`, `HAS_CWE`, `Mitigation`, `cve_id`…), passen dues coses possibles: error de sintaxi o resultat buit que sembla «no hi ha res». Totes dues van a la secció «consulta inventada». Per comprovar l'esquema sense l'eina que falla: `CALL db.labels()` i `CALL db.relationshipTypes()` al Browser.

## Què és igual i què és diferent respecte del graf complet

A classe la travessia en viu es fa sobre el graf KGCS complet publicat (7,2 milions de nodes); vosaltres treballeu sobre el subgraf (2.993 nodes). Per a les cinc preguntes sobre els dos CVE **les respostes són idèntiques** (mateixos identificadors, mateixos recomptes: 51/3/1/0 CAPEC per CWE, 7 tècniques, 29 defenses, 1.836 i 1.813 plataformes, 332 per al control). El subgraf és deliberadament més petit en tot el que no és el cas: no hi ha cap altre CVE (no es pot preguntar «quants CVE comparteixen CWE-502»; al graf complet són 3.753), ni CAR, SHIELD, Engage, tàctiques, subtècniques, conseqüències de CAPEC ni el mòdul ATLAS. Si una pregunta vostra necessita això, el graf respondrà buit: és un límit del subgraf, no del cas, i cal dir-ho així. Una diferència que **no** és del subgraf sinó del model: el graf KGCS no té la jerarquia CWE → CWE que `mitre` sí que tenia, així que el «camí alternatiu a 5 passes» del control que vau trobar al pont aquí no existeix enlloc.

## El cas on el graf no respon

N'heu de documentar **almenys un**. El candidat natural: les mitigacions (o els patrons CAPEC) de `CWE-917`, que al graf té zero `DEMONSTRATED_BY`. Però el control també en dona: `CAPEC-586` no implementa cap tècnica, i el `CVE-2017-5645` no té cap defensa per la cadena. Per a cada cas: la pregunta, què retorna el graf (res? una part?), la consulta, i **per què** (falta cobertura de la font, l'enllaç no existeix, la dada no és actual, l'esquema no modela el que demaneu, el subgraf no ho inclou).

## Què porta el lliurable

| Apartat | Contingut |
|---|---|
| Versió del graf i accés | `BuildMetadata` (`specVersion`, `buildTimestamp`) i la via (`MCP`, `Browser`, `explorer`) |
| Columna 1 i 2 | La taula del pont i el resum de la taula d'errors, tal com la plantilla les llegeix |
| Columna 3 (KGCS) | Deu files: CVE, pregunta, resposta, `n`, identificadors, consulta exacta, `cap_resposta` |
| Taula de tres columnes | Travessia manual / LLM sol / KGCS, per pregunta i per CVE, amb una frase de lectura per pregunta |
| Cas on el graf no respon | Almenys un, amb la consulta i el perquè |
| Consulta inventada | Si heu fet servir un assistent: la seva consulta, què no existia, què va passar i com ho vau corregir; o «cap» i què heu mirat per saber-ho. Amb l'explorer o el Browser, «no aplica» |
| Lectura i limitacions | Què guanya el graf (identificadors, relacions, procedència) i què no resol (cobertura, actualitat, latència, cost); xifres amb codi en línia |
| Procedència | `sessionInfo()` i la versió del graf, tal com surt del *chunk* final |

## Com es valida

1. Tanca RStudio, obre'l de nou, **Knit**. Ha de teixir sense errors i sense avisos de la plantilla (files `EXEMPLE`, files que falten, versió del graf buida).
2. Cada fila de la columna KGCS es pot repetir: algú altre de l'equip executa la consulta tal com és al lliurable i obté els mateixos identificadors.
3. **Cap contrasenya** del Neo4j ni cap ruta absoluta al fitxer ni al repo.

## Criteris

| Criteri | Pes |
|---|---|
| Teixeix sense errors des d'una sessió nova | 10 % |
| Versió del graf (`BuildMetadata`) i procedència: cada resposta de KGCS amb identificadors i consulta | 20 % |
| Taula de tres columnes completa: cinc preguntes × dos CVE | 25 % |
| Cas on el graf no respon: la pregunta, què retorna i per què (cobertura, enllaç absent, actualitat…) | 20 % |
| Consulta inventada (o per què no n'hi ha hagut) | 10 % |
| Lectura: què guanya el graf, què no resol; xifres amb codi en línia | 10 % |
| Reproduïbilitat: sense credencials ni rutes absolutes, amb `commit` | 5 % |

**Avaluació:** aquest exercici forma part de la **Pràctica 2** (25 % de l'assignatura), amb els exercicis de les altres dues sessions de S5–S7.

**Avís del lliurament:** Envia l'enllaç al *commit* al docent amb un missatge del campus (My_Tech_Space > Missatges), amb l'assumpte `[DDS] S7-E3 Nom de l'equip`.
