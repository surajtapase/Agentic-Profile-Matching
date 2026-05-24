import re


def extract_requirements(jd):

    jd_lower = jd.lower()

    known_skills = [
        "react",
        "python",
        "sql",
        "rest api",
        "fastapi",
        "django",
        "node.js",
        "javascript",
        "java",
        "spring boot",
        "typescript",
        "angular",
        "vue",
        "docker",
        "kubernetes",
        "aws",
        "mongodb",
        "langchain",
        "langgraph",
        "genai",
        "machine learning"
    ]

    must_have = []

    for skill in known_skills:

        if skill in jd_lower:
            must_have.append(skill)

    experience = ""

    patterns = [
        r"(\d+)\+?\s*(?:year|years|yr|yrs)",
        r"(\d+)\+?\s*experience",
        r"experience\s*[:\-]?\s*(\d+)",
        r"minimum\s*(\d+)\s*(?:year|years|yr|yrs)",
        r"at least\s*(\d+)\s*(?:year|years|yr|yrs)"
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            jd_lower
        )

        if match:

            experience = (
                f"{match.group(1)}+ years"
            )

            break

    return {
        "must_have": must_have,
        "nice_to_have": [],
        "experience": experience
    }