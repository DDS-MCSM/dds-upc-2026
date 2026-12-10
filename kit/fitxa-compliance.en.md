# Compliance sheet: one page

**Team:** … · **System / challenge:** … · **Level:** Construir (build) / Dissenyar (design) · **Date:** …

The sheet answers one question: *who answers for this system, with which data and with which evidence?* One sentence per field; if a field is “I don't know”, write that and say what would need to be known. It closes the thread of the four sessions: accountability (S5), inventory (S6), provenance (S7), applied governance (S8).

| Field | What goes in it | Your sheet |
|---|---|---|
| **Purpose** | What the system is for and for whom; what it must *not* do | *…* |
| **Data** | Which data it uses or generates, where it comes from (source and version) and whether any is personal | *…* |
| **Decisions affected** | Which human decision the system's output influences and what happens if it is wrong | *…* |
| **Human oversight** | Where a person reviews, who that is and what they can stop or correct | *…* |
| **Evidence kept** | What is recorded so that an answer can be reconstructed: identifier, source, graph version, query, log | *…* |
| **Responsible** | One specific person or role, not “the team” or “the system” | *…* |

## Example on the case (one line per field)

Example system: *assistant that answers the five questions about a CVE with the published KGCS graph (`dataset-v1.2.1`) and cites the provenance*; CVE: `CVE-2021-44228` (Log4Shell), with `CVE-2017-5645` as the control.

| Field | Example |
|---|---|
| Purpose | Help a vulnerability analyst see the CVE → CWE → CAPEC → ATT&CK chain of a CVE; it does **not** decide priorities or say whether the organisation is affected. |
| Data | Only public standards (NVD, MITRE CWE/CAPEC/ATT&CK) from the published KGCS graph, `BuildMetadata` version; no personal data or inventory. |
| Decisions affected | Which CVE gets investigated first; an incomplete chain (e.g. CWE-917 without CAPEC) can make people believe there are no associated techniques. |
| Human oversight | The analyst reviews every answer before using it in a report; the system flags “the graph does not reach” instead of filling the gap. |
| Evidence kept | Per claim: identifier, source, graph version, query run and time; log of the tool calls. |
| Responsible | The team's vulnerability lead (a role), who signs the report. |

*(The example data is illustrative: it is not your system. Delete it and write your own.)*
