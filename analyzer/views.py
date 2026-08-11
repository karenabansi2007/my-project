from django.shortcuts import render
from .models import Resume
from PyPDF2 import PdfReader


def upload_resume(request):

    if request.method == "POST":

        job_role = request.POST.get("job_role")
        file = request.FILES.get("resume")

        resume = Resume.objects.create(
            user=request.user,
            resume=file
        )

        reader = PdfReader(resume.resume.path)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text

        # Skills According to Job Role

        if job_role == "python":

            skills = [
                "Python",
                "Django",
                "SQL",
                "Git",
                "GitHub",
                "Docker",
                "REST API",
                "Linux",
                "HTML",
                "CSS"
            ]

        elif job_role == "frontend":

            skills = [
                "HTML",
                "CSS",
                "JavaScript",
                "React",
                "Bootstrap",
                "Git",
                "GitHub"
            ]

        elif job_role == "datascience":

            skills = [
                "Python",
                "Pandas",
                "NumPy",
                "Matplotlib",
                "Machine Learning",
                "SQL",
                "Statistics"
            ]

        elif job_role == "java":

            skills = [
                "Java",
                "Spring Boot",
                "Hibernate",
                "SQL",
                "Git",
                "REST API"
            ]

        else:
            skills = []

        # Found Skills

        found_skills = []

        for skill in skills:
            if skill.lower() in text.lower():
                found_skills.append(skill)

        # Missing Skills

        missing_skills = []

        for skill in skills:
            if skill not in found_skills:
                missing_skills.append(skill)

        # ATS Score

        if len(skills) > 0:
            ats_score = int((len(found_skills) / len(skills)) * 100)
        else:
            ats_score = 0

        # Suggestions

        suggestions = []

        for skill in missing_skills:
            suggestions.append(f"Learn {skill}")

        if "Projects" not in text:
            suggestions.append("Add More Projects")

        if "Experience" not in text:
            suggestions.append("Add Internship or Work Experience")

        if "Certification" not in text and "Certifications" not in text:
            suggestions.append("Add Certifications")

        if "GitHub" not in text:
            suggestions.append("Add GitHub Profile Link")

        if "LinkedIn" not in text:
            suggestions.append("Add LinkedIn Profile")

        # Resume Sections

        sections = {
            "Summary": "Summary" in text,
            "Education": "Education" in text,
            "Projects": "Projects" in text,
            "Skills": "Skills" in text,
            "Experience": "Experience" in text,
            "Certifications": "Certification" in text or "Certifications" in text,
            "Languages": "Languages" in text,
        }

        return render(request, "analyzer/result.html", {
            "job_role": job_role,
            "text": text,
            "found_skills": found_skills,
            "missing_skills": missing_skills,
            "ats_score": ats_score,
            "suggestions": suggestions,
            "sections": sections,
        })

    return render(request, "analyzer/upload.html")