# Who's Building the Agentic Web? A Knowledge Graph from News Articles
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![spaCy](https://img.shields.io/badge/spaCy-09A3D5?logo=spacy&logoColor=white)
![NLP](https://img.shields.io/badge/NLP-555555?style=flat-square)

A pipeline that turns about 47,000 news articles about AI into a knowledge graph of who builds what and who works with whom, and tracks how coverage changes over time.

Course project, Computational Language Technologies (HSLU), Agentic Web track.

![Knowledge graph of AI companies, models and tools](docs/knowledge_graph.png)

*The main cluster of the graph (81 entities). Node size shows the number of connections; color shows the entity type.* An interactive version is in [`docs/knowledge_graph.html`](docs/knowledge_graph.html). GitHub does not display HTML files, so download it and open it in a browser. Hover over a line to read the sentence that supports the relationship.

## Results
- **Data:** [AI Media Dataset](https://www.kaggle.com/datasets/jannalipenkova/ai-media-dataset) (Kaggle), 47,751 articles from Sept 2024 to Aug 2026. After near-duplicate removal, 46,927 representative articles remain, and 11,941 of them are about the Agentic Web.
- **Entities:** 177,030 entity mentions were found and linked to 149 entities (companies, models, tools, platforms, protocols, agents and agent frameworks).
- **Relationships:** 2,329 candidate relationships were extracted with rules, and 399 verified ones form the graph (for example OFFERS, PARTNERS_WITH, ANNOUNCED, DEVELOPS, ACQUIRED). Every relationship keeps the sentence it came from as evidence.
- **Best-connected entities:** OpenAI (24 connections), Google (21), NVIDIA (20), Microsoft (15), Google Cloud (14) and Anthropic (14).
- **Over time:** the notebook also covers monthly trends of entities, sentiment (VADER) and topics (NMF).

## Pipeline
1. **Clean** the articles and remove near-duplicates (TF-IDF + nearest neighbours).
2. **Split** the articles into sentences.
3. **Find entities** with a rule-based spaCy matcher and link name variants to one entity.
4. **Extract relationships** with simple rules and keep the evidence sentence.
5. **Build the graph** with NetworkX and rank entities by connections.
6. **Evaluate** the extracted relationships (precision check by hand and a rough recall check).
7. **Analyze** trends, sentiment and topics over time.

## Files
| File | What it is |
|---|---|
| `notebooks/agentic_web_knowledge_graph.ipynb` | The full pipeline, from raw articles to the graph |
| `notebooks/agentic_web_knowledge_graph.gml` | The saved graph (NetworkX/GML format) |
| `notebooks/entity_catalogue.json`, `notebooks/schema.json` | The entities and the schema used |
| `make_graph_image.py` | Draws `docs/knowledge_graph.png` and `docs/knowledge_graph.html` from the saved graph |
| `docs/` | The graph picture and the interactive version |

## Run it
The data is not included in this repo. The notebook downloads it from Kaggle with `kagglehub`.

**Locally:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
jupyter lab notebooks/agentic_web_knowledge_graph.ipynb
```

**In Google Colab:** upload the notebook and run the cells from top to bottom.

The full run on all articles takes a while (the near-duplicate and entity steps are the slowest).

To redraw the graph pictures from the saved graph, run `python make_graph_image.py` from the repo root.

## Tools
Python, pandas, scikit-learn, spaCy, NetworkX, pyvis, VADER, matplotlib
