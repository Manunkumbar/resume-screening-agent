
from pathlib import Path
from pypdf import PdfReader


def extract_resume_text(file_path: str) -> dict:
    """
    Extract text from a PDF resume.

    Args:
        file_path: Path to the candidate's PDF resume.

    Returns:
        Dictionary containing extracted resume text.
    """

    resume_path = Path(file_path)

    if not resume_path.exists():
        return {
            "success": False,
            "error": f"Resume file not found: {file_path}"
        }

    if resume_path.suffix.lower() != ".pdf":
        return {
            "success": False,
            "error": "Only PDF files are supported."
        }

    try:
        reader = PdfReader(str(resume_path))

        extracted_pages = []

        for page in reader.pages:
            page_text = page.extract_text() or ""
            extracted_pages.append(page_text)

        resume_text = "\n".join(extracted_pages).strip()

        if not resume_text:
            return {
                "success": False,
                "error": "No readable text found in PDF."
            }

        return {
            "success": True,
            "file_name": resume_path.name,
            "total_pages": len(reader.pages),
            "resume_text": resume_text
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }
