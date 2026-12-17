# Multi-Agent RAG Documentation Assistant

A Retrieval-Augmented Generation (RAG) system built using **LangChain and DeepAgents** that answers questions from PDF documentation through semantic search, specialized subagents, and evidence-based response synthesis.

The system retrieves relevant document chunks using vector similarity search, delegates individual chunk analysis to a specialized subagent, and combines the findings into a comprehensive response grounded in the original documentation.


## Tech Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Agent Framework | LangChain DeepAgents |
| LLM Integration | LangChain Chat Models |
| Language Model | GPT-5.4 |
| Embedding Model | OpenAI text-embedding-3-large |
| Vector Database | InMemoryVectorStore |
| Document Processing | PyPDF |
| Text Splitting | RecursiveCharacterTextSplitter |
| Agent Storage | DeepAgents StateBackend |
| API Provider | AICredits API |


## Installation & Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Multi-Agent-RAG
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows**
```bash
.venv\Scripts\activate
```

**Linux / macOS**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install deepagents langchain langchain-openai langchain-text-splitters python-dotenv pypdf
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
AICREDITS_API_KEY=your_embedding_api_key
AICREDITS_API_KEY_2=your_chat_model_api_key
```

Never commit your API keys or `.env` file to GitHub.

### 5. Add PDF documents

Place your PDF documentation inside the `pdfs/` directory and update `DOC_PATHS` in `indexing.py` accordingly.

### 6. Run the project

```bash
python main.py
```



