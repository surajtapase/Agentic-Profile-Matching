from graph.workflow import app


def run_agent(job_description):

    initial_state = {
        "messages": [],

        "job_description": job_description,

        "requirements": {},

        "retrieved_candidates": [],

        "ranked_candidates": [],

        "top_10_candidates": [],

        "final_candidates": [],

        "recommendations": [],

        "report": [],

        "skill_gap": [],

        "comparison": "",

        "comparison_result": "",

        "interview_questions": {},

        "reasoning": {},

        "feedback": "",

        "current_stage": ""
    }

    result = app.invoke(
        initial_state
    )

    return result


if __name__ == "__main__":

    jd = """
    Looking for a React developer
    with Python, SQL and REST API
    and 3+ years experience.
    """

    result = run_agent(jd)

    print("\nTOP CANDIDATES:\n")

    for candidate in result.get(
            "ranked_candidates",
            []
    )[:5]:

        print(candidate)

    print("\nREASONING:\n")

    print(
        result.get(
            "reasoning",
            {}
        )
    )