# Resume Keyword Analyzer

Simple Streamlit app that compares your resume to a job description using TF-IDF and cosine similarity.

Features
- Upload resume (PDF)
- Paste or upload job description (text or PDF)
- Computes TF-IDF-based match score (0-100%)
- Shows top JD keywords and whether they appear in your resume

Requirements
- Python 3.8+

Install

```powershell
python -m pip install -r requirements.txt
```

Run

```powershell
streamlit run app.py
```

Notes
- The app uses `pdfplumber` for PDF text extraction. Extraction quality depends on how the PDF was created (scanned image PDFs will not extract text unless OCR is applied).
- TF-IDF uses scikit-learn's `TfidfVectorizer(stop_words='english')` with configurable n-grams.

Possible improvements (next steps)
- Add OCR fallback (Tesseract) for scanned PDFs.
- Show matched sentences and highlight keywords inside the resume text.
- Add unit tests for `utils.py`.

Deploying to GitHub + Streamlit Community Cloud
--------------------------------------------
You can deploy this app to Streamlit Community Cloud by pushing this repository to GitHub and connecting it in Streamlit Cloud (https://streamlit.io/cloud). The minimal files required are:

- `app.py` (Streamlit app)
- `utils.py` (PDF extraction + cleaning helpers)
- `requirements.txt` (dependencies)
- `README.md`

Quick Git commands to create a GitHub repo and push from this folder (replace `<your-repo-url>` with your repo URL):

```powershell
git init
git add .
git commit -m "Initial commit: Resume Keyword Analyzer"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

After pushing, go to Streamlit Community Cloud, click "New app", connect your GitHub repo, and select `main` branch and `app.py` as the file to run.

Minimal Heroku / other host startup (Procfile included)
----------------------------------------------------
If you prefer Heroku-like hosts that use a Procfile, this repo includes a `Procfile` with a start command for Streamlit.

Resume blurb (one-liner + short bullets you can paste into your résumé)
-------------------------------------------------------------------
- Resume Keyword Analyzer — Streamlit app that compares a PDF resume to a job description using TF-IDF and cosine similarity to produce a match score (Python, scikit-learn, pdfplumber, Streamlit).

	- Implemented PDF extraction and cleaning, TF-IDF vectorization, and a Streamlit UI for upload and analysis.
	- Achieved a simple, explainable match-scoring baseline suitable for portfolio/demo purposes.

 
