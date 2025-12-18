import json
import faiss
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

with open("known_issues.json") as f:
    issues = json.load(f)

texts = [i["issue"] for i in issues]
embeddings = model.encode(texts)

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

def find_known_issue(query, threshold=0.8):
    q_emb = model.encode([query])
    D, I = index.search(q_emb, 1)

    if D[0][0] < threshold:
        return issues[I[0][0]]
    return None
