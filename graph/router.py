def routing_after_report(state):

    feedback = state.get(
        "feedback",
        ""
    ).lower()

    if "compare" in feedback:
        return "human_feedback"

    if "interview" in feedback:
        return "human_feedback"

    if "why" in feedback:
        return "human_feedback"

    return "end"