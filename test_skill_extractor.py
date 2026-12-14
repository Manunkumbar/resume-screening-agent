
from tools.resume_parser import extract_resume_text
from tools.skill_extractor import extract_skills

resume = extract_resume_text(
    "sample_resumes/sample_resume.pdf"
)

if not resume["success"]:
    print(resume["error"])
else:
    result = extract_skills(resume["resume_text"])

    print("Skill Extraction Result")
    print("-----------------------")
    print("Total Skills:", result["total_skills"])

    for skill in result["skills"]:
        print("-", skill)
