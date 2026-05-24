from langgraph.graph import StateGraph, END

from graph.state import AgentState

from graph.nodes import (
    parse_jd_node,
    extract_requirements_node,
    search_resumes_node,
    rank_candidates_node,
    initial_screening_node,
    deep_analysis_node,
    final_recommendation_node,
    generate_report_node,
    human_feedback_node,
    skill_gap_node,
)

from graph.router import (
    routing_after_report
)

workflow = StateGraph(AgentState)

# =====================================================
# NODES
# =====================================================

workflow.add_node(
    "parse_jd",
    parse_jd_node
)

workflow.add_node(
    "extract_requirements",
    extract_requirements_node
)

workflow.add_node(
    "search_resumes",
    search_resumes_node
)

workflow.add_node(
    "rank_candidates",
    rank_candidates_node
)

workflow.add_node(
    "initial_screening",
    initial_screening_node
)

workflow.add_node(
    "deep_analysis",
    deep_analysis_node
)

workflow.add_node(
    "final_recommendation",
    final_recommendation_node
)

workflow.add_node(
    "skill_gap",
    skill_gap_node
)

workflow.add_node(
    "generate_report",
    generate_report_node
)

workflow.add_node(
    "human_feedback",
    human_feedback_node
)

# =====================================================
# ENTRY POINT
# =====================================================

workflow.set_entry_point(
    "parse_jd"
)

# =====================================================
# MAIN FLOW
# =====================================================

workflow.add_edge(
    "parse_jd",
    "extract_requirements"
)

workflow.add_edge(
    "extract_requirements",
    "search_resumes"
)

workflow.add_edge(
    "search_resumes",
    "rank_candidates"
)

workflow.add_edge(
    "rank_candidates",
    "initial_screening"
)

workflow.add_edge(
    "initial_screening",
    "deep_analysis"
)

workflow.add_edge(
    "deep_analysis",
    "final_recommendation"
)

workflow.add_edge(
    "final_recommendation",
    "skill_gap"
)

workflow.add_edge(
    "skill_gap",
    "generate_report"
)

# =====================================================
# AFTER REPORT ROUTING
# =====================================================

workflow.add_conditional_edges(
    "generate_report",
    routing_after_report,
    {
        "human_feedback": "human_feedback",
        "end": END
    }
)

workflow.add_edge(
    "human_feedback",
    END
)

# =====================================================
# COMPILE
# =====================================================

app = workflow.compile()