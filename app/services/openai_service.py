import os
from openai import OpenAI
from app.schemas.ai import AIResponse

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# from openai import OpenAI
from app.schemas.travel import TravelRequirementResponse

# client = OpenAI()

def get_travel_advice(user_input: str) -> TravelRequirementResponse:
    completion = client.beta.chat.completions.parse(
        model="gpt-4o-2024-08-06",
        messages=[
            {"role": "system", "content": "You are a professional travel consultant. Provide accurate, structured information for international travel."},
            {"role": "user", "content": user_input},
        ],
        response_format=TravelRequirementResponse,
    )
    return completion.choices[0].message.parsed

def get_formatted_ai_response(user_query: str) -> AIResponse:
    completion = client.beta.chat.completions.parse(
        model="gpt-4o-2024-08-06", # Ensure you use a model that supports structured outputs
        messages=[
            {"role": "system", "content": "You are a helpful assistant. Always return structured JSON."},
            {"role": "user", "content": user_query},
        ],
        response_format=AIResponse, # This forces the schema!
    )
    
    return completion.choices[0].message.parsed