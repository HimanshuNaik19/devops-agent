
def get_llm():
    """
    Returns a configured LLM instance.
    """
    from langchain_google_genai import ChatGoogleGenerativeAI
    import os

    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY environment variable not set.")
    
    return ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=api_key)
