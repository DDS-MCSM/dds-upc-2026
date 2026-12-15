// =====================================================================
// Consultes de referència del cas (S7 · exercici 3)
// Graf: subgraf del cas extret del graf KGCS publicat, dataset-v1.2.1
//       (BuildMetadata 2026-11-27, spec 1.2.1)
// Casos: CVE-2021-44228 (Log4Shell) i CVE-2017-5645 (control)
// Claus: Vulnerability.cveId · Weakness.cweId · AttackPattern.capecId · Technique.attackId
//        DefensiveTechnique.d3fendId
// Es poden copiar d'una en una al Neo4j Browser (cada una acaba amb «;»)
// o enganxar al MCP mcp-neo4j-cypher (sense el «;» final).
// Al graf complet (el dump públic de dataset-v1.2.1) cal posar «USE `<nom de la base>`»
// davant de cada consulta i filtrar pels dos CVE (WHERE v.cveId IN [...]);
// al subgraf local (base per defecte «neo4j») no cal.
// =====================================================================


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


// ---- 1. Quins CWE té cada CVE? ----------------------------------------
// Log4Shell: CWE-20, CWE-400, CWE-502, CWE-917 · control: CWE-502
MATCH (v:Vulnerability)-[:CAUSED_BY]->(w:Weakness)
RETURN v.cveId AS cve, w.cweId AS cwe, w.name AS nom
ORDER BY cve, cwe;


// ---- 2. Quins CAPEC hi arriben (per CWE)? ------------------------------
// CWE-20: 51 · CWE-400: 3 · CWE-502: 1 · CWE-917: 0 (el forat del cas)
MATCH (v:Vulnerability)-[:CAUSED_BY]->(w:Weakness)
OPTIONAL MATCH (w)-[:DEMONSTRATED_BY]->(a:AttackPattern)
RETURN v.cveId AS cve, w.cweId AS cwe, count(DISTINCT a) AS capec,
       collect(DISTINCT a.capecId)[..5] AS exemples
ORDER BY cve, cwe;


// ---- 3. Quines tècniques ATT&CK hi arriben? ----------------------------
// Cadena CWE → CAPEC → Technique. Log4Shell: 7 tècniques en total
// (CWE-20: 6 · CWE-400: 1 · CWE-502: 0 · CWE-917: 0) · control: cap
MATCH (v:Vulnerability)-[:CAUSED_BY]->(w:Weakness)
OPTIONAL MATCH (w)-[:DEMONSTRATED_BY]->(:AttackPattern)-[:IMPLEMENTS]->(t:Technique)
RETURN v.cveId AS cve, w.cweId AS cwe, count(DISTINCT t) AS tecniques,
       collect(DISTINCT t.attackId + ' ' + t.name) AS llista
ORDER BY cve, cwe;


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


// ---- 5. Quines defenses D3FEND hi arriben? ----------------------------
// Cadena CWE → CAPEC → Technique → DefensiveTechnique. Log4Shell: 29.
// Control: cap fila. Sense tècnica no hi ha defensa, i la consulta no fa OPTIONAL MATCH:
// un CVE sense cap camí no surt al resultat (no surt amb 0).
MATCH (v:Vulnerability)-[:CAUSED_BY]->(:Weakness)-[:DEMONSTRATED_BY]->(:AttackPattern)
      -[:IMPLEMENTS]->(t:Technique)-[:MITIGATED_BY]->(d:DefensiveTechnique)
RETURN v.cveId AS cve, count(DISTINCT d) AS defenses,
       collect(DISTINCT d.d3fendId + ' ' + d.name)[..5] AS exemples
ORDER BY cve;


// ---- 6. Versió del graf (BuildMetadata) --------------------------------
// Apunta-la sempre al lliurable: specVersion 1.2.1, buildTimestamp 2026-11-27
MATCH (b:BuildMetadata)
RETURN b.specVersion AS spec, b.buildTimestamp AS data, b.pipelineCommit AS commit,
       b.sourceSnapshots AS fonts;
