import os
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def explain_issue(code_snippet, issue):
    prompt = f"""
You are a senior software engineer reviewing a pull request.

Code:
{code_snippet}

Issue detected:
{issue}

Explain:
- Why this is a problem
- What risk it introduces
- How to fix it
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        return response.choices[0].message.content

    except OpenAIError:
        return f"""
{issue}

Explanation:
This issue can lead to security or performance problems.
It is recommended to refactor the code using safer alternatives
and follow best practices.
"""
