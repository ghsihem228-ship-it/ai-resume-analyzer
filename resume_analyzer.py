import PyPDF2


def extract_text_from_pdf(uploaded_file):
    reader = PyPDF2.PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text


def analyze_resume(text):
    text_lower = text.lower()
    score = 0
    feedback = []

    keywords = [
        "python", "data", "analysis", "machine learning",
        "react", "sql", "excel", "project", "experience",
        "skills", "education"
    ]

    found_keywords = []

    for keyword in keywords:
        if keyword in text_lower:
            score += 8
            found_keywords.append(keyword)

    if len(text.split()) > 200:
        score += 10
    else:
        feedback.append("Resume content looks short. Add more details about projects and experience.")

    if "project" not in text_lower:
        feedback.append("Add a projects section to show practical experience.")

    if "skills" not in text_lower:
        feedback.append("Add a clear skills section.")

    if "education" not in text_lower:
        feedback.append("Add an education section.")

    score = min(score, 100)

    if score >= 80:
        level = "Excellent"
    elif score >= 60:
        level = "Good"
    elif score >= 40:
        level = "Average"
    else:
        level = "Weak"

    return score, level, found_keywords, feedback