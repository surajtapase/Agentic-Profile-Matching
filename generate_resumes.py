import os
import random

os.makedirs("resumes", exist_ok=True)

skills_pool = [
    "React",
    "Angular",
    "Vue",
    "JavaScript",
    "TypeScript",
    "Python",
    "Java",
    "SQL",
    "MongoDB",
    "Node.js",
    "REST API",
    "AWS",
    "Docker",
    "Kubernetes",
    "LangChain",
    "LangGraph",
    "Machine Learning",
    "GenAI",
    "FastAPI",
    "Django"
]

roles = [
    "Frontend Developer",
    "Backend Developer",
    "Full Stack Developer",
    "Python Developer",
    "React Developer",
    "Software Engineer",
    "AI Engineer",
    "ML Engineer"
]

projects = [
    "E-Commerce Platform",
    "Hospital Management System",
    "Banking Application",
    "Inventory Management System",
    "AI Chatbot",
    "Resume Screening Tool",
    "RAG-based Search System",
    "CRM Application",
    "Learning Management System",
    "Job Matching Platform"
]

for i in range(1, 31):

    name = f"Candidate_{i}"

    experience = random.randint(1, 10)

    selected_skills = random.sample(
        skills_pool,
        k=random.randint(5, 8)
    )

    selected_project = random.choice(projects)

    selected_role = random.choice(roles)

    resume_content = f"""
Name: {name}

Role: {selected_role}

Experience: {experience} Years

Skills:
{', '.join(selected_skills)}

Projects:
- {selected_project}

Education:
Bachelor of Engineering in Computer Science

Summary:
Experienced software professional with expertise in modern web
development, APIs, databases, cloud technologies and software design.
"""

    with open(
            f"resumes/{name}.txt",
            "w",
            encoding="utf-8"
    ) as file:

        file.write(resume_content)

print("30 sample resumes generated successfully.")