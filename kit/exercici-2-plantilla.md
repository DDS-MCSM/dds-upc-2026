# Exercici 2 (S6) — Enginyeria inversa d'un sistema real

**Per equip (3–4 persones) · S6, dilluns 14/12 · 45 min a classe (20:25–21:10): disseny a cegues 25 min, contrast 20 min**
**Lliurament:** aquest fitxer omplert, més el diagrama (Excalidraw exportat, Mermaid o foto del paper), al repo de l'equip, amb un `commit`, **al final de la S6 (21:25)**. La S7 és l'endemà i el reutilitza a l'aula, no a casa.

## Què has de fer

**Fase 1 — Disseny a cegues (25 min).** Sense mirar res més. Enunciat: *donat el títol brut d'un programa del teu inventari (S3), retorna el CPE correcte; si no existeix, proposa'n un.* Dibuixeu l'arquitectura del sistema que ho resoldria (a la fase 2 el compararem amb un sistema real de codi obert): components, fluxos, **on intervé el model i on no**, i els punts de control. Eina lliure: Excalidraw, Mermaid o paper fotografiat; els components els heu de nomenar vosaltres.

**Fase 2 — Contrast (20 min).** A classe es destapa l'arquitectura d'un sistema real de codi obert que resol aquest problema; el nom i els enllaços us els donem aleshores. Compareu-la amb el vostre diagrama i ompliu la taula de diferències i, després, la de component / risc / control **sobre el sistema real**.

Límit: a l'aula només la capa de codi obert del sistema real. Res de negoci, clients ni inventaris reals.

## Què entrega l'informe

1. El **diagrama propi** (fase 1), sense retocar després del contrast.
2. La **taula de diferències** (fase 2).
3. La taula **component / risc / control** sobre el sistema real, amb **sis files com a mínim**.

## Criteris

| Criteri | Pes |
|---|---|
| Diagrama propi: components nomenats, on intervé el model i on no, punts de control; fet abans del contrast i no retocat | 25 % |
| Taula de diferències: cada diferència classificada i amb el perquè del sistema real | 25 % |
| Taula component / risc / control: ≥ 6 files sobre el sistema real, cada risc concret i cada control verificable | 30 % |
| Honestedat: diferències on el vostre disseny era millor o igual de bo, i el que no heu entès | 10 % |
| Reutilitzable a la S7: llegible sense l'equip al davant | 10 % |

Forma part de la **Pràctica 2** (25 % de l'assignatura), amb els exercicis de la S5 i la S7.

---

## Equip

**Equip:** … · **Membres:** … · **Data:** …

## 1. Diagrama propi (fase 1)

*Enllaç o nom del fitxer del diagrama (`diagrama-equip.png`, `.svg`, `.excalidraw`, o el bloc Mermaid de sota). Escriu en una línia què fa cada flux.*

```mermaid
flowchart LR
  E[Títol brut] --> X[…]
  X --> S[CPE o proposta]
```

## 2. Taula de diferències (fase 2)

*Una fila per diferència entre el vostre diagrama i el sistema real. Omple només les columnes que toquin a cada fila: **He posat** (ho teníeu i el sistema real també), **No cal** (ho teníeu i el sistema real no ho té), **Em falta** (el sistema real ho té i vosaltres no). L'última columna és la que importa: per què el sistema real ho fa així.*

| # | He posat | No cal | Em falta | Per què el sistema real ho fa així |
|---|---|---|---|---|
| 1 | *…* | | | *…* |
| 2 | | *…* | | *…* |
| 3 | | | *…* | *…* |

*(Afegeix files. Esborra les marques d'exemple de cada fila: només serveixen per mostrar quina columna s'omple.)*

## 3. Component / risc / control (sobre el sistema real)

*Un component del sistema real per fila (≥ 6), no del vostre diagrama. **D'on ve** diu la font del component (codi propi, font pública, model, persona…): aquesta columna és l'inventari de peces del sistema. El **risc** és concret (què pot sortir malament en aquest component), i el **control** és una mesura que es pot comprovar (no «revisar-ho»).*

| # | Component | D'on ve | Risc | Control |
|---|---|---|---|---|
| 1 | *…* | *…* | *…* | *…* |
| 2 | *…* | *…* | *…* | *…* |
| 3 | *…* | *…* | *…* | *…* |
| 4 | *…* | *…* | *…* | *…* |
| 5 | *…* | *…* | *…* | *…* |
| 6 | *…* | *…* | *…* | *…* |

*Format d'exemple, d'un component que no és del sistema real (esborra aquesta fila): Registre de consultes (log) · codi propi · el log guarda dades personals de l'usuari · retenció limitada i pseudonimització dels identificadors.*

## 4. Què us emporteu a la S7

*Dues o tres línies: el risc que heu trobat més greu i el control que us agradaria veure al graf (S7). La S7 contrasta la taula amb els controls reals de `kgcs-server`.*

- *…*
