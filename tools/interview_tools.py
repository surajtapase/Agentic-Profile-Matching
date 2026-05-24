import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_interview_questions(candidate_resume: str):

    prompt = f"""
    Generate technical interview questions based on this resume.

    Include:
    - Technical questions
    - Project-based questions
    - Problem-solving questions

    Resume:
    {candidate_resume}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text