# Rúbrica — sis criteris, 0–3

Una sola rúbrica per a la Part 2 (S5–S8). Es fa servir al lliurable del hackathon (S8) i, amb els criteris que toquen, als exercicis 1–3. Font: «Dos nivells, una rúbrica» de la fitxa S8.

**Escala per criteri:** 0 · 1 · 2 · 3. Els descriptors de 0 i de 3 són els de la fitxa. L'1 i el 2 són punts intermedis: **1** = la intenció és visible però incompleta o genèrica; **2** = complet però amb una mancança concreta (el retorn ha de dir quina). Puntuació màxima: 18 (6 × 3).

**Dos nivells.** *Construir*: prototip funcional (R o Python a elecció). *Dissenyar*: arquitectura completa + pla de validació amb quatre casos + fitxa de risc i controls, sense codi i amb la mateixa exigència de raonament. La rúbrica és la mateixa; el que canvia és l'evidència.

| # | Criteri | 0 | 3 | Evidència que ho demostra (secció de `plantilla-lliurable.Rmd`) |
|---|---|---|---|---|
| 1 | **Problema delimitat** | «un assistent de seguretat» | usuari, tasca, entrada, sortida, límits | §1: els cinc camps omplerts amb un cas d'ús concret (qui pregunta, què, amb quina entrada, què rep, què queda fora). *Construir i Dissenyar: igual.* |
| 2 | **Arquitectura justificada** | catàleg de peces | cada peça respon a una limitació concreta | §2: diagrama Mermaid + taula «peça → limitació que resol» (les limitacions són les de la taula d'errors de l'exercici 1 i de la comparació de l'exercici 2). Cap peça sense limitació. |
| 3 | **Grounding i procedència** | el model respon sol | cada afirmació porta identificador, font, versió del graf | §3 i §4: *Construir* — l'exemple d'execució mostra, per afirmació, identificador + font + versió del graf (`BuildMetadata`). *Dissenyar* — el format de resposta dissenyat porta aquests camps i diu d'on surt cadascun. |
| 4 | **Validació amb casos negatius** | només el cas d'èxit | els 4 casos, amb resultat esperat i obtingut | §5: taula amb els quatre casos (èxit, dades incompletes, cas ambigu, resposta incorrecta). *Construir* — esperat i **obtingut** (executat). *Dissenyar* — esperat i **com es mesuraria**; l'obtingut és una predicció marcada com a tal. |
| 5 | **Riscos i controls** | genèrics | ≥ 3 riscos del propi sistema amb control i responsable | §6 (i la fitxa compliance de §7): tres o més riscos del sistema de l'equip —no de «la IA» en general—, cadascun amb un control concret i una persona o rol responsable. |
| 6 | **Limitacions honestes** | cap | què no fa, on falla, què caldria | §8: què no fa el sistema, on falla (amb un cas de §5 o de l'exercici 1 que ho mostri) i què caldria per arreglar-ho. |

## On es treballa cada criteri a S5–S8

Orientatiu; els exercicis no s'avaluen amb els sis criteris, només amb els que toquen.

| Sessió | Exercici | Criteris que toca |
|---|---|---|
| S5 | 1 — Interroga el model | 4 (casos negatius: es busquen els errors), 6 (limitacions del model) |
| S6 | 2 — Enginyeria inversa d'un sistema real | 2 (arquitectura justificada), 5 (riscos i controls) |
| S7 | 3 — Amb i sense grounding | 3 (grounding i procedència), 6 (on el graf no respon) |
| S8 | Hackathon | els sis |

## Com s'usa

- **Retorn per equip:** una còpia d'aquesta taula amb la puntuació de 0 a 3 per criteri i una frase d'evidència (la secció del lliurable on es veu). El full de retorn en parteix.
- **Un criteri sense evidència a la secció que toca és un 0**, encara que el raonament sigui a una altra secció o s'hagi dit a l'aula.
- Pot formar part d'una pràctica si l'avaluació ho preveu: el pes dins l'avaluació s'anunciarà a classe. Aquí no es fixa cap pes entre criteris.
