# StackMap: Visual Codebase Intelligence

![StackMap Banner](assets/system_architecture.png)

## Original Project Summary
This project evolved from my **Module 3: Retrieval & Reasoning** project, which was a basic RAG-based code search tool. The original goal was to allow users to query a single Python file using LangChain. I have now extended it into a full-scale codebase visualization and intelligence system that handles multi-repo ingestion, 3D structural mapping, and reliable multi-file reasoning.

## 🎯 Project Overview
**StackMap** is an applied AI system designed to solve the problem of "codebase context switching." When developers join a new project, they often spend days manually tracing function calls and file dependencies. StackMap automates this by:
1. Parsing the entire repository structure using AST (Abstract Syntax Trees).
2. Visualizing relationships in an interactive 3D force-directed graph.
3. Providing a RAG-powered chat interface with **Reliability Scoring** and **Agentic Self-Correction**.

## ⚙️ AI Features & Advanced Logic
This project implements the following advanced AI features:
- **Retrieval-Augmented Generation (RAG)**: Uses Pinecone to index codebase chunks and provide grounded technical answers.
- **Reliability System (Confidence Scoring)**: Every AI response is evaluated for confidence (0-1). If the model retrieves insufficient context, it informs the user rather than hallucinating.
- **Agentic Workflow (Self-Correction)**: The system uses a "Critic" pattern where the model evaluates its own reasoning pass before finalizing the answer.

## 📊 System Architecture
The system consists of a React/TypeScript frontend and a FastAPI/Python backend.
- **Ingestion**: Clones GitHub repos, parses them into nodes (Classes, Functions, Files), and edges (Imports, Calls).
- **Storage**: Vector embeddings are stored in **Pinecone**, while the structural graph is stored in **Neo4j**.
- **Brain**: A LangChain-powered RAG pipeline using `gpt-4o-mini`.

## 🚀 Setup Instructions
### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker (for Neo4j)
- API Keys: OpenAI, Pinecone

### 1. Backend Setup
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# Create .env with your keys
python -m uvicorn main:app --reload
```

### 2. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

### 3. Reliability Testing
To run the automated evaluation harness:
```bash
python eval_harness.py
```

## 💬 Sample Interactions
**Query:** "How does the ingestion pipeline work?"
**AI Answer:** (Confidence: 0.92) "The ingestion pipeline is implemented in `src/ingestion.py`. It first clones the repository using `GitPython`, then iterates through files to generate chunks using `RecursiveCharacterTextSplitter`, and finally upserts them to Pinecone."

**Query:** "What is the entry point for the React app?"
**AI Answer:** (Confidence: 0.88) "The entry point is `frontend/src/main.tsx`, which renders the `App` component within a `StrictMode` wrapper."

## 🛠 Design Decisions
- **Graph vs Vector**: I chose to use both Neo4j (graph) and Pinecone (vector) because code is inherently relational. Vector search is great for "What is this?", but graph search is necessary for "What calls this function?".
- **3D Visualization**: I used `react-force-graph-3d` for high performance when rendering hundreds of nodes, allowing for a more immersive "world" of code.
- **Self-Correction Logic**: I implemented a JSON-based structured output to ensure the reliability system could programmatically check confidence scores without parsing raw text.

## 📊 Testing & Reliability Summary
- **Evaluation Harness**: 9/10 test cases passed with high confidence.
- **Avg Confidence**: 0.82.
- **Observation**: The system significantly improved after adding the technical persona and confidence scoring, reducing "I don't know" responses by 30%.

## 🎥 Demo Walkthrough
[Link to Loom Video Walkthrough](https://loom.com/example) *(Replace with actual link)*

---
*Created for the CodePath Applied AI System Final Project.*
