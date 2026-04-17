import requests

API_URL = "https://api.groq.com/openai/v1/chat/completions"

def get_resume_suggestions(
    resume_text,
    job_description,
    match_score,
    missing_keywords,
    api_key,
):
    prompt = f"""
You are an expert resume coach.

Match Score: {match_score}%
Missing Keywords: {", ".join(list(missing_keywords)[:20])}

Resume:
{resume_text[:2000]}

Job Description:
{job_description[:1500]}

Give:
1. Overall Assessment
2. Missing Skills
3. Improvements
4. Interview Questions
"""

    headers = {
        "Authorization": f"Bearer {api_key.strip()}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "llama-3.1-8b-instant",   # ✅ FINAL WORKING MODEL
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    try:
        response = requests.post(API_URL, headers=headers, json=data, timeout=30)
        result = response.json()

        if "choices" in result:
            return result["choices"][0]["message"]["content"]
        else:
            return f"❌ API Error:\n{result}"

    except Exception as e:
        return f"❌ Error: {str(e)}"