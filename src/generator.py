from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_response(query, persona, context):

    if persona == "Technical Expert":
        style = """
        Give a detailed technical explanation.
        Include root cause analysis.
        Include troubleshooting steps.
        """

    elif persona == "Business Executive":
        style = """
        Keep response concise.
        Focus on business impact.
        Mention resolution guidance.
        """

    else:
        style = """
        Be empathetic.
        Use simple language.
        Give clear action steps.
        """

    prompt = f"""
    Persona: {persona}

    Style:
    {style}

    Context:
    {context}

    Answer ONLY using the context provided.

    If information is unavailable, say:
    'Information not available in the knowledge base.'

    User Question:
    {query}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text