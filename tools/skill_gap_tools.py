import re


def analyze_skill_gap(
        candidate,
        requirements
):

    missing_skills = []

    must_have = [
        skill.lower()
        for skill in requirements.get(
            "must_have",
            []
        )
    ]

    resume_text = candidate.get(
        "resume",
        ""
    ).lower()

    for skill in must_have:

        if skill not in resume_text:

            missing_skills.append(
                skill
            )

    return missing_skills