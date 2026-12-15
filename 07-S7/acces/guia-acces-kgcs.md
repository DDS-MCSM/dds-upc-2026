# Guia d'accés al graf KGCS — Data Driven Security 2026

**Per tenir el graf del cas al teu portàtil.** A la sessió 7 (15/12/2026) l'exercici es pot fer amb l'explorer, sense instal·lar res (últim apartat). Per carregar el graf en un Neo4j teu hi ha dos camins provats: amb Docker (uns 30–45 minuts i una connexió estable: es baixa una imatge de Neo4j d'uns 1,1 GB) o amb Neo4j Desktop, si ja el tens instal·lat. No hi ha cap servidor compartit: cadascú treballa amb el seu graf local. Si alguna cosa falla, anota el missatge d'error exacte i porta'l a classe.

Repositori de l'assignatura: <https://github.com/DDS-MCSM/dds-upc-2026>

## Què farem

El graf de coneixement KGCS complet és públic, però gran: la release [`dataset-v1.2.1`](https://github.com/Ariadna-KGCS/kgcs-pipeline/releases/tag/dataset-v1.2.1) de `kgcs-pipeline` és un dump de 972 MB amb 7,2 milions de nodes, i només el carrega Neo4j Enterprise (vegeu «El graf complet», al final). Per a l'exercici no el necessites: et donem **el subgraf del cas**, tallat d'aquell mateix graf: els dos CVE (CVE-2021-44228, Log4Shell, i CVE-2017-5645, el control) i tot el que hi arriba per la cadena CWE → CAPEC → tècnica ATT&CK → defensa D3FEND, més les plataformes afectades, KEV, EPSS i SSVC. Són **2.993 nodes i 3.650 relacions** (hi inclou el node `BuildMetadata`, que diu de quin build surt): és el mateix graf que consultarem a la S7, en petit.

| Peça | Versió amb què s'ha provat | Per a què |
|---|---|---|
| Neo4j **Community** | **2026.09.0** | la base de dades del graf |
| APOC Core | 2026.09.0 (el mateix que Neo4j) | biblioteca de procediments (recomanat; les consultes del cas no la necessiten) |
| Dump del subgraf `kgcs-cas.dump` | graf KGCS `dataset-v1.2.1`, `specVersion` 1.2.1, build 2026-11-27 | les dades |
| Docker Desktop **o** Neo4j Desktop | Docker: imatge `neo4j:2026.09.0`. Neo4j Desktop 2.3.3 amb una instància 2026.11.0 (15/12/2026) | per executar Neo4j |
| Claude Desktop + `uv` | `mcp-neo4j-cypher` 0.6.0 | per consultar el graf en llenguatge natural (opcional) |

> **Compte amb la versió.** Un dump només es pot carregar en una versió de Neo4j **igual o més nova** que la que el va crear. El nostre és de **2026.09.0**: en una versió més antiga (per exemple la 2026.05) la càrrega falla amb «Downgrade is not supported». Si no pots fer coincidir la versió, usa l'**script Cypher** (pas 1b): funciona en qualsevol versió.

## Quatre camins, per ordre de preferència

1. **Docker + dump** (opció A i pas 1). Camí principal: és el que hem provat pas a pas.
2. **Neo4j Desktop + dump** (opció B). Si ja tens Neo4j Desktop instal·lat; provat el 15/12/2026.
3. **Docker + script Cypher** (pas 1b). Si el dump no carrega per la versió.
4. **L'explorer HTML** (`07-S7/acces/explorer-kgcs-cas.html`). No cal instal·lar res: un sol fitxer que s'obre al navegador i respon les cinc preguntes del cas sense xarxa. Serveix si el teu equip no et deixa instal·lar res. Veure l'últim apartat.

## 0. Instal·lar Neo4j Community

### Requisits

- **Memòria:** Neo4j amb aquest subgraf ocupa uns **0,8 GB** de RAM (mesurat a Docker amb uns 31 GB disponibles; amb menys RAM Neo4j s'ajusta sol, però no ho hem mesurat). Amb 8 GB de RAM a l'equip va sobrat; amb 4 GB, tanca altres programes.
- **Disc:** uns **1,5 GB** lliures (la imatge de Neo4j ~1,1 GB; el graf és d'uns 4 MB, però Neo4j reserva espai pels registres de transaccions).
- **Permisos:** instal·lar Docker Desktop o Neo4j Desktop **demana permisos d'administrador** a Windows; Docker Desktop, a més, necessita la virtualització activada (WSL 2). Si l'equip és de l'aula i no te'ls deixa, passa a l'explorer.
- **Java:** **no cal instal·lar-lo** (la imatge de Docker i Neo4j Desktop ja el porten).
- **Internet:** per baixar la imatge i el plugin d'APOC. Si hi ha proxy, pot fallar: vegeu «Problemes coneguts».

### Opció A: Docker (la que hem provat)

1. Instal·la **Docker Desktop** (<https://www.docker.com/products/docker-desktop/>), obre'l i espera que digui que s'està executant.
2. Comprova-ho en una terminal (PowerShell):

```powershell
docker --version
```

**Comprovació:** surt un número de versió. Si diu que no troba `docker`, reobre la terminal o reinicia.

3. Baixa la imatge de Neo4j. És la descàrrega grossa (uns 1,1 GB): fes-la a casa, amb bona connexió.

```powershell
docker pull neo4j:2026.09.0
docker images neo4j
```

**Comprovació:** la segona ordre mostra una fila amb `neo4j` i l'etiqueta `2026.09.0`. Si no hi surt, la descàrrega no ha acabat: repeteix la primera ordre.

Amb Docker no s'instal·la Neo4j al teu sistema. Hi intervenen tres peces, i convé saber quina és quina perquè els passos següents les fan servir:

| Peça | Què és | Com es diu aquí |
|---|---|---|
| Imatge | El Neo4j empaquetat, tal com es baixa | `neo4j:2026.09.0` |
| Volum | On es desen les dades del graf; sobreviu encara que s'esborri el contenidor | `kgcs_cas_data` |
| Contenidor | El Neo4j en marxa, creat a partir de la imatge i connectat al volum | `kgcs-cas` |

El contenidor el crearàs al pas 1.4, després de carregar-hi el dump. Només es crea una vegada: els altres dies s'atura i es torna a engegar (pas 1.6).

### Opció B: Neo4j Desktop (provada el 15/12/2026)

Provada a Windows amb Neo4j Desktop 2.3.3 i una instància de Neo4j 2026.11.0. Si ja tens Neo4j Desktop, no et cal Docker.

1. Instal·la Neo4j Desktop (<https://neo4j.com/download/>) i obre'l.
2. Baixa els fitxers i verifica'ls (passos 1.1 i 1.2). Els passos 1.3, 1.4 i 1.6 són de Docker: salta-te'ls.
3. Crea una instància nova **a partir del fitxer**: botó **Create** (a dalt a la dreta), posa-li un nom (per exemple `kgcs-cas`), deixa la versió que surt per defecte (ha de ser la **2026.09.0 o més nova**), tria un usuari i una contrasenya i selecciona `kgcs-cas.dump`. El dump es carrega a la base de dades `neo4j`.
4. Engega la instància (ha de dir `RUNNING`) i obre-hi l'eina de consultes (**Query**). A dalt ha de dir `Database: neo4j`, i al panell de l'esquerra, **Nodes (2993)** i **Relationships (3650)**.
5. Executa la consulta de prova del pas 1.5. Ha de donar `2 · 4 · 55 · 7 · 29 · 1836`.

Tres coses a saber:

- Neo4j Desktop només té **una instància en marxa** alhora: en engegar-ne una, atura l'altra.
- La instància fa servir el port 7687, el mateix que el contenidor de Docker de l'opció A. No els tinguis tots dos engegats.
- L'usuari i la contrasenya són els que has triat en crear la instància; són els que demana el pas 2 (MCP). L'edició que instal·la Neo4j Desktop no és la Community: per a aquest dump és igual.

Si el dump no carrega (per exemple, «Downgrade is not supported» perquè la instància és d'una versió anterior a la 2026.09.0), fes servir l'**opció A** o l'explorer.

### Si l'equip no deixa instal·lar res

Salta a **«Sense instal·lar res: l'explorer»**. Respon les mateixes cinc preguntes; no pots escriure Cypher, però pots comprovar tots els números.

## 1. Baixar el dump, verificar-lo i carregar-lo

### 1.1 Baixar

A la **release** `kgcs-cas-1.0.0` del repositori (<https://github.com/DDS-MCSM/dds-upc-2026/releases/tag/kgcs-cas-1.0.0>) baixa **tres fitxers** a una carpeta nova (per exemple `kgcs-cas`):

- `kgcs-cas.dump` (746 KB)
- `subgraf-cas.cypher` (1,2 MB; només per al pas 1b)
- `SHA256SUMS`

La release porta també `AVIS-FONTS.md`: d'on surten les dades (NVD, MITRE, CISA i FIRST) i amb quins termes.

### 1.2 Verificar

```powershell
cd kgcs-cas
Get-FileHash kgcs-cas.dump -Algorithm SHA256
Get-Content SHA256SUMS
```

**Comprovació:** el hash que dona `Get-FileHash` és idèntic (majúscules/minúscules a part) al de la línia de `kgcs-cas.dump` de `SHA256SUMS`. Si no ho és, torna a baixar-lo.

### 1.3 Preparar la configuració (opció A, Docker)

Crea un fitxer amb la **contrasenya que triïs** (mínim 8 caràcters i no pot ser `neo4j`; usa només lletres, números i guions). Substitueix `<la-teva-contrasenya>` (sense els `<>`). El fitxer evita els problemes de cometes de PowerShell, i **no s'ha de pujar al repositori**.

```powershell
@'
NEO4J_AUTH=neo4j/<la-teva-contrasenya>
NEO4J_PLUGINS=["apoc"]
'@ | Set-Content -Encoding ascii kgcs-cas.env
```

### 1.4 Carregar el dump i arrencar Neo4j (Docker)

Neo4j espera que el fitxer es digui `neo4j.dump`. Des de la carpeta `kgcs-cas`:

```powershell
Copy-Item kgcs-cas.dump neo4j.dump
docker run --rm -v kgcs_cas_data:/data -v "${PWD}:/dumps" neo4j:2026.09.0 neo4j-admin database load neo4j --from-path=/dumps --overwrite-destination=true
```

**Comprovació:** les últimes línies diuen que s'han processat 53 fitxers i no hi ha cap error. Si diu «Downgrade is not supported», no estàs fent servir `neo4j:2026.09.0`.

Ara arrenca Neo4j sobre aquest mateix volum:

```powershell
docker run -d --name kgcs-cas -p 7474:7474 -p 7687:7687 --env-file kgcs-cas.env -v kgcs_cas_data:/data neo4j:2026.09.0
```

**Comprovació:** espera uns 20 segons i obre <http://localhost:7474>. Surt el Neo4j Browser. Connecta amb usuari `neo4j` i la teva contrasenya.

### 1.5 La consulta de prova

Al Neo4j Browser (o a l'eina **Query** de Neo4j Desktop), enganxa i executa això. Si el graf s'ha carregat bé, torna **exactament una fila** amb aquests números: `cve = 2 · cwe = 4 · capec = 55 · tecniques = 7 · d3fend = 29 · plataformes = 1836`.

```cypher
// ---- 0. Prova d'instal·lació -----------------------------------------
// Si el dump s'ha carregat bé, ha de tornar EXACTAMENT una fila amb:
//   cve = 2 · cwe = 4 · capec = 55 · tecniques = 7 · d3fend = 29 · plataformes = 1836
MATCH (v:Vulnerability) WHERE v.cveId IN ['CVE-2021-44228', 'CVE-2017-5645']
WITH collect(v) AS vs
CALL (vs) {
  UNWIND vs AS v MATCH (v)-[:CAUSED_BY]->(w:Weakness)
  RETURN count(DISTINCT w) AS cwe
}
CALL (vs) {
  UNWIND vs AS v MATCH (v)-[:CAUSED_BY]->(:Weakness)-[:DEMONSTRATED_BY]->(a:AttackPattern)
  RETURN count(DISTINCT a) AS capec
}
CALL (vs) {
  UNWIND vs AS v MATCH (v)-[:CAUSED_BY]->(:Weakness)-[:DEMONSTRATED_BY]->(:AttackPattern)-[:IMPLEMENTS]->(t:Technique)
  RETURN count(DISTINCT t) AS tecniques
}
CALL (vs) {
  UNWIND vs AS v MATCH (v)-[:CAUSED_BY]->(:Weakness)-[:DEMONSTRATED_BY]->(:AttackPattern)-[:IMPLEMENTS]->(:Technique)-[:MITIGATED_BY]->(d:DefensiveTechnique)
  RETURN count(DISTINCT d) AS d3fend
}
CALL (vs) {
  UNWIND vs AS v
  MATCH (v {cveId: 'CVE-2021-44228'})-[:HAS_CONFIGURATION]->(:VulnerabilityConfiguration)-[:HAS_NODE]->(:VulnerabilityConfigurationNode)-[:MATCHES_CRITERIA]->(:PlatformConfiguration)-[:MATCHES_PLATFORM]->(p:Platform)
  RETURN count(DISTINCT p) AS plataformes
}
RETURN size(vs) AS cve, cwe, capec, tecniques, d3fend, plataformes;
```

Si els números són uns altres (o la consulta no torna res), el graf no s'ha carregat bé: comprova que has carregat el dump **abans** d'arrencar el servidor i amb el mateix volum (vegeu «Problemes coneguts»).

També hauries de poder comprovar la versió del graf:

```cypher
// ---- 6. Versió del graf (BuildMetadata) --------------------------------
// Apunta-la sempre al lliurable: specVersion 1.2.1, buildTimestamp 2026-11-27
MATCH (b:BuildMetadata)
RETURN b.specVersion AS spec, b.buildTimestamp AS data, b.pipelineCommit AS commit,
       b.sourceSnapshots AS fonts;
```

Ha de dir `specVersion` **1.2.1**, `buildTimestamp` **2026-11-27** i un `pipelineCommit` que comença per `683f42b`: és el commit de `kgcs-pipeline` que va construir el graf, i el pots obrir a GitHub.

### 1.6 Aturar i tornar a engegar el contenidor

El contenidor no s'engega sol quan reinicies l'equip. El graf no es perd: és al volum. Per aturar-lo quan acabis:

```powershell
docker stop kgcs-cas
```

I per tornar-lo a engegar, el dia de la sessió o quan el vulguis fer servir (amb Docker Desktop obert):

```powershell
docker start kgcs-cas
docker ps --filter name=kgcs-cas
```

**Comprovació:** la segona ordre mostra una fila amb `kgcs-cas` i, a la columna `STATUS`, `Up`. Espera uns 20 segons i obre <http://localhost:7474>. No tornis a executar el `docker run` del pas 1.4: el contenidor ja existeix i donaria un error de nom repetit.

Si no arrenca, aquesta ordre mostra per què:

```powershell
docker logs --tail 30 kgcs-cas
```

### 1b. Alternativa: script Cypher (qualsevol versió de Neo4j 5 o posterior)

Si el dump no carrega per la versió, **fes això en lloc del pas 1.4** (després del 1.3). Arrenca Neo4j **buit** (volum nou) i carrega-hi l'script; tarda uns 15 segons:

```powershell
docker run -d --name kgcs-cas -p 7474:7474 -p 7687:7687 --env-file kgcs-cas.env -v kgcs_cas_buit:/data neo4j:2026.09.0
```

**Espera uns 20–30 segons** fins que <http://localhost:7474> respongui (si l'ordre següent diu «Connection refused», encara està arrencant: espera i repeteix-la). Després:

```powershell
docker cp subgraf-cas.cypher kgcs-cas:/var/lib/neo4j/import/subgraf-cas.cypher
docker exec kgcs-cas cypher-shell -u neo4j -p <la-teva-contrasenya> -f /var/lib/neo4j/import/subgraf-cas.cypher
```

Si vols una versió més antiga de Neo4j (per exemple perquè ja la tens instal·lada), canvia `neo4j:2026.09.0` per la teva. L'script només s'ha de carregar en una base **buida**. Després torna a executar la consulta de prova de l'1.5: ha de donar els mateixos números.

## 2. Consultar el graf amb Claude Desktop (MCP, opcional)

Necessites **Claude Desktop** i **`uv`** (`winget install astral-sh.uv` a Windows; `brew install uv` a macOS).

A Claude Desktop: **Settings → Developer → Edit Config**, i afegeix (mescla'l amb el que ja hi hagi):

```json
{
  "mcpServers": {
    "kgcs-cas": {
      "command": "uvx",
      "args": ["mcp-neo4j-cypher@0.6.0", "--transport", "stdio"],
      "env": {
        "NEO4J_URI": "bolt://localhost:7687",
        "NEO4J_USERNAME": "neo4j",
        "NEO4J_PASSWORD": "<la-teva-contrasenya>",
        "NEO4J_DATABASE": "neo4j",
        "NEO4J_READ_ONLY": "true"
      }
    }
  }
}
```

Tanca Claude Desktop del tot (també des de la safata) i obre'l de nou.

**Comprovació:** en una conversa nova, demana «Fes servir el graf i digues quantes plataformes té CVE-2021-44228 per la cadena CVE → HAS_CONFIGURATION → HAS_NODE → MATCHES_CRITERIA → MATCHES_PLATFORM». Ha de respondre **1836**.

Coses que has de saber:

- El servidor només deixa fer consultes de lectura: si l'eina intenta escriure, rebutja la consulta. Va bé.
- **No uses l'eina `get_neo4j_schema`**: falla amb un error de sintaxi amb aquesta combinació de versions (ho hem comprovat). `read_neo4j_cypher` funciona bé. Si el model necessita l'esquema, digues-li el de l'apartat següent.
- A la base de dades local **no cal** posar `USE`: és la base per defecte (`neo4j`).

### L'esquema del subgraf

Quinze etiquetes i catorze tipus de relació. Entre parèntesis, la clau amb què es troba cada node. Es pot comprovar amb `CALL db.labels()` i `CALL db.relationshipTypes()` al Neo4j Browser.

- **Etiquetes:** `Vulnerability` (`cveId`) · `Weakness` (`cweId`) · `AttackPattern` (`capecId`) · `Technique` (`attackId`) · `DefensiveTechnique` (`d3fendId`) · `VulnerabilityConfiguration` (`vcId`) · `VulnerabilityConfigurationNode` (`vcnId`) · `PlatformConfiguration` (`matchCriteriaId`) · `Platform` (`cpeNameId`; el CPE 2.3 és a `cpeUri`) · `Score` (`scoreId`) · `KevEntry` (`cveId`) · `EpssScore` (`epssId`) · `SsvcDecision` (`ssvcId`) · `Reference` (`referenceUrl`) · `BuildMetadata` (un sol node, sense clau).
- **Relacions:**

```text
(:Vulnerability)-[:CAUSED_BY]->(:Weakness)-[:DEMONSTRATED_BY]->(:AttackPattern)
                -[:IMPLEMENTS]->(:Technique)-[:MITIGATED_BY]->(:DefensiveTechnique)
(:Vulnerability)-[:HAS_CONFIGURATION]->(:VulnerabilityConfiguration)-[:HAS_NODE]->(:VulnerabilityConfigurationNode)
                -[:MATCHES_CRITERIA {vulnerable}]->(:PlatformConfiguration)-[:MATCHES_PLATFORM]->(:Platform)
(:Vulnerability)-[:AFFECTS]->(:PlatformConfiguration)
(:Vulnerability)-[:HAS_SCORE]->(:Score)
(:Vulnerability)-[:HAS_KEV_ENTRY]->(:KevEntry)
(:Vulnerability)-[:HAS_EPSS]->(:EpssScore)
(:Vulnerability)-[:HAS_SSVC]->(:SsvcDecision)
(:Vulnerability)-[:REFERENCES]->(:Reference)
```

## 3. Consultar el graf amb el Neo4j Browser

Obre <http://localhost:7474> (amb Neo4j Desktop, l'eina **Query** de la instància). Aquestes són les **cinc consultes de referència** del cas, una per pregunta (les mateixes que fa servir l'exercici 3, a `07-S7/exercici-3/consultes-referencia.cypher`). Copia-les d'una en una.

**Pregunta 1 — Quins CWE té cada CVE?**

```cypher
// ---- 1. Quins CWE té cada CVE? ----------------------------------------
// Log4Shell: CWE-20, CWE-400, CWE-502, CWE-917 · control: CWE-502
MATCH (v:Vulnerability)-[:CAUSED_BY]->(w:Weakness)
RETURN v.cveId AS cve, w.cweId AS cwe, w.name AS nom
ORDER BY cve, cwe;
```

**Pregunta 2 — Quins CAPEC hi arriben?**

```cypher
// ---- 2. Quins CAPEC hi arriben (per CWE)? ------------------------------
// CWE-20: 51 · CWE-400: 3 · CWE-502: 1 · CWE-917: 0 (el forat del cas)
MATCH (v:Vulnerability)-[:CAUSED_BY]->(w:Weakness)
OPTIONAL MATCH (w)-[:DEMONSTRATED_BY]->(a:AttackPattern)
RETURN v.cveId AS cve, w.cweId AS cwe, count(DISTINCT a) AS capec,
       collect(DISTINCT a.capecId)[..5] AS exemples
ORDER BY cve, cwe;
```

**Pregunta 3 — Quines tècniques ATT&CK hi arriben?**

```cypher
// ---- 3. Quines tècniques ATT&CK hi arriben? ----------------------------
// Cadena CWE → CAPEC → Technique. Log4Shell: 7 tècniques en total
// (CWE-20: 6 · CWE-400: 1 · CWE-502: 0 · CWE-917: 0) · control: cap
MATCH (v:Vulnerability)-[:CAUSED_BY]->(w:Weakness)
OPTIONAL MATCH (w)-[:DEMONSTRATED_BY]->(:AttackPattern)-[:IMPLEMENTS]->(t:Technique)
RETURN v.cveId AS cve, w.cweId AS cwe, count(DISTINCT t) AS tecniques,
       collect(DISTINCT t.attackId + ' ' + t.name) AS llista
ORDER BY cve, cwe;
```

**Pregunta 4 — Quines plataformes hi arriben? (cadena de 4 salts)**

```cypher
// ---- 4. Quines plataformes (cadena de 4 salts)? -------------------------
// CVE → HAS_CONFIGURATION → HAS_NODE → MATCHES_CRITERIA → MATCHES_PLATFORM → Platform
// Log4Shell: 1836 · control: 332
MATCH (v:Vulnerability)-[:HAS_CONFIGURATION]->(:VulnerabilityConfiguration)
      -[:HAS_NODE]->(:VulnerabilityConfigurationNode)
      -[:MATCHES_CRITERIA]->(pc:PlatformConfiguration)
      -[:MATCHES_PLATFORM]->(p:Platform)
RETURN v.cveId AS cve, count(DISTINCT p) AS plataformes, count(DISTINCT pc) AS criteris
ORDER BY cve;

// 4b. El camí curt per AFFECTS dona un altre número (no és la mateixa cosa):
// Log4Shell: 1813 (333 criteris) · control: 332. La diferència amb la 4 (1836, 356 criteris)
// és el que cal explicar a l'informe: dues vies, dos recomptes.
MATCH (v:Vulnerability)-[:AFFECTS]->(pc:PlatformConfiguration)-[:MATCHES_PLATFORM]->(p:Platform)
RETURN v.cveId AS cve, count(DISTINCT p) AS plataformes, count(DISTINCT pc) AS criteris
ORDER BY cve;
```

**Pregunta 5 — Quines defenses D3FEND hi arriben?**

```cypher
// ---- 5. Quines defenses D3FEND hi arriben? ----------------------------
// Cadena CWE → CAPEC → Technique → DefensiveTechnique. Log4Shell: 29.
// Control: cap fila. Sense tècnica no hi ha defensa, i la consulta no fa OPTIONAL MATCH:
// un CVE sense cap camí no surt al resultat (no surt amb 0).
MATCH (v:Vulnerability)-[:CAUSED_BY]->(:Weakness)-[:DEMONSTRATED_BY]->(:AttackPattern)
      -[:IMPLEMENTS]->(t:Technique)-[:MITIGATED_BY]->(d:DefensiveTechnique)
RETURN v.cveId AS cve, count(DISTINCT d) AS defenses,
       collect(DISTINCT d.d3fendId + ' ' + d.name)[..5] AS exemples
ORDER BY cve;
```

Dues coses a mirar amb ull crític:

- **CWE-917 surt sense cap CAPEC** (pregunta 2). És un forat real del graf, no un error teu.
- La pregunta 4 dona **dos números segons el camí** (1836 per la cadena de 4 salts, 1813 per `AFFECTS`). No són el mateix: vegeu l'explicació a l'explorer o a la teva solució.

## Sense instal·lar res: l'explorer

Obre `07-S7/acces/explorer-kgcs-cas.html` al navegador (doble clic; no cal internet). Mostra la **versió del graf** a dalt, respon les cinc preguntes per a cada CVE, i permet cercar qualsevol identificador (`CWE-917`, `CAPEC-586`, `T1499`, `log4j`…) i veure'n els veïns per relació. És **el mateix subgraf** que el dump.

Limitacions: només llegeix; no executa Cypher; no serveix per provar consultes pròpies.

## Problemes coneguts

| Símptoma | Causa probable | Què fer |
|---|---|---|
| `docker: command not found` | Docker Desktop no instal·lat, o terminal oberta abans | Instal·la'l; reobre la terminal |
| «error during connect… dockerDesktopLinuxEngine» | Docker Desktop no està en marxa | Obre Docker Desktop i espera que arrenqui |
| `Downgrade is not supported` en carregar | Versió de Neo4j més antiga que la del dump | Usa exactament `neo4j:2026.09.0`; o l'script del pas 1b |
| El Browser entra però la consulta de prova dona 0 files o 0 | El dump no s'ha carregat al volum que arrenca el servidor | Atura (`docker rm -f kgcs-cas`), repeteix l'1.4 amb **el mateix** nom de volum (`kgcs_cas_data`) |
| Port 7474 o 7687 ocupat | Hi ha un altre Neo4j en marxa | Atura'l, o canvia `-p 7475:7474 -p 7688:7687` i usa aquests ports |
| El contenidor es reinicia sol i no arrenca | Contrasenya de menys de 8 caràcters, o igual a `neo4j` | Edita el `.env` amb una contrasenya vàlida; `docker rm -f kgcs-cas` i torna a arrencar-lo |
| No baixa la imatge o el plugin APOC | Proxy o xarxa que ho bloqueja | Prova amb una altra xarxa (mòbil) un moment; o salta a l'explorer |
| `get_neo4j_schema` falla al MCP | Incompatibilitat coneguda | No l'usis (vegeu el pas 2) |
| El dia de la sessió <http://localhost:7474> no respon | El contenidor està aturat (no s'engega sol en reiniciar l'equip) | Obre Docker Desktop i executa `docker start kgcs-cas` (pas 1.6) |
| `docker run` diu que el nom `kgcs-cas` ja està en ús | El contenidor ja existeix d'un intent anterior | Si només el vols engegar: `docker start kgcs-cas`. Si el vols refer: `docker rm -f kgcs-cas` i repeteix el pas |
| Vull començar de zero | — | `docker rm -f kgcs-cas` i `docker volume rm kgcs_cas_data` |
| A Neo4j Desktop la instància no arrenca, o s'atura la que tenia | Només hi pot haver una instància en marxa, i comparteix el port 7687 amb el contenidor de Docker | Atura l'altra instància o el contenidor (`docker stop kgcs-cas`) i torna-la a engegar |

## El graf complet (opcional)

No el necessites per a cap exercici, i fer-lo servir no compta per a la nota (l'exercici 3 de la S7 es fa sobre el subgraf i es puntua com diu el seu enunciat). Si el vols mirar sencer:

- **On és:** a la release [`dataset-v1.2.1`](https://github.com/Ariadna-KGCS/kgcs-pipeline/releases/tag/dataset-v1.2.1) d'`Ariadna-KGCS/kgcs-pipeline`, fitxer `kgcs-2026-11-27.dump` (971.902.492 bytes; el SHA-256 és a la release). L'evidència del build és a [`docs/fresh-load/runs/2026-11-27-kgcs-2026-11-27`](https://github.com/Ariadna-KGCS/kgcs-pipeline/tree/main/docs/fresh-load/runs/2026-11-27-kgcs-2026-11-27).
- **Què demana carregar-lo:** Neo4j **Enterprise** 2026.09.0 o més nou. El dump té el format de bloc, que Neo4j Community no llegeix: no el podràs carregar al contenidor d'aquesta guia. Enterprise té la seva llicència, i l'has d'acceptar tu: llegeix-ne les condicions abans. És un graf de 7,2 milions de nodes i 43,4 milions de relacions; el disc i la memòria que demana no els hem mesurat per a aquesta guia.
- **Què hi trobaràs:** el mateix `BuildMetadata` que al subgraf. La consulta de prova del pas 1.5, amb `USE` davant, hi dona els mateixos números; les consultes de referència 1–5, a més, s'han de filtrar pels dos CVE.
- **D'on surt el subgraf:** `07-S7/acces/eina/extreu_subgraf.py` el talla d'aquest graf a partir d'una llista de CVE, només llegint (cal Python i `pip install neo4j`). Amb les llavors `CVE-2021-44228` i `CVE-2017-5645` dona, byte a byte, el `subgraf-cas.cypher` de la release.

## Què **no** és això

- No és el graf complet: només té els dos CVE del cas i el que hi arriba.
- No té l'esquema de rols ni usuaris del servidor del docent: és una instal·lació teva, d'ús personal.
- La contrasenya que has triat és **teva**; no la comparteixis ni la pugis al repositori.
