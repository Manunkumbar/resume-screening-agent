
from tools.resume_parser import extract_resume_text

result = extract_resume_text("sample_resumes/sample_resume.pdf")

if result["success"]:
    print("Resume successfully parsed!")
    print("File:", result["file_name"])
    print("Pages:", result["total_pages"])
    print("\nExtracted Resume Text:\n")
    print(result["resume_text"])
else:
    print("Error:", result["error"])
