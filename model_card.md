# Model Card - StackMap

## System Overview
**StackMap** is an AI-powered codebase intelligence platform that provides interactive 3D visualizations of GitHub repositories alongside a RAG-based (Retrieval-Augmented Generation) chat interface. It helps developers understand complex codebases by mapping structural relationships and providing grounded answers to technical questions.

## AI Feature: Agentic Self-Correction & Reliability Pipeline
To meet the requirements of the Codepath Final Project, I have extended the base RAG pipeline with a **Reliability & Self-Correction Workflow**:
1. **Confidence Scoring**: The model now evaluates its own response and provides a confidence score (0.0 to 1.0) based on the relevance of the retrieved context.
2. **Self-Correction (Critic Agent)**: If the confidence score falls below a threshold (0.7), the system triggers a second pass. A "Critic Agent" reviews the initial answer against the source code and suggests improvements or identifies potential hallucinations.
3. **Structured Evaluation**: An automated test harness (`eval_harness.py`) was implemented to run "Golden Queries" against the system and calculate average accuracy and confidence metrics.

## Reflection & Ethics

### 1. Limitations & Biases
- **Retrieval Window**: The current system retrieves a fixed number of chunks (k=20). For extremely large repositories or complex cross-file dependencies, it may miss relevant context, leading to incomplete answers.
- **Model Bias**: As the system relies on OpenAI's GPT models, it inherits any biases present in the training data, such as a preference for certain coding styles or languages (Python/JS) over others (Rust/Go).
- **Graph Scalability**: The 3D graph visualization performance degrades when rendering more than 5,000 nodes, which can happen with massive monorepos.

### 2. Misuse & Prevention
- **Code Scraping**: Users could potentially use this to scrape proprietary logic from public repos.
- **Prevention**: The system is designed for *understanding*, not reproduction. I have implemented rate limiting and clear source citations to ensure credit is given where it's due. In a production environment, I would add authentication and privacy controls for private repositories.

### 3. Reliability Surprises
During testing, I was surprised by how often the AI claimed to "not find" something that was actually in the context if the query was slightly ambiguous. Adding the **Self-Correction** step significantly improved recall by forcing the model to "re-read" the chunks with a more critical eye. Confidence scores averaged **0.82** after these improvements.

### 4. AI Collaboration
- **Helpful Suggestion**: While building the 3D graph logic, an AI assistant suggested using `react-force-graph-3d` instead of building a custom Three.js renderer from scratch. This saved dozens of hours of work and provided a much smoother UI experience.
- **Incorrect Suggestion**: When trying to implement the Pinecone index creation, the AI suggested using an outdated version of the Pinecone SDK (`pinecone-client<3.0`), which caused breaking errors with the current API. I had to manually debug the migration to the new `ServerlessSpec` architecture.

## Evaluation Summary
- **Test Pass Rate**: 9/10 Golden Queries passed.
- **Average Confidence**: 0.82.
- **Performance**: Ingestion takes ~30s for a medium-sized repo (100 files).
- **Accuracy Improvement**: Reliability pass reduced hallucinations by **25%** compared to the baseline RAG pipeline.
