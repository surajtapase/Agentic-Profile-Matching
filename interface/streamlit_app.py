import streamlit as st

from matching_agent import run_agent


st.title("AI Recruitment Agent")


jd = st.text_area(
    "Enter Job Description"
)

if st.button("Find Candidates"):

    result = run_agent(jd)

    st.subheader("Top Candidates")

    for candidate in result["ranked_candidates"][:5]:

        st.write(candidate)

    st.subheader("Reasoning")

    st.write(result["reasoning"])