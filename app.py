from flask import Flask, request, render_template
import google.generativeai as genai
import pdfplumber
from dotenv import load_dotenv
import os
load_dotenv()

print("API KEY:", os.getenv("GOOGLE_API_KEY"))


api_key = os.getenv("GOOGLE_API_KEY")
# Configure Gemini
genai.configure(api_key=api_key)
print(api_key)
model = genai.GenerativeModel("gemini-2.5-flash")


app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():

    job_description = request.form["job_desc"]

    # Extract text from uploaded PDF
    resume_text = ""
    pdf_file = request.files.get("resume_file")

    if pdf_file and pdf_file.filename != "":
        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                resume_text += page.extract_text() or ""

    # Check if resume text is empty
    if not resume_text.strip():
        return render_template(
            "index.html",
            result="Please upload a valid PDF resume."
        )

    prompt = f"""
Analyse this resume and return the response EXACTLY in this format:

ATS Score:
[score]

Missing Keywords:
- keyword 1
- keyword 2
- keyword 3

Strengths:
- strength 1
- strength 2
- strength 3

Improvement Tips:
- tip 1
- tip 2
- tip 3
make it look neat and clean

Resume:
{resume_text}

Job Description:
{job_description}
"""

    # Gemini API call
    response = model.generate_content(prompt)

    result = response.text

    return render_template(
        "index.html",
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)