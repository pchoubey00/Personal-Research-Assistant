# Personal Research Agent
This project is a lightweight research agent that takes a topic as input, searches the web for relevant information, and generates a structured research summary using a locally hosted LLM(Ollama). The system combines external data retrieval using a search engine (DuckDuckGo) with local model reasoning to produce grounded summaries and organized outputs.

---

## Overview

The agent performs a simple multi-step workflow:
1. Takes a user-provided topic
2. Searches the web for relevant sources
3. Filters relevant results across various domains
4. Uses a local LLM (via Ollama) to synthesize the findings into a neat summary
5. Saves outputs into a structured folder for that topic
6. Each run produces a self-contained "research workspace"  in the folder output that can be revisited later.
---

## Features
1. Web search using DuckDuckGo
2. Domain-aware filtering to avoid low-quality sources
3. Query refinement to improve search relevance
4. Local LLM summarization using Ollama
5. Automatic folder creation for each new topic for clean perusal
6. Structured output files for easy reuse and reading. 

---

## Example Output

Running:

```
bash
python research_agent.py "Othello"
```
Where it says Othello, put in whatever you want to research. 
Creates:
output/othello/
├── summary.md
└── sources.json

- summary.md: structured research summary
- sources.json: list of retrieved sources with titles, URLs, and snippets. 







