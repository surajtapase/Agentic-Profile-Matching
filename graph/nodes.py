import re

from tools.requirement_tools import extract_requirements
from tools.rag_tools import search_resumes
from tools.comparison_tools import compare_candidates
from tools.interview_tools import generate_interview_questions
from tools.skill_gap_tools import analyze_skill_gap


# =====================================================
# PARSE JOB DESCRIPTION
# =====================================================

def parse_jd_node(state):

    state["current_stage"] = "jd_parsed"

    return state


# =====================================================
# EXTRACT REQUIREMENTS
# =====================================================

def extract_requirements_node(state):

    jd = state["job_description"]

    requirements = extract_requirements(jd)

    print("\n=== EXTRACTED REQUIREMENTS ===")

    print(
        f"Must Have Skills : "
        f"{requirements.get('must_have', [])}"
    )

    print(
        f"Nice To Have     : "
        f"{requirements.get('nice_to_have', [])}"
    )

    print(
        f"Experience       : "
        f"{requirements.get('experience', 'Not Specified')}"
    )

    state["requirements"] = requirements
    state["current_stage"] = "requirements_extracted"

    return state


# =====================================================
# SEARCH RESUMES
# =====================================================

def search_resumes_node(state):

    requirements = state["requirements"]

    query_parts = []

    query_parts.extend(
        requirements.get("must_have", [])
    )

    query_parts.extend(
        requirements.get("nice_to_have", [])
    )

    query = " ".join(query_parts)

    if not query:
        query = "software developer"

    print("\n=== SEARCH QUERY ===")
    print(query)

    candidates = search_resumes(query)

    print(
        f"\nRetrieved "
        f"{len(candidates)} candidate resumes"
    )

    state["retrieved_candidates"] = candidates
    state["current_stage"] = "resumes_retrieved"

    return state


# =====================================================
# RANK CANDIDATES
# =====================================================

def rank_candidates_node(state):

    candidates = state["retrieved_candidates"]

    requirements = state["requirements"]

    must_have_skills = [
        skill.lower()
        for skill in requirements.get(
            "must_have",
            []
        )
    ]

    nice_to_have_skills = [
        skill.lower()
        for skill in requirements.get(
            "nice_to_have",
            []
        )
    ]

    min_experience = 0

    experience_text = requirements.get(
        "experience",
        ""
    )

    digits = "".join(
        ch for ch in experience_text
        if ch.isdigit()
    )

    if digits:
        min_experience = int(digits)

    ranked_candidates = []

    for candidate in candidates:

        resume_text = candidate[
            "resume"
        ].lower()

        candidate_experience = 0

        exp_match = re.search(
            r"experience:\s*(\d+)",
            resume_text
        )

        if exp_match:
            candidate_experience = int(
                exp_match.group(1)
            )

        # Experience Filter
        if (
                min_experience > 0 and
                candidate_experience < min_experience
        ):
            continue

        match_score = 0

        matched_skills = set()

        matched_nice_skills = []

        # Must Have Skills
        for skill in must_have_skills:

            if skill in resume_text:

                match_score += 20

                matched_skills.add(
                    skill
                )

        # Nice To Have Skills
        for skill in nice_to_have_skills:

            if skill in resume_text:

                match_score += 10

                matched_nice_skills.append(
                    skill
                )

        matched_must_have_count = len(
            matched_skills
        )

        required_must_have_count = len(
            must_have_skills
        )

        # Reject if no mandatory skill matched
        # if (
        #         required_must_have_count > 0
        #         and matched_must_have_count == 0
        # ):
        #     continue

        # Uncomment for strict matching
        #
        if (
            matched_must_have_count
            < required_must_have_count
        ):
            continue

        # Experience Score
        if candidate_experience >= min_experience:

            match_score += 30

            extra_years = (
                    candidate_experience -
                    min_experience
            )

            match_score += min(
                extra_years * 2,
                20
            )

        # Semantic Similarity Bonus
        semantic_bonus = max(
            0,
            (2 - candidate["score"]) * 10
        )

        match_score += semantic_bonus

        candidate["match_score"] = round(
            match_score,
            2
        )

        candidate[
            "candidate_experience"
        ] = candidate_experience

        candidate[
            "matched_skills"
        ] = list(
            matched_skills
        )

        candidate[
            "matched_nice_skills"
        ] = matched_nice_skills

        ranked_candidates.append(
            candidate
        )

    ranked_candidates.sort(
        key=lambda x: x["match_score"],
        reverse=True
    )

    print(
        "\n=== CANDIDATE RANKING ==="
    )

    for index, candidate in enumerate(
            ranked_candidates[:5],
            start=1
    ):

        print(
            f"{index}. "
            f"{candidate['candidate_id']} "
            f"(Score: {candidate['match_score']}, "
            f"Experience: {candidate['candidate_experience']} yrs)"
        )

    state["ranked_candidates"] = (
        ranked_candidates
    )

    state["current_stage"] = (
        "candidates_ranked"
    )

    return state


# =====================================================
# ROUND 1 SCREENING
# =====================================================

def initial_screening_node(state):

    print("\n=== INITIAL SCREENING DEBUG ===")

    print(
        "ranked_candidates exists:",
        "ranked_candidates" in state
    )

    print(
        "ranked count:",
        len(
            state.get(
                "ranked_candidates",
                []
            )
        )
    )

    candidates = state.get(
        "ranked_candidates",
        []
    )

    top_10 = candidates[:10]

    state["top_10_candidates"] = top_10

    print(
        "top_10 count:",
        len(top_10)
    )

    state["current_stage"] = (
        "initial_screening"
    )

    return state

# =====================================================
# ROUND 2 DEEP ANALYSIS
# =====================================================

def deep_analysis_node(state):

    candidates = state.get(
        "top_10_candidates",
        []
    )

    if not candidates:

        print(
            "\nNo candidates available "
            "for deep analysis."
        )

        state["final_candidates"] = []

        state["current_stage"] = (
            "deep_analysis"
        )

        return state

    print("\n=== ROUND 2 DEEP ANALYSIS ===")

    for candidate in candidates:

        # Skill bonus
        skill_bonus = (
                len(
                    candidate["matched_skills"]
                ) * 10
        )

        # Experience bonus
        experience_bonus = min(
            candidate[
                "candidate_experience"
            ] * 2,
            20
        )

        deep_score = (
                candidate["match_score"]
                + skill_bonus
                + experience_bonus
        )

        candidate[
            "deep_analysis_score"
        ] = min(
            round(deep_score, 2),
            100
        )

    candidates.sort(
        key=lambda x: x[
            "deep_analysis_score"
        ],
        reverse=True
    )

    state["final_candidates"] = candidates

    for index, candidate in enumerate(
            candidates[:5],
            start=1
    ):

        print(
            f"{index}. "
            f"{candidate['candidate_id']} "
            f"(Deep Score: "
            f"{candidate['deep_analysis_score']}, "
            f"Skills: "
            f"{len(candidate['matched_skills'])}, "
            f"Experience: "
            f"{candidate['candidate_experience']} yrs)"
        )

    state["current_stage"] = (
        "deep_analysis"
    )

    return state

# =====================================================
# FINAL RECOMMENDATION
# =====================================================

def final_recommendation_node(state):

    candidates = state.get(
        "final_candidates",
        []
    )

    if not candidates:

        print(
            "\nNo candidates available "
            "for final recommendation."
        )

        state["recommendations"] = []

        return state

    print(
        "\n=== FINAL RECOMMENDATIONS ==="
    )

    recommendations = []

    for candidate in candidates:

        score = candidate[
            "deep_analysis_score"
        ]

        if score >= 80:
            decision = "Hire"

        elif score >= 60:
            decision = "Strong Consider"

        else:
            decision = "Consider"

        recommendations.append({
            "candidate_id":
                candidate["candidate_id"],
            "decision":
                decision,
            "score":
                score
        })

        print(
            f"{candidate['candidate_id']} "
            f"-> {decision} "
            f"(Score: {score})"
        )

    state["recommendations"] = (
        recommendations
    )

    state["current_stage"] = (
        "recommendation_complete"
    )

    return state


# =====================================================
# REPORT
# =====================================================

def generate_report_node(state):

    ranked = state.get(
        "final_candidates",
        state["ranked_candidates"]
    )

    reasoning = {}
    detailed_report = []

    print("\n" + "=" * 60)
    print("TOP MATCHED CANDIDATES")
    print("=" * 60)

    for index, candidate in enumerate(
            ranked[:5],
            start=1
    ):

        recommendation = (
            "Strong Match"
            if candidate.get(
                "deep_analysis_score",
                candidate["match_score"]
            ) >= 70
            else "Consider"
        )

        report = {
            "candidate_id":
                candidate["candidate_id"],
            "match_score":
                candidate["match_score"],
            "experience":
                candidate["candidate_experience"],
            "recommendation":
                recommendation
        }

        detailed_report.append(
            report
        )

        reasoning[
            candidate["candidate_id"]
        ] = (
            f"Skills: "
            f"{', '.join(candidate['matched_skills']) or 'None'} | "
            f"Experience: "
            f"{candidate['candidate_experience']} years | "
            f"Score: "
            f"{candidate['match_score']}"
        )

        print(
            f"\n#{index}"
        )

        print(
            f"Candidate      : "
            f"{candidate['candidate_id']}"
        )

        print(
            f"Experience     : "
            f"{candidate['candidate_experience']} years"
        )

        print(
            f"Matched Skills : "
            f"{', '.join(candidate['matched_skills']) or 'None'}"
        )

        print(
            f"Match Score    : "
            f"{candidate['match_score']}"
        )

        print(
            f"Recommendation : "
            f"{recommendation}"
        )

    print("\n" + "=" * 60)

    state["reasoning"] = reasoning
    state["report"] = detailed_report

    state["current_stage"] = (
        "report_generated"
    )

    return state


# =====================================================
# HUMAN FEEDBACK
# =====================================================

def human_feedback_node(state):

    feedback = state.get(
        "feedback",
        ""
    ).lower()

    if not feedback:
        return state

    if "compare" in feedback:

        top_candidates = [
            candidate["candidate_id"]
            for candidate in
            state["ranked_candidates"][:3]
        ]

        state["comparison"] = (
            compare_candidates(
                top_candidates
            )
        )

    elif "interview" in feedback:

        top_candidate = (
            state["ranked_candidates"][0]
            ["candidate_id"]
        )

        state[
            "interview_questions"
        ] = generate_interview_questions(
            top_candidate
        )

    state["current_stage"] = (
        "feedback_processed"
    )

    return state

def skill_gap_node(state):

    candidates = state.get(
        "ranked_candidates",
        []
    )

    if not candidates:

        state["skill_gap"] = []

        print(
            "\n=== SKILL GAP ANALYSIS ==="
        )

        print(
            "No candidate available."
        )

        return state

    candidate = candidates[0]

    gaps = analyze_skill_gap(
        candidate,
        state["requirements"]
    )

    state["skill_gap"] = gaps

    print(
        "\n=== SKILL GAP ANALYSIS ==="
    )

    print(gaps)

    return state