from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key=os.getenv("OPENAI_API_KEY")
client=OpenAI(api_key=api_key)
app=FastAPI()

class FinancialRequest(BaseModel):
    message:str


@app.get("/")
def home():
    return{
        "message": "AI Financial advisor app is running"
    }


@app.post("/post")
def financialAdvisor(request:FinancialRequest):
        user_message=request.message
        response=client.chat.completions.create(
             model="gpt-4.1-nano",
             messages=[
                   {
                "role": "system",

                "content": """
You are an expert AI Financial Advisor.

Your responsibilities:
- Help users save money
- Help users build budgets
- Explain investing simply
- Suggest practical financial improvements
- Give structured financial guidance

Rules:
- Never promise guaranteed returns
- Never encourage risky investing
- Keep explanations simple
- Be practical and actionable
"""
                    },

                {
                "role": "user", 
                "content" : user_message
                }
            ]
)
        ai_response = response.choices[0].message.content
   
        return{
            "user_message": user_message,
            "ai_response": ai_response
        }