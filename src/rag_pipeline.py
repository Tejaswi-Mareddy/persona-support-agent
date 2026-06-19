import os

documents = []

def ingest_documents():
    global documents
    documents = []

    for file in os.listdir("data"):
        path = os.path.join("data", file)

        with open(path, "r", encoding="utf-8") as f:
            documents.append({
                "source": file,
                "content": f.read()
            })

def retrieve(query):

    query = query.lower()

    scores = []

    for doc in documents:

        score = 0

        for word in query.split():
            if word in doc["content"].lower():
                score += 1

        scores.append((score, doc))

    scores.sort(reverse=True, key=lambda x: x[0])

    top_docs = [x[1] for x in scores[:3]]

    return {
        "documents": [[d["content"] for d in top_docs]],
        "metadatas": [[{"source": d["source"], "chunk": 0} for d in top_docs]]
    }