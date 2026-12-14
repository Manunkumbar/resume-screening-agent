
from tools.resume_parser import extract_resume_text
from tools.skill_extractor import extract_skills
from tools.jd_matcher import match_job_description

# Step 1: Extract resume text
resume = extract_resume_text(
    "sample_resumes/sample_resume.pdf"
)

if not resume["success"]:
    print(resume["error"])
    raise SystemExit(1)

# Step 2: Extract candidate skills
skills_result = extract_skills(resume["resume_text"])

if not skills_result["success"]:
    print(skills_result["error"])
    raise SystemExit(1)

# Step 3: Define job requirements
job_requirements = [
    "Python",
    "FastAPI",
    "AWS",
    "Docker",
    "Kafka",
    "Redis"
]

# Step 4: Compare skills
result = match_job_description(
    skills_result["skills"],
    job_requirements
)

# Step 5: Display report
print("\nJOB MATCHING REPORT")
print("===================")

print("Match Percentage:", result["match_percentage"], "%")
print("Matched Skills:", result["matched_skills"])
print("Missing Skills:", result["missing_skills"])
print("Total Required:", result["total_required_skills"])
