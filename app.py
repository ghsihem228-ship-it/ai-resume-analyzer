import streamlit as st
from resume_analyzer import extract_text_from_pdf, analyze_resume

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume PDF and get an ATS-style score with improvement suggestions.")

uploaded_file = st.file_uploader("Upload Resume PDF", type=["pdf"])

if uploaded_file is not None:
    text = extract_text_from_pdf(uploaded_file)
    score, level, found_keywords, feedback = analyze_resume(text)

    st.subheader("📊 Resume Score")
    st.metric("ATS Score", f"{score}/100")
    st.progress(score / 100)

    if level == "Excellent":
        st.success(f"Level: {level}")
    elif level == "Good":
        st.info(f"Level: {level}")
    elif level == "Average":
        st.warning(f"Level: {level}")
    else:
        st.error(f"Level: {level}")

    st.subheader("✅ Detected Keywords")
    if found_keywords:
        st.write(", ".join(found_keywords))
    else:
        st.write("No important keywords detected.")

    st.subheader("💡 Improvement Suggestions")
    if feedback:
        for item in feedback:
            st.write(f"- {item}")
    else:
        st.write("Your resume looks strong.")

    with st.expander("Extracted Resume Text"):
        st.write(text)