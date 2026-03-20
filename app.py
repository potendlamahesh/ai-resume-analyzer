"""
ResumeIQ — AI-Powered Resume Analyzer
Uses Groq API for deep analysis: skill extraction, scoring, suggestions
"""

import streamlit as st
import json
import re
import io
from datetime import datetime
import PyPDF2
import docx
from groq import Groq

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResumeIQ",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ══════════════════════════════════════════════════════════════════════════════
#  🔑  PASTE YOUR GROQ API KEY HERE
# ══════════════════════════════════════════════════════════════════════════════
GROQ_API_KEY = "PASTE_YOUR_GROQ_API_KEY_HERE"
# ══════════════════════════════════════════════════════════════════════════════

# ─── CSS ──────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=DM+Mono:wght@300;400;500&family=DM+Sans:wght@300;400;500&display=swap');

:root {
    --bg:       #06080f;
    --surface:  #0d1117;
    --card:     #111827;
    --border:   #1f2937;
    --border2:  #374151;
    --accent:   #00d4aa;
    --accent2:  #00b894;
    --amber:    #f59e0b;
    --red:      #ef4444;
    --blue:     #3b82f6;
    --purple:   #8b5cf6;
    --text:     #f1f5f9;
    --muted:    #64748b;
    --muted2:   #94a3b8;
    --glow:     rgba(0, 212, 170, 0.15);
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background: var(--bg);
    color: var(--text);
}

#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }
.main .block-container { padding: 2rem 2.5rem !important; max-width: 1300px !important; margin: 0 auto; }

/* ── Hero Header ── */
.hero {
    text-align: center;
    padding: 3rem 0 2rem;
    position: relative;
}
.hero::before {
    content: '';
    position: absolute;
    top: 0; left: 50%;
    transform: translateX(-50%);
    width: 600px; height: 300px;
    background: radial-gradient(ellipse, rgba(0,212,170,0.08) 0%, transparent 70%);
    pointer-events: none;
}
.hero-tag {
    display: inline-block;
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--accent);
    border: 1px solid rgba(0,212,170,0.3);
    border-radius: 20px;
    padding: 0.3rem 1rem;
    margin-bottom: 1.2rem;
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 3.5rem;
    font-weight: 800;
    line-height: 1.1;
    letter-spacing: -2px;
    color: var(--text);
    margin-bottom: 1rem;
}
.hero-title span { color: var(--accent); }
.hero-sub {
    color: var(--muted2);
    font-size: 1rem;
    max-width: 480px;
    margin: 0 auto;
    line-height: 1.7;
    font-weight: 300;
}

/* ── Upload Zone ── */
.upload-zone {
    background: var(--card);
    border: 2px dashed var(--border2);
    border-radius: 16px;
    padding: 2.5rem;
    text-align: center;
    transition: all 0.3s ease;
    margin: 2rem 0;
    position: relative;
    overflow: hidden;
}
.upload-zone::after {
    content: '';
    position: absolute;
    inset: 0;
    background: linear-gradient(135deg, rgba(0,212,170,0.03) 0%, transparent 50%);
    pointer-events: none;
}

/* ── Score Ring ── */
.score-ring-wrap {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 2rem;
}
.score-number {
    font-family: 'Syne', sans-serif;
    font-size: 5rem;
    font-weight: 800;
    line-height: 1;
    letter-spacing: -3px;
}
.score-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--muted);
    margin-top: 0.5rem;
}

/* ── Cards ── */
.card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    position: relative;
    overflow: hidden;
}
.card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, var(--accent), transparent);
}
.card-amber::before  { background: linear-gradient(90deg, var(--amber), transparent); }
.card-red::before    { background: linear-gradient(90deg, var(--red), transparent); }
.card-blue::before   { background: linear-gradient(90deg, var(--blue), transparent); }
.card-purple::before { background: linear-gradient(90deg, var(--purple), transparent); }

.card-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* ── Skill Tags ── */
.skill-tag {
    display: inline-block;
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    padding: 0.3rem 0.7rem;
    border-radius: 6px;
    margin: 0.2rem;
    font-weight: 500;
}
.skill-strong {
    background: rgba(0,212,170,0.12);
    border: 1px solid rgba(0,212,170,0.35);
    color: var(--accent);
}
.skill-mid {
    background: rgba(245,158,11,0.12);
    border: 1px solid rgba(245,158,11,0.35);
    color: var(--amber);
}
.skill-weak {
    background: rgba(239,68,68,0.1);
    border: 1px solid rgba(239,68,68,0.3);
    color: var(--red);
}
.skill-missing {
    background: rgba(107,114,128,0.15);
    border: 1px solid rgba(107,114,128,0.3);
    color: var(--muted2);
}

/* ── Progress Bar ── */
.progress-wrap { margin: 0.6rem 0; }
.progress-label {
    display: flex;
    justify-content: space-between;
    font-size: 0.8rem;
    color: var(--muted2);
    margin-bottom: 0.3rem;
    font-family: 'DM Mono', monospace;
}
.progress-bar {
    height: 5px;
    background: var(--border);
    border-radius: 3px;
    overflow: hidden;
}
.progress-fill {
    height: 100%;
    border-radius: 3px;
    transition: width 1s ease;
}

/* ── Suggestion Item ── */
.suggestion {
    display: flex;
    gap: 0.8rem;
    padding: 0.8rem 0;
    border-bottom: 1px solid var(--border);
}
.suggestion:last-child { border-bottom: none; }
.suggestion-icon {
    width: 28px; height: 28px;
    border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.85rem;
    flex-shrink: 0;
}
.suggestion-text {
    font-size: 0.87rem;
    color: var(--muted2);
    line-height: 1.6;
}
.suggestion-text strong { color: var(--text); }

/* ── Section Divider ── */
.section-head {
    font-family: 'Syne', sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    color: var(--text);
    margin: 2rem 0 1rem;
    display: flex;
    align-items: center;
    gap: 0.7rem;
}
.section-head::after {
    content: '';
    flex: 1;
    height: 1px;
    background: var(--border);
}

/* ── Streamlit overrides ── */
[data-testid="stFileUploader"] {
    background: transparent !important;
    border: none !important;
}
[data-testid="stFileUploader"] > div {
    background: var(--card) !important;
    border: 2px dashed var(--border2) !important;
    border-radius: 14px !important;
    padding: 2rem !important;
}
.stButton button {
    background: var(--accent) !important;
    color: #000 !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    letter-spacing: 0.5px !important;
    padding: 0.65rem 2rem !important;
    transition: all 0.2s ease !important;
    width: 100%;
}
.stButton button:hover {
    background: var(--accent2) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(0,212,170,0.25) !important;
}
.stSelectbox > div > div {
    background: var(--card) !important;
    border: 1px solid var(--border2) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stTextArea textarea {
    background: var(--card) !important;
    border: 1px solid var(--border2) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.88rem !important;
}
.stSpinner > div { border-top-color: var(--accent) !important; }

/* ── Info chip ── */
.info-chip {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    background: rgba(0,212,170,0.08);
    border: 1px solid rgba(0,212,170,0.2);
    border-radius: 8px;
    padding: 0.4rem 0.8rem;
    font-size: 0.78rem;
    color: var(--accent);
    font-family: 'DM Mono', monospace;
    margin: 0.2rem;
}

/* ── ATS Meter ── */
.ats-row {
    display: flex;
    align-items: center;
    gap: 1rem;
    padding: 0.6rem 0;
    border-bottom: 1px solid var(--border);
}
.ats-row:last-child { border-bottom: none; }
.ats-name { font-size: 0.85rem; color: var(--muted2); min-width: 140px; }
.ats-bar  { flex: 1; }
.ats-val  { font-family: 'DM Mono', monospace; font-size: 0.8rem; min-width: 36px; text-align: right; }

::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--border2); border-radius: 2px; }
</style>
""", unsafe_allow_html=True)

# ─── Helpers ──────────────────────────────────────────────────────────────────
def extract_pdf(file_bytes):
    reader = PyPDF2.PdfReader(io.BytesIO(file_bytes))
    return "\n".join(p.extract_text() or "" for p in reader.pages).strip()

def extract_docx(file_bytes):
    d = docx.Document(io.BytesIO(file_bytes))
    return "\n".join(p.text for p in d.paragraphs if p.text).strip()

def extract_resume_text(uploaded_file):
    b = uploaded_file.read()
    n = uploaded_file.name.lower()
    if n.endswith(".pdf"):  return extract_pdf(b)
    if n.endswith(".docx"): return extract_docx(b)
    if n.endswith(".txt"):  return b.decode("utf-8", errors="replace").strip()
    return None

def color_for_score(score):
    if score >= 80: return "#00d4aa"
    if score >= 60: return "#f59e0b"
    return "#ef4444"

def bar_color(val):
    if val >= 80: return "var(--accent)"
    if val >= 55: return "var(--amber)"
    return "var(--red)"

# ─── Groq Analysis ────────────────────────────────────────────────────────────
ANALYSIS_PROMPT = """
You are an expert resume analyst and career coach. Analyze the resume below and return ONLY a valid JSON object with NO extra text, no markdown, no code fences.

Resume:
\"\"\"
{resume_text}
\"\"\"

Target Role (optional): {target_role}

Return this EXACT JSON structure:
{{
  "overall_score": <integer 0-100>,
  "candidate_name": "<name or 'Unknown'>",
  "current_role": "<detected current/recent role>",
  "experience_years": <integer>,
  "summary": "<2-3 sentence professional summary of the candidate>",
  "ats_scores": {{
    "formatting": <0-100>,
    "keywords": <0-100>,
    "quantification": <0-100>,
    "action_verbs": <0-100>,
    "contact_info": <0-100>
  }},
  "skills": {{
    "strong": ["skill1", "skill2"],
    "moderate": ["skill1", "skill2"],
    "weak": ["skill1"],
    "missing_for_role": ["skill1", "skill2"]
  }},
  "sections_found": ["Experience", "Education", "Skills"],
  "sections_missing": ["Summary", "Certifications"],
  "strengths": ["strength1", "strength2", "strength3"],
  "improvements": [
    {{"priority": "HIGH",   "area": "area name", "issue": "issue description", "fix": "specific action to take"}},
    {{"priority": "MEDIUM", "area": "area name", "issue": "issue description", "fix": "specific action to take"}},
    {{"priority": "LOW",    "area": "area name", "issue": "issue description", "fix": "specific action to take"}}
  ],
  "job_titles_suggested": ["Title 1", "Title 2", "Title 3"],
  "keywords_to_add": ["keyword1", "keyword2", "keyword3", "keyword4", "keyword5"]
}}
"""

def analyze_resume(resume_text, target_role, model):
    if GROQ_API_KEY == "PASTE_YOUR_GROQ_API_KEY_HERE":
        st.error("⚠️  Add your Groq API key at the top of app.py")
        st.stop()

    client = Groq(api_key=GROQ_API_KEY)
    prompt = ANALYSIS_PROMPT.format(
        resume_text=resume_text[:8000],
        target_role=target_role if target_role else "General / Not specified"
    )
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=2000,
    )
    raw = response.choices[0].message.content.strip()
    # strip markdown fences if any
    raw = re.sub(r"^```json\s*", "", raw)
    raw = re.sub(r"```$", "", raw).strip()
    return json.loads(raw)

# ─── Session State ────────────────────────────────────────────────────────────
if "result" not in st.session_state: st.session_state.result = None
if "resume_text" not in st.session_state: st.session_state.resume_text = ""

# ─── HERO ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-tag">AI-Powered · Resume Intelligence</div>
    <div class="hero-title">Resume<span>IQ</span></div>
    <div class="hero-sub">Upload your resume and get instant AI analysis — skill scoring, ATS check, and actionable improvements.</div>
</div>
""", unsafe_allow_html=True)

# ─── Upload + Settings ────────────────────────────────────────────────────────
col_up, col_set = st.columns([3, 2], gap="large")

with col_up:
    st.markdown('<div class="section-head">📎 Upload Resume</div>', unsafe_allow_html=True)
    uploaded = st.file_uploader(
        "Drop your resume here",
        type=["pdf", "docx", "txt"],
        label_visibility="collapsed"
    )
    if uploaded:
        st.markdown(f'<div class="info-chip">📄 {uploaded.name}</div> <div class="info-chip">📦 {round(uploaded.size/1024,1)} KB</div>', unsafe_allow_html=True)

with col_set:
    st.markdown('<div class="section-head">⚙️ Settings</div>', unsafe_allow_html=True)
    target_role = st.text_area(
        "Target Role (optional)",
        placeholder="e.g. Senior Python Developer, Data Scientist, Product Manager...",
        height=80,
        label_visibility="visible"
    )
    model_choice = st.selectbox("AI Model", [
        "llama-3.3-70b-versatile",
        "llama-3.1-8b-instant",
        "mixtral-8x7b-32768",
        "gemma2-9b-it",
    ])

st.markdown("<br>", unsafe_allow_html=True)
analyze_btn = st.button("🔍 Analyze Resume", use_container_width=False)

# ─── Run Analysis ─────────────────────────────────────────────────────────────
if analyze_btn:
    if not uploaded:
        st.error("Please upload a resume first.")
    else:
        with st.spinner("Analyzing your resume with AI..."):
            try:
                text = extract_resume_text(uploaded)
                if not text or len(text) < 50:
                    st.error("Could not extract text from the file. Please try a different format.")
                    st.stop()
                st.session_state.resume_text = text
                st.session_state.result = analyze_resume(text, target_role, model_choice)
            except json.JSONDecodeError:
                st.error("AI returned unexpected format. Try again.")
            except Exception as e:
                st.error(f"Error: {e}")

# ─── RESULTS ──────────────────────────────────────────────────────────────────
if st.session_state.result:
    r = st.session_state.result
    score = r.get("overall_score", 0)
    score_color = color_for_score(score)

    st.markdown("---")
    st.markdown('<div class="section-head">📊 Analysis Results</div>', unsafe_allow_html=True)

    # ── Row 1: Score + Candidate Info + ATS ──
    col_score, col_info, col_ats = st.columns([1, 2, 2], gap="large")

    with col_score:
        st.markdown(f"""
        <div class="card" style="text-align:center; padding: 2rem 1rem;">
            <div class="card-title" style="justify-content:center">Overall Score</div>
            <div class="score-number" style="color:{score_color}">{score}</div>
            <div style="font-family:'DM Mono',monospace;font-size:0.65rem;color:var(--muted);letter-spacing:2px;margin-top:0.3rem;">/ 100</div>
            <div style="margin-top:1rem;font-size:0.8rem;color:var(--muted2);">
                {'🟢 Excellent' if score>=80 else '🟡 Good' if score>=60 else '🔴 Needs Work'}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_info:
        name    = r.get("candidate_name", "Unknown")
        role    = r.get("current_role", "—")
        exp     = r.get("experience_years", 0)
        summary = r.get("summary", "")
        titles  = r.get("job_titles_suggested", [])
        titles_html = "".join(f'<span class="info-chip">{t}</span>' for t in titles[:3])

        st.markdown(f"""
        <div class="card card-blue" style="height:100%">
            <div class="card-title">👤 Candidate Profile</div>
            <div style="font-family:'Syne',sans-serif;font-size:1.3rem;font-weight:700;margin-bottom:0.3rem">{name}</div>
            <div style="font-size:0.82rem;color:var(--muted2);margin-bottom:0.8rem">
                {role} &nbsp;·&nbsp; {exp} yrs experience
            </div>
            <div style="font-size:0.82rem;color:var(--muted2);line-height:1.6;margin-bottom:1rem">{summary}</div>
            <div style="font-size:0.7rem;color:var(--muted);font-family:'DM Mono',monospace;letter-spacing:1px;margin-bottom:0.5rem">SUGGESTED ROLES</div>
            {titles_html}
        </div>
        """, unsafe_allow_html=True)

    with col_ats:
        ats = r.get("ats_scores", {})
        ats_items = [
            ("Formatting",     ats.get("formatting", 0)),
            ("Keywords",       ats.get("keywords", 0)),
            ("Quantification", ats.get("quantification", 0)),
            ("Action Verbs",   ats.get("action_verbs", 0)),
            ("Contact Info",   ats.get("contact_info", 0)),
        ]
        ats_html = ""
        for label, val in ats_items:
            bc = bar_color(val)
            ats_html += f"""
            <div class="ats-row">
                <div class="ats-name">{label}</div>
                <div class="ats-bar">
                    <div class="progress-bar">
                        <div class="progress-fill" style="width:{val}%;background:{bc}"></div>
                    </div>
                </div>
                <div class="ats-val" style="color:{bc}">{val}</div>
            </div>"""

        st.markdown(f"""
        <div class="card card-purple" style="height:100%">
            <div class="card-title">🤖 ATS Compatibility</div>
            {ats_html}
        </div>
        """, unsafe_allow_html=True)

    # ── Row 2: Skills ──
    st.markdown('<div class="section-head">🛠 Skills Analysis</div>', unsafe_allow_html=True)

    skills = r.get("skills", {})
    strong  = skills.get("strong", [])
    moderate= skills.get("moderate", [])
    weak    = skills.get("weak", [])
    missing = skills.get("missing_for_role", [])

    def tags(lst, cls):
        return "".join(f'<span class="skill-tag {cls}">{s}</span>' for s in lst) or '<span style="color:var(--muted);font-size:0.8rem">None detected</span>'

    col_s1, col_s2, col_s3, col_s4 = st.columns(4, gap="medium")
    with col_s1:
        st.markdown(f'<div class="card"><div class="card-title">✅ Strong</div>{tags(strong,"skill-strong")}</div>', unsafe_allow_html=True)
    with col_s2:
        st.markdown(f'<div class="card card-amber"><div class="card-title">⚡ Moderate</div>{tags(moderate,"skill-mid")}</div>', unsafe_allow_html=True)
    with col_s3:
        st.markdown(f'<div class="card card-red"><div class="card-title">⚠️ Weak</div>{tags(weak,"skill-weak")}</div>', unsafe_allow_html=True)
    with col_s4:
        st.markdown(f'<div class="card"><div class="card-title">➕ Missing</div>{tags(missing,"skill-missing")}</div>', unsafe_allow_html=True)

    # ── Row 3: Strengths + Sections ──
    col_str, col_sec = st.columns([3, 2], gap="large")

    with col_str:
        strengths = r.get("strengths", [])
        st.markdown('<div class="section-head">💪 Strengths</div>', unsafe_allow_html=True)
        str_html = ""
        icons = ["🎯","⭐","🔥","✨","🚀"]
        for i, s in enumerate(strengths):
            str_html += f"""
            <div class="suggestion">
                <div class="suggestion-icon" style="background:rgba(0,212,170,0.1);color:var(--accent)">{icons[i%len(icons)]}</div>
                <div class="suggestion-text">{s}</div>
            </div>"""
        st.markdown(f'<div class="card">{str_html}</div>', unsafe_allow_html=True)

    with col_sec:
        found   = r.get("sections_found", [])
        missing_sec = r.get("sections_missing", [])
        kw      = r.get("keywords_to_add", [])
        st.markdown('<div class="section-head">📋 Sections</div>', unsafe_allow_html=True)
        found_tags   = "".join(f'<span class="skill-tag skill-strong">{s}</span>' for s in found)
        missing_tags = "".join(f'<span class="skill-tag skill-missing">{s}</span>' for s in missing_sec)
        kw_tags      = "".join(f'<span class="skill-tag skill-mid">{k}</span>' for k in kw)
        st.markdown(f"""
        <div class="card">
            <div class="card-title">✅ Found</div>
            {found_tags}
            <div class="card-title" style="margin-top:1rem">❌ Missing</div>
            {missing_tags}
            <div class="card-title" style="margin-top:1rem">🔑 Keywords to Add</div>
            {kw_tags}
        </div>
        """, unsafe_allow_html=True)

    # ── Row 4: Improvements ──
    st.markdown('<div class="section-head">🚀 Improvement Suggestions</div>', unsafe_allow_html=True)

    improvements = r.get("improvements", [])
    priority_config = {
        "HIGH":   ("🔴", "rgba(239,68,68,0.1)",  "var(--red)",    "card-red"),
        "MEDIUM": ("🟡", "rgba(245,158,11,0.1)", "var(--amber)",  "card-amber"),
        "LOW":    ("🟢", "rgba(0,212,170,0.1)",  "var(--accent)", ""),
    }

    if improvements:
        cols = st.columns(min(len(improvements), 3), gap="medium")
        for i, imp in enumerate(improvements):
            p = imp.get("priority", "LOW")
            icon, bg, color, card_cls = priority_config.get(p, priority_config["LOW"])
            area  = imp.get("area", "")
            issue = imp.get("issue", "")
            fix   = imp.get("fix", "")
            with cols[i % 3]:
                st.markdown(f"""
                <div class="card {card_cls}">
                    <div style="display:flex;align-items:center;gap:0.5rem;margin-bottom:0.8rem">
                        <span style="font-size:0.7rem;font-family:'DM Mono',monospace;
                              background:{bg};color:{color};
                              border-radius:5px;padding:0.2rem 0.5rem;letter-spacing:1px">{p}</span>
                        <span style="font-size:0.85rem;font-weight:600;color:var(--text)">{area}</span>
                    </div>
                    <div style="font-size:0.82rem;color:var(--muted2);margin-bottom:0.8rem;line-height:1.5">{issue}</div>
                    <div style="font-size:0.82rem;color:var(--text);padding:0.6rem;background:rgba(255,255,255,0.03);border-radius:8px;border-left:3px solid {color};line-height:1.5">
                        💡 {fix}
                    </div>
                </div>
                """, unsafe_allow_html=True)

    # ── Raw Text Toggle ──
    with st.expander("📝 View Extracted Resume Text"):
        st.text_area("", st.session_state.resume_text, height=300, label_visibility="collapsed")

    # ── Export ──
    st.markdown("<br>", unsafe_allow_html=True)
    export_data = json.dumps(st.session_state.result, indent=2)
    st.download_button(
        "⬇ Download Full Analysis (JSON)",
        data=export_data,
        file_name=f"resume_analysis_{datetime.now().strftime('%Y%m%d_%H%M')}.json",
        mime="application/json",
    )

# ─── Empty State ──────────────────────────────────────────────────────────────
if not st.session_state.result and not analyze_btn:
    st.markdown("""
    <div style="text-align:center;padding:3rem;color:var(--muted)">
        <div style="font-size:3rem;margin-bottom:1rem">📄</div>
        <div style="font-family:'Syne',sans-serif;font-size:1.1rem;color:var(--muted2);margin-bottom:0.5rem">Upload a resume to get started</div>
        <div style="font-size:0.85rem">Supports PDF · DOCX · TXT</div>
    </div>
    """, unsafe_allow_html=True)
