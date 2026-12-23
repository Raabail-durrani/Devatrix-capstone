import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv(override=True)

POLICY_DIR = Path("data/policies")
SCORE_THRESHOLD = 0.10
REFUSAL = (
    "I cannot answer that from our policy documents. "
    "Please contact support during support hours."
)


def load_policies():
    policies = []
    for path in sorted(POLICY_DIR.glob("*.md")):
        policies.append({"source": path.stem, "text": path.read_text(encoding="utf-8")})
    return policies


def retrieve(question, policies):
    texts = [p["text"] for p in policies]
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(texts + [question])
    scores = cosine_similarity(matrix[-1], matrix[:-1])[0]
    best_index = int(scores.argmax())
    return policies[best_index], float(scores[best_index])


def answer_question(question):
    policies = load_policies()
    best, score = retrieve(question, policies)
    print(f"Best source: {best['source']} (score {score:.3f})")

    if score < SCORE_THRESHOLD:
        return REFUSAL

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    model = os.getenv("GEMINI_MODEL_ID", "gemini-3.7-flash")
    print(f"Using model: {model}")

    prompt = (
        "Hey Gemini, I am giving you a customer question and one policy document. "
        "Answer the question using only this policy document. "
        "Do not add anything that is not written in it. "
        f"End your answer with the citation [{best['source']}].\n\n"
        f"Policy document:\n{best['text']}\n\n"
        f"Customer question: {question}"
    )
    response = client.models.generate_content(model=model, contents=prompt)
    return response.text


if __name__ == "__main__":
    questions = [
        "How many days does delivery take?",
        "Can I return an item after 20 days?",
        "Do you sell laptops on installment?",
    ]
    for q in questions:
        print("\nQuestion:", q)
        print("Answer:", answer_question(q))