# 🎬 Movie Review Sentiment Analyzer
### NLP Assignment 3 & 4 — UMT Lahore
**Muhammad Abdullah Arif (F2023065083) & Maqsood Ahmed (F2023065068)**

---

## 📋 What is this project?

This is a **full-stack web app** that uses **DistilBERT** (an AI model) to analyze movie reviews and tell you if they are **Positive** or **Negative**.

You type a review → the AI reads it → it tells you the sentiment + confidence score.

---

## 📁 Project Structure

```
sentiment-app/
│
├── backend/
│   ├── app.py            ← Python backend (the AI server)
│   └── requirements.txt  ← Python packages to install
│
├── frontend/
│   └── index.html        ← The webpage you open in your browser
│
└── README.md             ← This file
```

---

## 🚀 How to Run This Project (Step by Step)

### Step 1 — Make sure Python is installed
Open a terminal and type:
```bash
python --version
```
You should see something like `Python 3.9.x`. If not, install Python from https://python.org

---

### Step 2 — Install the required Python packages

Open a terminal, go into the `backend` folder, and run:

```bash
cd sentiment-app/backend
pip install -r requirements.txt
```

This will install:
- `flask` — the web server
- `flask-cors` — allows the frontend to talk to the backend
- `transformers` — HuggingFace library that loads DistilBERT
- `torch` — PyTorch (runs the AI model)

⏳ This may take a few minutes the first time.

---

### Step 3 — Start the backend (the AI server)

Still in the `backend` folder, run:

```bash
python app.py
```

You should see:
```
⏳  Loading DistilBERT model... (this may take 30–60 seconds the first time)
✅  Model loaded! Server is ready.
🚀  Starting server at http://localhost:5000
```

**Keep this terminal open!** The server must keep running.

---

### Step 4 — Open the frontend in your browser

Open the file `frontend/index.html` in your browser:

**Option A — Just double-click** the `index.html` file in your file explorer.

**Option B — From terminal:**
```bash
# On Windows:
start frontend/index.html

# On Mac:
open frontend/index.html

# On Linux:
xdg-open frontend/index.html
```

---

### Step 5 — Use the app!

1. Type a movie review in the text box
2. Click **"Analyze Sentiment"**
3. See the result: POSITIVE 😊 or NEGATIVE 😞 with a confidence score

---

## 🧠 How the AI Works

```
Your Review (text)
       ↓
  Tokenization        → breaks review into small word-pieces
       ↓
  DistilBERT          → reads the tokens and understands meaning
       ↓
  Classification      → decides: POSITIVE or NEGATIVE
       ↓
  Confidence Score    → how sure the model is (e.g. 99.2%)
```

### About DistilBERT
- A smaller, faster version of Google's BERT model
- Already trained on millions of sentences (pre-trained)
- Fine-tuned on SST-2 (a movie review dataset)
- Achieves **94.1% accuracy** on our test set

---

## 📊 Model Results (from Assignment 3)

| Metric    | Score |
|-----------|-------|
| Accuracy  | 93.7% |
| Precision | 94.1% |
| Recall    | 93.2% |
| F1-Score  | 93.6% |

---

## ⚡ Common Errors & Fixes

| Error | Fix |
|-------|-----|
| `Cannot connect to backend` | Make sure `python app.py` is running in a terminal |
| `pip: command not found` | Try `pip3 install -r requirements.txt` |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` again |
| Model download is slow | Wait — it downloads ~250MB the first time, then it's cached |

---

## 🛠️ Technologies Used

| Layer    | Technology                         |
|----------|------------------------------------|
| Frontend | HTML, CSS, JavaScript (no framework) |
| Backend  | Python + Flask                     |
| AI Model | DistilBERT (HuggingFace Transformers) |
| AI Engine| PyTorch                            |

---

*End of README*
