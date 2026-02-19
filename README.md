# Foundry IQ Workshop

Interactive workshop demonstrating **agentic retrieval** with Azure AI Search and Foundry IQ.

![Screenshot](pipeline.png)

## Features

- **Query Autopsy** - Live dissection of the retrieval pipeline: query decomposition, source selection, parallel search, semantic reranking
- **Reasoning Effort Comparison** - Side-by-side comparison of Minimal, Low, and Medium effort levels
- **Output Modes** - Toggle between Answer Synthesis (LLM responses) and Extractive Data (raw chunks)

## Quick Start

### Prerequisites

- Python 3.10+
- Azure AI Search with **agentic retrieval enabled**
- Azure AI Foundry project

### Installation

```bash
pip install -r requirements.txt
```

### Configuration

```bash
cp .env.example .env
# Edit .env with your Azure credentials
```

Required environment variables:
- `AZURE_SEARCH_ENDPOINT` - Your Azure AI Search endpoint
- `KNOWLEDGE_BASE_NAME` - Your knowledge base name
- `PROJECT_ENDPOINT` - Azure AI Foundry project endpoint

### Run

```bash
streamlit run app.py
```

Open http://localhost:8501

## Project Structure

```
foundry-iq-workshop/
├── app.py                     # Main Streamlit UI
├── workshop/
│   └── client.py              # Foundry IQ SDK wrapper
├── sample_data/               # Sample documents
├── requirements.txt
└── .env.example
```

## Resources

- [Foundry IQ Documentation](https://learn.microsoft.com/azure/ai-services/agents/concepts/retrieval)
- [Azure AI Search SDK](https://pypi.org/project/azure-search-documents/)

## License

MIT
