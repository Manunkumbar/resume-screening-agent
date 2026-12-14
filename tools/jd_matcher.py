
import re


def normalize_skill(skill: str) -> str:
    return re.sub(r"\s+", " ", skill.strip().lower())


def match_job_description(
    resume_skills: list,
    required_skills: list
) -> dict:
    """
    Compare candidate skills with job requirements.
    """

    if not resume_skills:
        return {
            "success": False,
            "error": "Resume skills cannot be empty."
        }

    if not required_skills:
        return {
            "success": False,
            "error": "Required skills cannot be empty."
        }

    candidate_skills = {
        normalize_skill(skill): skill
        for skill in resume_skills
    }

    requirements = {
        normalize_skill(skill): skill
        for skill in required_skills
    }

    matched_skills = [
        requirements[key]
        for key in requirements
        if key in candidate_skills
    ]

    missing_skills = [
        requirements[key]
        for key in requirements
        if key not in candidate_skills
    ]

    match_percentage = (
        len(matched_skills) / len(requirements)
    ) * 100

    return {
        "success": True,
        "total_required_skills": len(requirements),
        "matched_count": len(matched_skills),
        "missing_count": len(missing_skills),
        "match_percentage": round(match_percentage, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
