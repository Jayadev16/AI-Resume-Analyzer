import streamlit as st
from model import get_similarity_score
from utils import (
    extract_text_from_pdf,
    clean_text,
    get_matched_and_missing_keywords,
    get_skill_gap_analysis,
)
from llm_api import get_resume_suggestions

st.set_page_config(page_title="AI Resume Analyzer", layout="centered")

st.title("🚀 AI Resume Analyzer")

# Sidebar
st.sidebar.title("⚙️ Settings")
api_key = st.sidebar.text_input("Enter Groq API Key", type="password")

# Inputs
uploaded_file = st.file_uploader("📄 Upload Resume (PDF)")
job_desc = st.text_area("📝 Paste Job Description")

# -------------------------------
# ANALYZE BUTTON
# -------------------------------
if st.button("🔍 Analyze Resume"):

    if not uploaded_file or not job_desc:
        st.warning("⚠️ Please upload resume and paste job description")
        st.stop()

    resume_text = extract_text_from_pdf(uploaded_file)

    if not resume_text:
        st.error("❌ Could not read PDF properly")
        st.stop()

    clean_resume = clean_text(resume_text)
    clean_jd = clean_text(job_desc)

    # ML Score
    score = get_similarity_score(clean_resume, clean_jd)

    matched, missing = get_matched_and_missing_keywords(clean_resume, clean_jd)

    # 🔥 STORE DATA (VERY IMPORTANT)
    st.session_state.resume_text = resume_text
    st.session_state.job_desc = job_desc
    st.session_state.score = score
    st.session_state.matched = matched
    st.session_state.missing = missing

# -------------------------------
# SHOW RESULTS (OUTSIDE BUTTON)
# -------------------------------
if "score" in st.session_state:

    score = st.session_state.score
    matched = st.session_state.matched
    missing = st.session_state.missing
    resume_text = st.session_state.resume_text
    job_desc = st.session_state.job_desc

    st.subheader("📊 Match Score")
    st.metric("Score", f"{score}%")
    st.progress(score / 100)

    # Keywords
    st.subheader("🔑 Keyword Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.write("✅ Matched Keywords")
        st.write(", ".join(list(matched)[:20]) if matched else "None")

    with col2:
        st.write("❌ Missing Keywords")
        st.write(", ".join(list(missing)[:20]) if missing else "None")

    # Skill Gap
    st.subheader("📉 Skill Gap Analysis")

    gaps = get_skill_gap_analysis(clean_text(resume_text), clean_text(job_desc))

    if gaps:
        for skill, count in gaps:
            st.write(f"{skill} (importance: {count})")
    else:
        st.write("No major skill gaps found ✅")

    # -------------------------------
    # AI Suggestions
    # -------------------------------
    st.subheader("🤖 AI Suggestions")

    if api_key:
        response = get_resume_suggestions(
            resume_text,
            job_desc,
            score,
            missing,
            api_key
        )
        st.write(response)
    else:
        st.info("Enter API key")

    # -------------------------------
    # ASK AI (NOW WORKS 🔥)
    # -------------------------------
    st.subheader("💬 Ask AI")

    user_query = st.text_input("Ask something about your resume")

    if st.button("Ask AI"):
        if user_query and api_key:
            chat_response = get_resume_suggestions(
                resume_text,
                user_query,
                score,
                missing,
                api_key
            )
            st.write(chat_response)
        else:
            st.warning("Enter query + API key")

    # -------------------------------
    # DOWNLOAD
    # -------------------------------
    report = f"""
Resume Score: {score}%

Matched Keywords:
{", ".join(matched)}

Missing Keywords:
{", ".join(missing)}
"""

    st.download_button("📥 Download Report", report)