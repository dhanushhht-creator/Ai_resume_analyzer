# Ai_resume_analyzer
AI-powered Resume Analyzer built with Flask and Gemini AI. Upload a PDF resume, compare it with a job description, receive ATS scores, keyword analysis, strengths, and personalized improvement suggestions.

# AI Resume Analyzer

A web application that analyzes resumes using Google's Gemini AI.

The user can upload a PDF resume and enter a job description. The application then compares the resume with the job requirements and provides feedback such as an ATS score, missing keywords, strengths, and suggestions for improvement.

## Features

* Upload resumes in PDF format
* Analyze resumes against a job description
* Generate an ATS-style score
* Identify missing keywords
* Highlight strengths in the resume
* Provide improvement suggestions
* Simple and clean user interface

## Built With

* Python
* Flask
* Google Gemini API
* PDFPlumber
* HTML
* CSS

## Project Structure

```text
AIRESUMEANALYSER/
│
├── app.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── .env
└── README.md
```

## Setup

### Clone the repository

```bash
git clone https://github.com/your-username/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### Install dependencies

```bash
pip install flask google-generativeai pdfplumber python-dotenv
```

### Add your API key

Create a `.env` file and add:

```env
GOOGLE_API_KEY=your_api_key_here
```

### Run the project

```bash
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

## How It Works

1. Upload a resume in PDF format.
2. Enter the job description.
3. Click the Analyze button.
4. The application extracts text from the resume.
5. Gemini AI evaluates the resume based on the job description.
6. Results are displayed on the webpage.

## Future Improvements

* Support for DOCX resumes
* Downloadable analysis reports
* Resume improvement suggestions with examples
* User login and resume history
* Better ATS scoring system

## About This Project

I built this project to learn how AI models can be integrated into web applications using Flask. It helped me gain experience with API integration, PDF processing, prompt engineering, and building full-stack AI applications.

## Author

Dhanush T
