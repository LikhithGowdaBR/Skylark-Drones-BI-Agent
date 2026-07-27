import os
import google.generativeai as genai
from dotenv import load_dotenv


load_dotenv()


genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)


model = genai.GenerativeModel(
    "gemini-1.5-flash"
)


def generate_answer(question, business_data):


    prompt = f"""

You are a Business Intelligence assistant for company executives.

Analyze the business data and answer the question.

Give:
1. Key metrics
2. Important insights
3. Risks
4. Recommendations


Business Data:

{business_data}


Question:

{question}

"""


    response = model.generate_content(prompt)


    return response.text