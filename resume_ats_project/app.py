from flask import Flask, render_template, request
import os

from utils.pdf_reader import read_pdf
from utils.skill_extractor import extract_skills
from utils.matcher import calculate_match
from utils.selector import select_resume
from models.skill_list import SKILLS, MANDATORY_SKILLS

app = Flask(__name__)

UPLOAD_FOLDER = "resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    resume_file = request.files["resume"]
    job_description = request.form["job_description"]

    resume_path = os.path.join(UPLOAD_FOLDER, resume_file.filename)
    resume_file.save(resume_path)

    resume_text = read_pdf(resume_path)

    match_score = calculate_match(resume_text, job_description)

    resume_skills = extract_skills(resume_text, SKILLS)
    jd_skills = extract_skills(job_description, SKILLS)

    decision = select_resume(
        match_score,
        resume_skills,
        jd_skills,
        MANDATORY_SKILLS
    )

    result = {
        "score": f"{match_score:.2f}",
        "skills": resume_skills,
        "decision": decision
    }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)