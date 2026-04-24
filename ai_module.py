import os
from anthropic import Anthropic
from dotenv import load_dotenv

# Load environment variables (for local dev)
load_dotenv()

# Streamlit might have it in secrets
def get_anthropic_client(st_secrets=None):
    api_key = None
    if st_secrets and "ANTHROPIC_API_KEY" in st_secrets:
        api_key = st_secrets["ANTHROPIC_API_KEY"]
    else:
        api_key = os.getenv("ANTHROPIC_API_KEY")
        
    if not api_key or api_key == "your_anthropic_api_key_here":
        return None
    return Anthropic(api_key=api_key)

def generate_ai_answer(question_text, marks, client):
    """
    Generates an answer structured for RTMNU exam pattern.
    """
    if not client:
        return "⚠️ Anthropic API key is not configured. This is a placeholder model answer."
        
    prompt = f"""
    You are an expert professor for RTMNU (Rashtrasant Tukadoji Maharaj Nagpur University).
    Please provide a structured, point-wise answer for the following question, suitable for a {marks}-mark question in an engineering/science exam.
    Question: {question_text}
    """
    try:
        response = client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=1000,
            temperature=0.3,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return response.content[0].text
    except Exception as e:
        return f"Error connecting to AI: {e}"

def generate_study_plan(subjects, exam_date, weak_topics, client):
    if not client:
        return "⚠️ Anthropic API key is not configured. Setup API key to view your personalized study plan."
        
    prompt = f"""
    Generate a personalized daily study plan and revision strategy.
    Exam Date: {exam_date}
    Subjects: {subjects}
    Weak Topics: {weak_topics}
    Format the output in clean Markdown with daily schedules and actionable tips.
    """
    try:
        response = client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=1500,
            temperature=0.5,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return response.content[0].text
    except Exception as e:
        return f"Error connecting to AI: {e}"

def chat_assistant(messages, client):
    if not client:
        yield "⚠️ Anthropic API key not found. Please configure it to use the AI assistant."
        return

    # Filter messages to match anthropic expected format (role: user/assistant, content: text)
    formatted_messages = []
    for m in messages:
        if m["role"] in ["user", "assistant"]:
            formatted_messages.append({
                "role": m["role"],
                "content": m["content"]
            })

    # Prepend system-like prompt in the first user message if needed, or just let it flow.
    if len(formatted_messages) > 0 and formatted_messages[0]["role"] == "user":
        formatted_messages[0]["content"] = "You are an RTMNU Exam Helper Assistant. Answer queries based on RTMNU syllabus.\n" + formatted_messages[0]["content"]

    try:
        with client.messages.stream(
            model="claude-3-haiku-20240307",
            max_tokens=1000,
            messages=formatted_messages
        ) as stream:
            for text in stream.text_stream:
                yield text
    except Exception as e:
        yield f"Error: {e}"
