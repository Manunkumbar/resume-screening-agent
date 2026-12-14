
import re


TECHNICAL_SKILLS = [
    "Python",
    "Golang",
    "Java",
    "FastAPI",
    "Flask",
    "Django",
    "Gin",
    "PostgreSQL",
    "MySQL",
    "MongoDB",
    "Redis",
    "Kafka",
    "AWS",
    "Azure",
    "GCP",
    "Docker",
    "Kubernetes",
    "Git",
    "REST APIs",
    "Microservices",
    "Airflow",
    "PySpark",
    "BigQuery",
    "LangChain",
    "LangGraph",
    "Machine Learning",
    "Generative AI",
    "SQL"
]


def extract_skills(resume_text: str) -> dict:
    """
    Extract technical skills from resume text.
    """

    if not resume_text or not resume_text.strip():
        return {
            "success": False,
            "error": "Resume text cannot be empty."
        }

    found_skills = []

    normalized_text = resume_text.lower()

    for skill in TECHNICAL_SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, normalized_text):
            found_skills.append(skill)

    return {
        "success": True,
        "total_skills": len(found_skills),
        "skills": found_skills
    }
