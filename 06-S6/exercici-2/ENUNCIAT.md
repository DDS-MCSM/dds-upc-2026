# Exercici 2: cpe-ops sobre el teu inventari

**Sessió 6 · Individual · 30 min a classe (20:35–21:05) i la resta a casa**
**Lliurable:** `exercici-2.md` al teu repo, amb un `commit`. **Límit: diumenge 20/12, 23:59.** L'avís va pel missatger del campus, amb l'assumpte `[DDS] S6-E2 Nom Cognom` i l'enllaç al commit.

## El problema

> Donat el títol brut d'un programa del teu inventari, retorna el CPE correcte.

Ja el coneixes: en casar l'inventari amb el diccionari de CPE, gairebé cap parell de vendor i producte casava. Després vas veure com s'hi equivoca un model sol. Ara fas servir un sistema que combina el diccionari, un model local i un validador: **el model proposa, el codi valida**.

## Abans de començar

Has de tenir fets els passos 1 a 4 del README de [`cpe-ops-lab`](https://github.com/DDS-MCSM/cpe-ops-lab): l'eina instal·lada (`cpeops --version` respon `cpeops 0.3.0`), el diccionari baixat i LM Studio amb el servidor local engegat.

**Regla: l'inventari no surt del portàtil.** És un perfil de la teva màquina i de tu. Tot el que genera l'eina va a la carpeta `out\`, que no es versiona. Al lliurable hi van recomptes i tres casos triats, mai la llista de títols ni cap fitxer de `out\`.

## Passos

1. **Carpeta de dades i inventari.** Des de la carpeta de `cpe-ops-lab`:

   ```powershell
   New-Item -ItemType Directory -Force out\meu\data
   Copy-Item -Recurse out\prova\data\cache out\meu\data\cache
   cpeops inventory --output out\meu\inventari.csv
   ```

   Apunta quants títols ha trobat.

2. **L0 sobre tot l'inventari** (només el diccionari, cap crida al model):

   ```powershell
   cpeops --data out\meu batch --input out\meu\inventari.csv --origin meu --stage l0 --identity <el-teu-nom>
   ```

   Apunta quants títols queden en cada estat (ho diu l'última línia de la sortida).

3. **L2 sobre 20 títols** (amb el model):

   ```powershell
   cpeops --data out\meu batch --input out\meu\inventari.csv --origin meu --stage l2 --identity <el-teu-nom> --limit 20
   ```

   Apunta els estats (`RESOLVED`, `UNVERIFIED`, `UNRESOLVED`), el model que has fet servir i quant ha trigat. En un portàtil sense GPU pot trigar força; si s'interromp, torna a executar la mateixa ordre i continua on era.

4. **Mira el resultat** al portal web (`cpeops --data out\meu web --identity <el-teu-nom>`, a `http://127.0.0.1:8766/today`; al selector d'etapa deixa `l2`) o exporta'l i obre'l amb R o amb un full de càlcul:

   ```powershell
   cpeops --data out\meu export --results out\meu\results.csv
   ```

   És normal que pocs títols quedin `RESOLVED`: en aquesta edició la cerca està desactivada i el sistema només dona per bo el que el diccionari confirma. Un `UNVERIFIED` no és un error de l'eina; és una proposta que has de jutjar tu.

5. **Veredicte a mà de 10 d'aquests 20 títols.** Per a cadascun decideix: **correcte**, **incorrecte** o **no és programari** (un controlador, una actualització, un paquet d'idioma). Comprova-ho al diccionari oficial de NVD (<https://nvd.nist.gov/products/cpe/search>) i apunta només el recompte.

6. **Tres casos comentats**, amb el títol i el que ha tornat l'eina: un que encerta, un que proposa malament i un que no és programari. Tria programes corrents (un navegador, un editor) que no identifiquin la teva màquina.

7. **Una frase:** què ha evitat el validador o el diccionari que el model sol hauria deixat passar?

## Què has de lliurar

Un fitxer `exercici-2.md` amb:

| Apartat | Contingut |
|---|---|
| Entorn | Model i si el portàtil té GPU |
| Recomptes | Títols de l'inventari · estats després de L0 · estats dels 20 títols després de L2 · temps de L2 |
| Veredicte | De 10 títols: quants de correctes, d'incorrectes i de «no és programari» |
| Tres casos | Títol, resultat de l'eina, el teu veredicte i per què |
| Una frase | Què ha evitat el sistema |
| Com ho he fet | Què has fet servir (IA inclosa) i una cosa que funciona i encara no entens |

## Si alguna cosa falla

| Símptoma | Què fer |
|---|---|
| `cpeops inventory` falla o torna zero títols | Pla B: exporta des de R el data frame net de l'exercici de l'inventari amb una sola columna `title` (per exemple `paste(vendor, product, version)`), amb `write.csv(..., row.names = FALSE, fileEncoding = "UTF-8")`, dins de `out\meu\`, i passa aquest fitxer a `--input` |
| `batch: zero records processed` | Falta el diccionari a `out\meu\data\cache`. Ho confirma `cpeops --data out\meu jobs` |
| L2 falla o és molt lent | LM Studio no té el servidor engegat, o el `model:` de `config\providers.yml` no és el que tens carregat |
| No aconsegueixes que funcioni | Lliura igualment: digues fins on has arribat, quin error surt i què has provat. També compta |

## Com es valora

| Criteri | Pes |
|---|---|
| L'eina ha funcionat sobre l'inventari propi i els recomptes hi són | 30 % |
| Veredicte a mà de 10 títols, comprovat contra el diccionari | 30 % |
| Tres casos comentats amb criteri | 25 % |
| Privadesa (cap fitxer de `out\`, cap llista de títols) i «Com ho he fet» | 15 % |

Es pot fer servir IA. El que compta és que entenguis el que lliures i que hagis comprovat el que afirmes.
