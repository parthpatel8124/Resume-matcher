from flask import Flask, request, render_template, send_from_directory
import os
import docx2txt
import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from werkzeug.utils import secure_filename

app = Flask(__name__)

# --- Config ---
app.config['UPLOAD_FOLDER'] = 'uploads'
ALLOWED_EXTENSIONS = {'.pdf', '.docx', '.txt'}

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


# --- Helpers to read files ---
def extract_text_from_pdf(file_path):
    text = ""
    with open(file_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text() or ""
    return text

def extract_text_from_docx(file_path):
    return docx2txt.process(file_path) or ""

def extract_text_from_txt(file_path):
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
        return file.read() or ""

def extract_text(file_path):
    if file_path.lower().endswith('.pdf'):
        return extract_text_from_pdf(file_path)
    elif file_path.lower().endswith('.docx'):
        return extract_text_from_docx(file_path)
    elif file_path.lower().endswith('.txt'):
        return extract_text_from_txt(file_path)
    else:
        return ""


# --- Routes ---
@app.route("/")
def matchresume():
    return render_template('matchresume.html')


@app.route("/about")
def about_page():
    return render_template("about.html")


@app.route("/history")
def history_page():
    # You can later implement DB/file storage of matches
    return render_template("history.html")


@app.route('/matcher', methods=['POST'])
def matcher():
    job_description = request.form.get('job_description', '').strip()
    resume_files = request.files.getlist('resumes')

    if not job_description or not resume_files:
        return render_template('matchresume.html',
                               message="Please upload resumes and enter a job description.")

    original_names = []
    saved_names = []
    resume_texts = []
    name_to_text = {}

    for f in resume_files:
        if not f or not f.filename:
            continue
        ext = os.path.splitext(f.filename)[1].lower()
        if ext not in ALLOWED_EXTENSIONS:
            continue

        safe_name = secure_filename(f.filename)
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], safe_name)
        f.save(save_path)

        txt = extract_text(save_path)

        original_names.append(f.filename)
        saved_names.append(safe_name)
        resume_texts.append(txt)
        name_to_text[safe_name] = txt

    if not resume_texts:
        return render_template('matchresume.html',
                               message="No valid resumes uploaded. Supported: PDF, DOCX, TXT.")

    # TF-IDF
    vectorizer = TfidfVectorizer().fit_transform([job_description] + resume_texts)
    vectors = vectorizer.toarray()

    job_vec = vectors[0]
    resume_vecs = vectors[1:]
    similarities = cosine_similarity([job_vec], resume_vecs)[0]

    # Top 5 matches
    top_indices = similarities.argsort()[-5:][::-1]

    top_rows = []
    for rank, idx in enumerate(top_indices, start=1):
        top_rows.append({
            "rank": rank,
            "display_name": original_names[idx],
            "saved_name": saved_names[idx],
            "score": round(float(similarities[idx]), 2)
        })

    return render_template(
        'matchresume.html',
        message="Top matching resumes:",
        results=top_rows,
        jd=job_description,
        preview_map=name_to_text
    )


@app.route('/download/<path:filename>')
def download_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)


if __name__ == '__main__':
    app.run(debug=True)
