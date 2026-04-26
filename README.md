# 📄 DocChat AI

A lightweight AI system for **Document Question Answering** and **Toxic Comment Detection** built using FastAPI and Streamlit.

---

## 🚀 Features

### 🔹 Document Q&A

* Accepts a document as input
* Answers user questions based on document content
* Simple keyword-based retrieval system

### 🔹 Toxic Comment Detection

* Classifies comments as **toxic** or **safe**
* Provides quick moderation support
* Rule-based detection for abusive language

---

## 🛠️ Tech Stack

* **Backend:** FastAPI
* **Frontend:** Streamlit
* **Language:** Python
* **API Testing:** Swagger UI

---

## 📂 Project Structure

```
DocChat-AI/
│── api.py          # FastAPI backend
│── ui.py           # Streamlit frontend
│── data/           # Sample datasets (qa.json, toxic.json)
│── train.py        # (Optional) Training logic
│── evaluate.py     # Evaluation script
│── pyproject.toml  # Dependencies
│── README.md       # Documentation
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```
git clone <your-repo-link>
cd DocChat-AI
```

### 2️⃣ Install Dependencies

```
pip install fastapi uvicorn streamlit requests
```

---

## ▶️ Running the Application

### 🔹 Start Backend (FastAPI)

```
uvicorn api:app --host 0.0.0.0 --port 8000 --reload
```

👉 Open Swagger Docs:

```
http://localhost:8000/docs
```

---

### 🔹 Start Frontend (Streamlit)

```
streamlit run ui.py
```

👉 Open UI:

```
http://localhost:8501
```

---

## 🧪 Example Usage

### 📄 Document:

```
AI is artificial intelligence
```

### ❓ Question:

```
What is AI?
```

### ✅ Output:

```
AI is artificial intelligence
```

---

### 💬 Toxic Detection

Input:

```
You are stupid
```

Output:

```
{
  "label": "toxic"
}
```

---

## 📌 API Endpoints

| Method | Endpoint | Description             |
| ------ | -------- | ----------------------- |
| POST   | /ask     | Document Q&A            |
| POST   | /predict | Toxic comment detection |

---

## 🎯 Future Improvements

* Use LLM (like OpenAI / HuggingFace) for better Q&A
* Train ML model for toxicity classification
* Add file upload (PDF, DOCX) support
* Improve UI/UX

---

## 📸 Screenshots

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/1d943ac3-d1c7-4bbb-b029-1e2242d738d4" />

<img width="1920" height="1080" alt="ui  ask" src="https://github.com/user-attachments/assets/0182e091-e654-40b8-a5b7-2488ff32cc5c" />

<img width="1920" height="1080" alt="toxicity " src="https://github.com/user-attachments/assets/d68fc01a-08c5-40b9-9e44-102aaf3a04ba" />

<img width="1920" height="1080" alt="code" src="https://github.com/user-attachments/assets/e38e4a25-da56-49cf-bd13-52674646d428" />


---

## 👨‍💻 Author

**Manvith Reddy**

---

## ⭐ Notes

This project demonstrates:

* API development using FastAPI
* Frontend integration with Streamlit
* End-to-end AI system workflow
* Error handling and debugging skills

---
