# Auto Research Agent 🔬

> A multi-agent AI research pipeline that searches, reads, writes, and critiques — turning any topic into a polished, sourced report.

## Overview

Auto Research Agent chains four specialized agents built with LangChain and Mistral AI to take a single research topic and produce a structured, professional report:

1. **Search Agent** – queries the web (via Tavily) for recent, reliable sources.
2. **Reader Agent** – picks the most relevant result and scrapes it for deeper context.
3. **Writer Chain** – synthesizes the research into a structured report (Introduction, Key Findings, Conclusion, Sources).
4. **Critic Chain** – reviews the report, scores it, and suggests improvements.

A Streamlit interface visualizes the pipeline running stage-by-stage in real time and lets you download the final report as Markdown.

## Tech Stack

- **Streamlit** – UI
- **LangChain** + **langchain-mistralai** – agent orchestration
- **Mistral AI** (`open-mistral-7b`) – LLM backend
- **Tavily** – web search API
- **BeautifulSoup4** + **Requests** – web scraping

## Project Structure

```
.
├── app.py            # Streamlit UI & pipeline trigger
├── pipeline.py        # Orchestrates the 4-agent pipeline
├── agents.py          # Agent & chain definitions
├── tools.py           # Web search & scraping tools
├── requirements.txt
└── .env               # API keys (not committed)
```

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/<your-username>/auto-research-agent.git
cd auto-research-agent
```

**2. Create a virtual environment & install dependencies**
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**3. Add your API keys**

Create a `.env` file in the project root:
```
TAVILY_API_KEY=your_tavily_key
MISTRAL_API_KEY=your_mistral_key
```

**4. Run the app**
```bash
streamlit run app.py
```

## How It Works

Enter a topic, and the Search Agent gathers sources, the Reader Agent scrapes the most relevant page, the Writer Chain drafts a structured report, and the Critic Chain scores and reviews it. All four stages are visualized live in the UI, and the final report can be downloaded as a `.md` file.

## License

MIT — update this section if you'd prefer a different license.