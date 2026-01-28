import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---------------- AI Feedback After Quiz ----------------
def ai_feedback(topic, score, weak_topics, strong_topics):
    prompt = f"""
You are an expert teacher.

Student has completed a quiz.

Topic: {topic}
Score: {score}
Weak Topics: {weak_topics}
Strong Topics: {strong_topics}

Give personalized feedback.
Explain mistakes gently and suggest how to improve.
Use simple language.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are a friendly AI tutor."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


# ---------------- AI Personalized Explanation ----------------
def explain_topic(topic, profile):
    style = "with examples and simple language" if topic in profile["weak"] else "brief and concise"

    prompt = f"""
Explain the topic '{topic}' {style}.
Keep it beginner friendly.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are a helpful AI tutor."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


# ---------------- AI Question Generator (Structured) ----------------
def generate_questions(topic, difficulty="easy"):
    prompt = f"""
Generate 3 {difficulty} multiple-choice questions on {topic}.
Return the output strictly in JSON format like this:

[
  {{
    "question": "text",
    "options": ["A", "B", "C", "D"],
    "answer": "correct option text"
  }}
]

Do not include explanations.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are an exam generator AI."},
            {"role": "user", "content": prompt}
        ]
    )

    return json.loads(response.choices[0].message.content)
# ---------------- Natural Language Tutor ----------------
def ask_ai_tutor(question, topic, profile):
    prompt = f"""
You are an expert personal tutor.

Student profile:
Weak topics: {profile['weak']}
Strong topics: {profile['strong']}

Current topic: {topic}

Student question:
{question}

Answer clearly, simply, and in a teaching style.
If topic is weak, explain slowly with examples.
If topic is strong, be concise and advanced.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are a helpful AI tutor."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
