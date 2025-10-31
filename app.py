import io
import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from utils import extract_text_from_pdf, clean_text


st.set_page_config(page_title="Resume Keyword Analyzer", layout="centered")
st.title("Resume Keyword Analyzer — TF-IDF match score")
st.markdown(
    "Upload your resume (PDF) and paste a job description to see a keyword match score and top matching keywords."
)

# Sidebar settings
with st.sidebar:
    st.header("Settings")
    n_top = st.number_input("Top keywords to show", min_value=5, max_value=30, value=10, step=1)
    ngram_min = st.selectbox("TF-IDF ngram min", [1, 2], index=0)
    ngram_max = st.selectbox("TF-IDF ngram max", [1, 2], index=1)


col1, col2 = st.columns(2)
with col1:
    resume_file = st.file_uploader("Upload resume (PDF)", type=["pdf"])
with col2:
    jd_input_type = st.radio("Job description input", ("Paste text", "Upload file (TXT/PDF)"))

jd_text = ""
if jd_input_type == "Paste text":
    jd_text = st.text_area("Paste the job description here", height=200)
else:
    jd_file = st.file_uploader("Upload job description file", type=["txt", "pdf"])
    if jd_file is not None:
        if jd_file.type == "application/pdf":
            jd_bytes = jd_file.read()
            jd_text = extract_text_from_pdf(jd_bytes)
        else:
            jd_text = jd_file.read().decode("utf-8", errors="ignore")

analyze = st.button("Analyze")


def compute_match_score(resume: str, jd: str, ngram_range=(1, 2)):
    if not resume or not jd:
        return 0.0
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=ngram_range)
    docs = [resume, jd]
    tfidf = vectorizer.fit_transform(docs)
    score = cosine_similarity(tfidf[0], tfidf[1])[0][0]
    return float(score * 100), vectorizer, tfidf


def top_keywords_from_jd(vectorizer: TfidfVectorizer, tfidf_matrix, top_n=10):
    # tfidf_matrix is shape (2, n_features). JD is index 1 in our usage.
    import numpy as np

    jd_vec = tfidf_matrix[1].toarray().ravel()
    if jd_vec.sum() == 0:
        return []
    feature_names = vectorizer.get_feature_names_out()
    top_idx = np.argsort(jd_vec)[::-1][:top_n]
    keywords = [(feature_names[i], float(jd_vec[i])) for i in top_idx if jd_vec[i] > 0]
    return keywords


if analyze:
    if resume_file is None:
        st.error("Please upload a resume PDF before analyzing.")
    elif not jd_text or jd_text.strip() == "":
        st.error("Please provide a job description (paste or upload).")
    else:
        # Read and extract resume text
        resume_bytes = resume_file.read()
        resume_text = extract_text_from_pdf(resume_bytes)

        # Clean texts
        resume_clean = clean_text(resume_text)
        jd_clean = clean_text(jd_text)

        st.subheader("Match results")
        score, vectorizer, tfidf = compute_match_score(
            resume_clean, jd_clean, ngram_range=(ngram_min, ngram_max)
        )

        st.metric(label="Match score", value=f"{score:.1f}%")

        # Show top keywords from JD and whether they're in the resume
        keywords = top_keywords_from_jd(vectorizer, tfidf, top_n=n_top)
        if not keywords:
            st.info("Couldn't extract keywords from the job description. Try a longer JD.")
        else:
            rows = []
            resume_set = set(resume_clean.split())
            for kw, weight in keywords:
                present = "Yes" if all(token in resume_set for token in kw.split()) else "No"
                rows.append({"keyword": kw, "jd_weight": round(weight, 4), "in_resume": present})

            df = pd.DataFrame(rows)
            st.subheader("Top job-description keywords")
            st.table(df)

            st.markdown("---")
            st.write(
                "Tip: The score is a rough indicator. It uses TF-IDF on the resume and JD and cosine similarity. "
            )
            st.write("Consider tailoring your resume to include high-weight keywords from the JD where appropriate.")
