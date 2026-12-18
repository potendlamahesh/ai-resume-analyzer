
# 📄 ResumeIQ — AI-Powered Resume Analyzer

An intelligent resume analysis tool built with **Streamlit + Groq API**.
Upload any resume and get instant AI-driven skill scoring, ATS compatibility check, and actionable improvement suggestions.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📄 **Multi-format Support** | Upload PDF, DOCX, or TXT resumes |
| 🎯 **Overall Score** | AI score from 0–100 with color-coded rating |
| 🤖 **ATS Compatibility** | Checks Formatting, Keywords, Action Verbs, Quantification, Contact Info |
| 🛠 **Skill Analysis** | Categorizes skills as Strong / Moderate / Weak / Missing |
| 🚀 **Improvement Suggestions** | HIGH / MEDIUM / LOW priority fixes with exact actions |
| 💪 **Strengths Detection** | Highlights what's already great in the resume |
| 🔑 **Keywords to Add** | Role-specific missing keywords |
| 💼 **Job Title Suggestions** | Best matching job roles for the candidate |
| 📊 **Candidate Profile** | Name, current role, years of experience, summary |
| ⬇️ **Export Analysis** | Download full analysis as JSON |

---

## 🛠 Tech Stack

- **Frontend** — Streamlit
- **AI / LLM** — Groq API (Llama 3.3 70B)
- **PDF Parsing** — PyPDF2
- **DOCX Parsing** — python-docx
- **Language** — Python 3.8+

---

## 🚀 Quick Start

### 1. Clone or download the project
```
resume_analyzer/
├── app.py
├── requirements.txt
└── README.md
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install streamlit groq PyPDF2 python-docx
```

### 3. Add your Groq API key
Open `app.py` and find **line 22**:
```python
GROQ_API_KEY = "PASTE_YOUR_GROQ_API_KEY_HERE"
```
Replace with your actual key:
```python
GROQ_API_KEY = "gsk_xxxxxxxxxxxxxxxxxxxx"
```
Get your free API key at: **https://console.groq.com/keys**

### 4. Run the app
```bash
streamlit run app.py
```
Opens at **http://localhost:8501**

---

## 🔑 Getting a Groq API Key (Free)

1. Go to **https://console.groq.com**
2. Sign up for a free account
3. Click **API Keys** in the sidebar
4. Click **Create API Key**
5. Copy the key and paste it into `app.py`

---

## 🤖 Available AI Models

| Model | Speed | Best For |
|---|---|---|
| `llama-3.3-70b-versatile` | ⚡ Fast | Best quality analysis |
| `llama-3.1-8b-instant` | ⚡⚡ Fastest | Quick results |
| `mixtral-8x7b-32768` | ⚡ Fast | Long resumes (32K context) |
| `gemma2-9b-it` | ⚡ Fast | Factual extraction |

---

## 📂 Project Structure

```
resume_analyzer/
│
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

---

## 📊 How the Scoring Works

The AI analyzes your resume across multiple dimensions:

```
Overall Score (0–100)
├── ATS Compatibility
│   ├── Formatting        (is it clean and parseable?)
│   ├── Keywords          (does it match industry terms?)
│   ├── Quantification    (are achievements measured?)
│   ├── Action Verbs      (strong verbs like "led", "built"?)
│   └── Contact Info      (name, email, phone, LinkedIn?)
├── Skills
│   ├── Strong            (clearly demonstrated)
│   ├── Moderate          (mentioned but not emphasized)
│   ├── Weak              (barely present)
│   └── Missing           (expected for the target role)
└── Content Quality
    ├── Strengths
    ├── Improvements
    └── Section Completeness
```

**Score Guide:**
- 🟢 **80–100** — Excellent, ready to apply
- 🟡 **60–79** — Good, minor improvements needed
- 🔴 **0–59**  — Needs significant work

---

## 💡 Tips for Best Results

- Upload a **PDF** for most accurate text extraction
- Enter a **Target Role** to get role-specific skill gap analysis
- Use **llama-3.3-70b-versatile** for the most detailed analysis
- Download the **JSON export** to track improvements over time

---

## ⚠️ Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `File does not exist: app.py` | Make sure you `cd` into the project folder first |
| `Groq API Error` | Check your API key is correct in `app.py` |
| Blank PDF extraction | Try converting your PDF to DOCX or TXT |
| AI returns wrong format | Switch to `llama-3.3-70b-versatile` model |

---

## 📜 License

Free to use for personal and educational purposes.

---

Made with ❤️ using Streamlit + Groq API

## Screenshots

| Upload | Results |
|---|---|
| <img src="https://raw.githubusercontent.com/potendlamahesh/freelacer-/main/assets/images/resume-upload.jpg" width="260"> | <img src="https://raw.githubusercontent.com/potendlamahesh/freelacer-/main/assets/images/resume-results.jpg" width="260"> |
