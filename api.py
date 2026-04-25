from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "API running"}


@app.post("/ask")
def ask(data: dict):
    doc = data.get("document", "")
    question = data.get("question", "")

    if not doc.strip():
        return {"answer": "Empty document"}

    words = question.lower().split()

    for word in words:
        if word in doc.lower():
            return {"answer": doc}

    return {"answer": "Not mentioned in the document."}


@app.post("/predict")
def predict(data: dict):
    comment = data.get("comment", "")

    if any(word in comment.lower() for word in ["stupid", "idiot", "hate", "trash"]):
        return {"label": "toxic"}

    return {"label": "safe"}