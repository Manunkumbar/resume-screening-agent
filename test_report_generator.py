
from tools.resume_parser import extract_resume_text
from tools.skill_extractor import extract_skills
from tools.jd_matcher import match_job_description
from tools.report_generator import generate_screening_report

# 1. Extract resume
resume = extract_resume_text(
    "sample_resumes/sample_resume.pdf"
)

if not resume["success"]:
    print(resume["error"])
    raise SystemExit(1)

# 2. Extract skills
skills_result = extract_skills(
    resume["resume_text"]
)

# 3. Define job requirements
job_requirements = [
    "Python",
    "FastAPI",
    "AWS",
    "Docker",
    "Kafka",
    "Redis"
]

# 4. Match skills
matching_result = match_job_description(
    skills_result["skills"],
    job_requirements
)

# 5. Generate report
result = generate_screening_report(
    candidate_name="Manu",
    skills_result=skills_result,
    matching_result=matching_result
)

if result["success"]:
    print("\nSCREENING REPORT GENERATED")
    print("===========================")
    print("Report:", result["report_path"])
    print("Match:", result["report"]["match_percentage"], "%")
    print("Missing skills:", result["report"]["missing_skills"])
else:
    print("Error:", result["error"])
