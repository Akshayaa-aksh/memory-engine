# 🧠 Multi-Layer Memory Engine

## 📌 Overview
This project implements a 3-layer memory system for a chatbot that can:
- Store recent interactions (Short-Term Memory)
- Retrieve similar past interactions (Semantic Memory)
- Learn user behavior patterns over time (Behavioral Memory)

---

## 🎯 Features

### 1️⃣ Short-Term Memory (STM)
- Stores last 5 interactions per user
- FIFO (First In First Out)

### 2️⃣ Semantic Memory
- Uses TF-IDF vectorization (offline approach)
- Retrieves similar past user inputs
- No internet dependency

### 3️⃣ Behavioral Memory
- Extracts intent and activity from text
- Detects repeated patterns
- Generates insights like:
  - *"You usually avoid gym when tired"*

---

## 🛠️ Tech Stack
- FastAPI
- Python
- Scikit-learn (TF-IDF, Cosine Similarity)

---

## 📂 Project Structure

memory-engine/
│── app/
│ ├── main.py
│ ├── memory/
│ │ ├── short_term.py
│ │ ├── semantic.py
│ │ ├── behavioral.py
│ ├── extractor/
│ │ ├── intent.py
│ │ ├── activity.py
│
│── requirements.txt
│── README.md

## Installation Steps

Tell how to run the project:

1. Clone the repository
2. Install dependencies:
   pip install -r requirements.txt
3. Run the server:
   uvicorn app.main:app --reload

## Notes
TF-IDF is used instead of Sentence Transformers due to environment constraints
The system is modular and easily extendable

