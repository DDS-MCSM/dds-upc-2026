# Eina d'extracció del subgraf

`extreu_subgraf.py` talla un subgraf del graf KGCS a partir d'una llista de CVE i l'escriu com a script Cypher autònom, que es pot carregar en un Neo4j Community buit. És l'eina amb què s'ha fet el `subgraf-cas.cypher` de la release `kgcs-cas-1.0.0`.

**No la necessites per a cap exercici.** Serveix per veure d'on surt el subgraf i per tallar-ne un altre si tens el graf complet carregat (vegeu «El graf complet (opcional)» a la guia d'accés).

## Què fa

Des de cada CVE llavor segueix aquests camins, i només en copia les relacions que hi són:

1. un salt des del CVE: `CAUSED_BY`, `HAS_SCORE`, `HAS_EPSS`, `HAS_KEV_ENTRY`, `HAS_SSVC`, `REFERENCES`, `AFFECTS`, `HAS_CONFIGURATION`;
2. l'arbre de configuració sencer: `HAS_CONFIGURATION` → `HAS_NODE` → `MATCHES_CRITERIA`, també on els criteris no arriben a cap plataforma, i d'aquí `MATCHES_PLATFORM`;
3. les plataformes pel camí curt: `AFFECTS` → `MATCHES_PLATFORM`;
4. la cadena d'atac: `CAUSED_BY` → `DEMONSTRATED_BY` → `IMPLEMENTS` → `MITIGATED_BY`.

Hi afegeix el node `BuildMetadata`, que diu de quin build surt el subgraf. Només llegeix (sessió de lectura) i no necessita APOC. La sortida té un ordre fix: dues execucions sobre la mateixa base donen els mateixos bytes.

## Ús

```powershell
pip install neo4j
python extreu_subgraf.py --database <nom-de-la-base> --seeds CVE-2021-44228,CVE-2017-5645 --out subgraf.cypher
```

- `--seeds-file llavors.txt`: un CVE per línia (`#` per a comentaris), en lloc de `--seeds`.
- `--uri` (per defecte `bolt://127.0.0.1:7687`) i `--user` (per defecte `neo4j`).
- La contrasenya: `--password-file`, la variable d'entorn `NEO4J_PASSWORD` o, si no hi ha cap de les dues, la demana.

Per carregar el resultat en una base buida: `cypher-shell -f subgraf.cypher`, o enganxar-lo al Neo4j Browser.

## Proves

```powershell
python -m unittest test_extreu_subgraf.py -v
```

No necessiten Neo4j: comproven la serialització (ordre fix, anada i tornada, escapament, dates, lots i errors) i que el tall segueix els camins de dalt.

## Les dades

El subgraf porta dades de NVD, MITRE, CISA i FIRST, amb els termes de cada font. Vegeu `AVIS-FONTS.md` a la release i el [`DATASET-NOTICE.md`](https://github.com/Ariadna-KGCS/kgcs-pipeline/blob/dataset-v1.2.1/DATASET-NOTICE.md) de `kgcs-pipeline`.
