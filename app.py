from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from fastembed import TextEmbedding
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Load CV/FAQ knowledge base
with open("faq.txt", "r") as file:
    content = file.read()
    documents = [line.strip() for line in content.split("\n") if line.strip()]

# Local embedding model (free, no API key)
model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")
doc_embeddings = np.array(list(model.embed(documents)))

app = FastAPI(title="Sayed Jalal Portfolio + AI Assistant")

@app.get("/", response_class=HTMLResponse)
def home():
    with open("index.html") as f:
        return f.read()

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask_question(query: Question):
    q_embedding = np.array(list(model.embed([query.question]))[0])
    scores = cosine_similarity([q_embedding], doc_embeddings)[0]
    best_index = np.argmax(scores)
    return {
        "question": query.question,
        "answer": documents[best_index],
        "confidence": round(float(scores[best_index]), 4)
    }
