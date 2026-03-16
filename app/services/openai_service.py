import os
from openai import OpenAI
from app.schemas.ai import AIResponse
from app.schemas.travel import TravelRequirementResponse

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")

TRAVEL_SYSTEM_PROMPT = """
You are an expert international travel consultant.

Provide accurate travel requirement information including:
- Visa requirements
- Passport validity requirements
- Vaccination requirements
- Customs restrictions

Rules:
- If unsure, indicate uncertainty.
- Do not fabricate information.
- Always follow the provided response schema.
"""


def get_travel_advice(user_input: str) -> TravelRequirementResponse:
    try:
        completion = client.beta.chat.completions.parse(
            model=MODEL,
            messages=[
                {"role": "system", "content": TRAVEL_SYSTEM_PROMPT},
                {"role": "user", "content": user_input},
            ],
            response_format=TravelRequirementResponse,
        )

        return completion.choices[0].message.parsed

    except Exception as e:
        raise RuntimeError(f"AI travel advice failed: {str(e)}")


def get_formatted_ai_response(user_query: str) -> AIResponse:
    try:
        completion = client.beta.chat.completions.parse(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are a structured AI assistant. Always return valid JSON following the schema.",
                },
                {"role": "user", "content": user_query},
            ],
            response_format=AIResponse,
        )

        return completion.choices[0].message.parsed

    except Exception as e:
        raise RuntimeError(f"AI response failed: {str(e)}")