# Sayed Jalal — Self-Building 3D Portfolio + AI Assistant 🤖

A unique self-building 3D personal portfolio website with a built-in AI assistant powered by a RAG (Retrieval-Augmented Generation) pipeline.

## 🚀 Live Demo
Once deployed, add your live URL here:
**Live URL:** `https://portfolio-3d-ai.onrender.com`

## ✨ Features
- **Self-Building Animation:** Wireframe blocks reveal and assemble themselves on page load.
- **Animated Starfield Background:** Custom HTML5 Canvas star animation.
- **AI Chat Widget:** Ask questions about my CV, skills, and projects.
- **RAG Semantic Search:** Uses local embeddings (`BAAI/bge-small-en-v1.5`) with cosine similarity.
- **FastAPI Backend:** Serves the website and the `/ask` endpoint.
- **Dockerized:** Ready to deploy anywhere.
- **Cloud Hosted:** Deployed on Render.

## 🛠 Tech Stack
- HTML / CSS / JavaScript
- Python 3.11
- FastAPI + Uvicorn
- FastEmbed (BAAI/bge-small-en-v1.5)
- Scikit-Learn (Cosine Similarity)
- NumPy
- Docker

## 📁 Project Structure
```text
portfolio-3d-ai/
├── index.html         # Self-building 3D portfolio + chat UI
├── app.py             # FastAPI server + RAG /ask endpoint
├── faq.txt            # CV knowledge base
├── requirements.txt   # Python dependencies
├── Dockerfile         # Container configuration
└── README.md
