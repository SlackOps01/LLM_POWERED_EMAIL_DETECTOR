import os
from openai import OpenAI
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from enum import Enum

class Category(str, Enum):
    malicious = "malicious"
    benign = "benign"

class ThreatResponse(BaseModel):
    summary: str
    recommendation: str = Field(..., description="Give a recommendation on what the user should do to fix the mail threat, e.g delete email, ignore or report to sys admin")
    category: Category
    threat_score: float



load_dotenv()

AI_API_KEY = os.getenv("AI_API_KEY_2")


def get_threat_data(data: str):
    data.encode("utf-8", errors="replace")
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=AI_API_KEY
    )

    completions = client.chat.completions.parse(
        model="microsoft/mai-ds-r1:free",
        messages=[
            {
                "role":"system",
                "content":"You are a helpful ai assistant, that scores emails based on severity" 
            },
            {
                "role":"user",
                "content":f"This is the sample email file: {data}"
            }
        ],
        response_format=ThreatResponse
    )

    response = completions.choices[0].message.parsed
    return response

