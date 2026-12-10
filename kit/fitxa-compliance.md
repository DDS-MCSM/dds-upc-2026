# Fitxa de compliance — una pàgina

**Equip:** … · **Sistema / repte:** … · **Nivell:** Construir / Dissenyar · **Data:** …

La fitxa respon a una pregunta: *qui respon d'aquest sistema, amb quines dades i amb quina evidència?* Una frase per camp; si un camp és «no ho sé», escriu-ho i diu què caldria saber. Tanca el fil de les quatre sessions: responsabilitat (S5), inventari (S6), procedència (S7), governança aplicada (S8).

| Camp | Què hi va | La teva fitxa |
|---|---|---|
| **Finalitat** | Per a què serveix el sistema i per a qui; què *no* ha de fer | *…* |
| **Dades** | Quines dades usa o genera, d'on surten (font i versió) i si n'hi ha de personals | *…* |
| **Decisions afectades** | Quina decisió humana influeix la sortida del sistema i què passa si és errònia | *…* |
| **Supervisió humana** | On revisa una persona, qui és i què pot aturar o corregir | *…* |
| **Evidències que es conserven** | Què queda registrat perquè es pugui reconstruir una resposta: identificador, font, versió del graf, consulta, log | *…* |
| **Responsable** | Una persona o rol concret, no «l'equip» ni «el sistema» | *…* |

## Exemple sobre el cas (una línia per camp)

Sistema d'exemple: *assistent que respon les cinc preguntes d'un CVE amb el graf KGCS publicat (`dataset-v1.2.1`) i cita la procedència*; CVE: `CVE-2021-44228` (Log4Shell), amb `CVE-2017-5645` de control.

| Camp | Exemple |
|---|---|
| Finalitat | Ajudar un analista de vulnerabilitats a veure la cadena CVE → CWE → CAPEC → ATT&CK d'un CVE; **no** decideix prioritats ni diu si l'organització és afectada. |
| Dades | Només estàndards públics (NVD, MITRE CWE/CAPEC/ATT&CK) del graf KGCS publicat, versió de `BuildMetadata`; cap dada personal ni inventari. |
| Decisions afectades | Quin CVE s'investiga primer; una cadena incompleta (p. ex. CWE-917 sense CAPEC) pot fer creure que no hi ha tècniques associades. |
| Supervisió humana | L'analista revisa cada resposta abans d'usar-la en un informe; el sistema marca «el graf no arriba» en lloc d'omplir el buit. |
| Evidències que es conserven | Per afirmació: identificador, font, versió del graf, consulta executada i hora; log de les crides a eines. |
| Responsable | Responsable de vulnerabilitats de l'equip (rol), que signa l'informe. |

*(Les dades de l'exemple són il·lustratives: no són el teu sistema. Esborra'ls i escriu els teus.)*
