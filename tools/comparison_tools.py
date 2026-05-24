import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def compare_candidates(candidates):

    prompt = f"""
    Compare these candidates side by side.

    Include:
    - Skills
    - Experience
    - Strengths
    - Weaknesses
    - Final Recommendation

    Candidates:
    {candidates}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text