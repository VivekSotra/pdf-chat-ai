
# pdf-chat-ai

An AI-powered PDF question answering chatbot built with RAG (Retrieval-Augmented Generation). Ask any question from your PDF documents and get accurate AI-generated answers through a beautiful web interface — completely free, no API key needed!

## Tech Stack

- Streamlit — Web UI for the chatbot

- LangChain — LLM orchestration framework

- ChromaDB — Vector database for storing embeddings

- Ollama + Mistral — Free local LLM (no API key required)

- nomic-embed-text — Embedding model

- Python — Backend language

## Features

- Query any PDF document

- Beautiful web-based chat interface

- Shows answer along with source PDF and page number

- Runs 100% locally — no internet or API key needed

- Powered by RAG for accurate, context-aware answers

## How It Works

1. PDF documents are loaded from the data/ folder

2. Documents are split into small chunks

3. Chunks are converted to vector embeddings and stored in ChromaDB

4. User query is matched with the most relevant chunks

5. Mistral AI generates an answer based on the retrieved context

6. Answer is displayed on the Streamlit web interface with sources

## Setup Instructions

### 1. Install Ollama

Download from https://ollama.com and install it.

### 2. Pull Ollama models

ollama pull mistral

ollama pull nomic-embed-text

### 3. Create virtual environment

python -m venv venv

venv\Scripts\activate

### 4. Install dependencies

pip install -r requirements.txt

### 5. Add your PDFs

Place your PDF files inside the data/ folder

### 6. Build the vector database

python populate_database.py

### 7. Run the chatbot

streamlit run app.py

### 8. Open in browser

http://localhost:8501

## Run Tests

pytest test_rag.py

## Project Structure

pdf-chat-ai/

- data/ -> Your PDF documents go here

- chroma/ -> Vector database (auto-generated)

- app.py -> Streamlit web interface

- query_data.py -> Query the RAG system

- populate_database.py -> Load PDFs into vector DB

- get_embedding_function.py -> Embedding configuration

- test_rag.py -> Automated tests

- requirements.txt -> Python dependencies

## Built By

Vivek | AI Enthusiast

