import sys
import os
from dotenv import load_dotenv

load_dotenv()
# print(os.getenv("GEMINI_API_KEY"))

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from matching_agent import run_agent


while True:

    query = input("\nRecruiter Query: ")

    if query.lower() == "exit":
        break

    result = run_agent(query)

    print("\n" + "=" * 60)
    print("FINAL TOP CANDIDATES")
    print("=" * 60)

    for idx, candidate in enumerate(
            result["ranked_candidates"][:5],
            start=1
    ):

        print(f"\n#{idx}")

        print(
            f"Candidate     : "
            f"{candidate['candidate_id']}"
        )

        print(
            f"Experience    : "
            f"{candidate['candidate_experience']} Years"
        )

        print(
            f"Match Score   : "
            f"{candidate['match_score']}"
        )

        if "deep_analysis_score" in candidate:

            print(
                f"Deep Score    : "
                f"{candidate['deep_analysis_score']}"
            )

        print(
            f"Skills        : "
            f"{', '.join(candidate['matched_skills'])}"
        )

    print("\n" + "=" * 60)
    print("REASONING")
    print("=" * 60)

    for candidate_id, reason in result["reasoning"].items():

        print(
            f"\n{candidate_id}"
        )

        print(
            f"→ {reason}"
        )