# Resume Matcher

A web application that matches uploaded resumes to a job description using TF-IDF and cosine similarity. Upload multiple resumes (PDF, DOCX, TXT), and get the top matches ranked by relevance. Preview, download, and highlight keywords in resumes.

## Features

- Bulk upload of resumes (PDF, DOCX, TXT)
- Paste or enter a job description
- AI-powered matching using TF-IDF and cosine similarity
- Ranks and displays top 5 matching resumes
- Resume preview with keyword highlighting
- Download matched resumes
- Simple, modern web UI (Bootstrap 5)


## Output Screenshots

### Input Example
![Input Example](sample%20resumes//input.png)

### Result Example
![Result Example](sample%20resumes//result.png)

### About Page
![About Page](sample%20resumes//about.png)

## Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

1. Clone the repository:
    ```sh
    git clone <repo-url>
    cd "Resume matcher"
    ```

2. Install dependencies:
    ```sh
    pip install -r requirements.txt
    ```

### Running Locally

```sh
python main.py
```

- Open [http://localhost:5000](http://localhost:5000) in your browser.

### Deployment

- For production, use Gunicorn as specified in the `Procfile`:
    ```sh
    gunicorn main:app --bind 0.0.0.0:$PORT
    ```

## Project Structure

```
Resume matcher/
├── main.py
├── requirements.txt
├── Procfile
├── .gitignore
├── templates/
│   ├── matchresume.html
│   └── about.html
├── sample resumes/
│   └── ... (sample resume files)
├── uploads/
└── README.md
```

## Technology Stack

- Python, Flask
- scikit-learn
- docx2txt, PyPDF2
- Bootstrap 5

## Usage

1. Go to the dashboard.
2. Paste the job description.
3. Upload one or more resumes.
4. Click "Match Resumes".
5. View, preview, and download the top matches.

## License

MIT License

---

*Created for educational and demonstration purposes.*