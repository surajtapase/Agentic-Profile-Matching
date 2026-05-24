from typing import TypedDict, List, Dict, Any


class AgentState(TypedDict):
    messages: List[Dict]

    job_description: str

    requirements: Dict[str, Any]

    retrieved_candidates: List[Dict]

    ranked_candidates: List[Dict]

    top_10_candidates: List[Dict]

    final_candidates: List[Dict]

    recommendations: List[Dict]

    report: List[Dict]

    skill_gap: List[str]

    comparison: str

    comparison_result: str

    interview_questions: Dict[str, List[str]]

    reasoning: Dict[str, str]

    feedback: str

    current_stage: str