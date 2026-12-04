# INBYTE Café · Systems Analysis and Design (CCS338)

Course project: the analysis of the INBYTE Café cashier and café management system, following the CCS338 tutorials (2 to 6).

Open `index.html` in a browser. Every page works offline (no internet, no CDN).

| Page | Content | Tutorial |
| --- | --- | --- |
| `01-requirements.html` | System description, stakeholders, functional and non-functional requirements (SRS) | 1–2 |
| `02-use-case-diagram.html` | Actors, use case list, four use case diagrams | 2 |
| `03-use-case-descriptions.html` | All 34 use cases with the seven fields | 2 |
| `04-class-diagram.html` | Finding the domain classes, domain model class diagram (3 parts) | 3 |
| `05-activity-diagrams.html` | Activity diagrams with swimlanes for 4 main use cases | 4 |
| `06-data-flow-diagrams.html` | Context diagram, Diagram 0, child diagram of process 1, balancing | 5 |
| `07-sequence-diagrams.html` | System sequence diagrams, sequence diagrams with objects, collaboration diagram | 6 |

## Editing

The pages are generated. The text lives in `generator/data.py` (requirements and use cases), the diagrams in
`generator/d_*.py`. After a change, run:

```bash
python3 generator/build.py
```
