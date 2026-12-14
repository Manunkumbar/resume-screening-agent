
from datetime import datetime
import json
from pathlib import Path


def generate_screening_report(
    candidate_name: str,
    skills_result: dict,
    matching_result: dict
) -> dict:
    """
    Generate and save a candidate screening report.
    """

    if not skills_result.get("success"):
        return {
            "success": False,
            "error": "Invalid skill extraction result."
        }

    if not matching_result.get("success"):
        return {
            "success": False,
            "error": "Invalid job matching result."
        }

    match_percentage = matching_result["match_percentage"]

    report = {
        "candidate_name": candidate_name,
        "generated_at": datetime.now().isoformat(),
        "candidate_skills": skills_result["skills"],
        "match_percentage": match_percentage,
        "matched_skills": matching_result["matched_skills"],
        "missing_skills": matching_result["missing_skills"],
        "total_required_skills": matching_result[
            "total_required_skills"
        ],
        "screening_observation": (
            "Meets the configured skill criteria."
            if match_percentage >= 70
            else "Some required skills are missing. "
                 "Further review is recommended."
        )
    }

    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    safe_name = "".join(
        c for c in candidate_name
        if c.isalnum() or c in ("-", "_")
    ).strip()

    if not safe_name:
        safe_name = "candidate"

    file_path = reports_dir / f"{safe_name}_report.json"

    try:
        file_path.write_text(
            json.dumps(report, indent=4),
            encoding="utf-8"
        )

        return {
            "success": True,
            "report_path": str(file_path),
            "report": report
        }

    except OSError as error:
        return {
            "success": False,
            "error": str(error)
        }
