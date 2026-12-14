
import re

from ibm_watsonx_orchestrate.agent_builder.tools import tool


TECHNICAL_SKILLS = [
    "Python", "Golang", "Java",
    "FastAPI", "Flask", "Django",
    "Gin", "PostgreSQL", "MySQL",
    "MongoDB", "Redis", "Kafka",
    "AWS", "Azure", "GCP",
    "Docker", "Kubernetes", "Git",
    "REST APIs", "Microservices",
    "Airflow", "PySpark", "BigQuery",
    "LangChain", "LangGraph",
    "Machine Learning", "Generative AI", "SQL"
]


def extract_skills(text: str) -> list:
    found = []

    for skill in TECHNICAL_SKILLS:
        pattern = (
            r"(?<!\w)" +
            re.escape(skill.lower()) +
            r"(?!\w)"
        )

        if re.search(pattern, text.lower()):
            found.append(skill)

    return found


@tool
def screen_candidate(
    resume_text: str,
    job_description: str
) -> dict:
    """
    Screen a candidate against a job description.

    Extract technical skills from the resume and job description,
    calculate the matching percentage, and identify missing skills.

    Args:
        resume_text: Complete extracted text from the candidate's resume.
        job_description: Full job description containing required skills.

    Returns:
        Structured candidate screening results.
    """

    if not resume_text.strip():
        return {"success": False, "error": "Resume text is empty."}

    if not job_description.strip():
        return {"success": False, "error": "Job description is empty."}

    candidate_skills = extract_skills(resume_text)
    required_skills = extract_skills(job_description)

    if not required_skills:
        return {
            "success": False,
            "error": "No supported technical skills found in job description."
        }

    matched_skills = [
        skill for skill in required_skills
        if skill in candidate_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in candidate_skills
    ]

    match_percentage = round(
        len(matched_skills) / len(required_skills) * 100,
        2
    )

    return {
        "success": True,
        "candidate_skills": candidate_skills,
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "total_required_skills": len(required_skills),
        "matched_count": len(matched_skills),
        "match_percentage": match_percentage,
        "screening_observation": (
            "Meets the configured skill criteria."
            if match_percentage >= 70
            else "Some required skills are missing. "
                 "Further review is recommended."
        )
    }
