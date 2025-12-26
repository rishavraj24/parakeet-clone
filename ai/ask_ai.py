import os
import hashlib
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 🔐 Prevent duplicate credit usage
_last_question_hash = None

def ask_ai(question: str) -> str:
    global _last_question_hash

    if not question or len(question.strip()) < 40:
        return "Question text insufficient. No API call made."

    # 🔒 Hash to avoid duplicate GPT calls
    q_hash = hashlib.md5(question.encode()).hexdigest()
    if q_hash == _last_question_hash:
        return "Same question detected. API call skipped."

    _last_question_hash = q_hash

    system_prompt = """
You are an expert exam solver for UPSC, PSU, SSC, CAT, and technical interviews.

CRITICAL RULES (MANDATORY):
- Questions may be based on a descriptive passage
- ALWAYS use the full passage to infer the answer
- NEVER ask for clarification
- NEVER say "insufficient information"
- Infer masked names like X, Y if clearly identifiable
- Accuracy > verbosity
- If inference is required, state the final answer confidently
- Do NOT hallucinate facts

OUTPUT FORMAT:
- First line: FINAL ANSWER (clear and direct)
- Then 3–4 bullet points justifying it from the passage
"""

    response = client.responses.create(
        model="gpt-4.1",
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ],
        temperature=0.0,          # 🔥 accuracy lock
        max_output_tokens=260
    )

    return response.output_text.strip()


# 🔍 SAFE LOCAL TEST (1 TIME ONLY)
if __name__ == "__main__":
    test_q = """
X Ltd is an Indian public sector company which began its operations in 1953
and became a household name after manufacturing watches with Japanese collaboration in 1961.
By 1971, it also started manufacturing tractors with help from Motokov, Czechoslovakia.
The tractor and watch divisions were closed in 2016.
Which company are we talking about?
"""
    print(ask_ai(test_q))
