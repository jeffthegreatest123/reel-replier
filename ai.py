import os
API_KEY = os.getenv("DEEPSPOKE_API_KEY")
def summarize_reel(reel):
    """
    Generate a concise natural language summary of a reel.
    """
    caption = reel.get("caption", "")
    return f"The reel captures a moment where where {caption}."

def generate_reply(summary):
    """
    Generate a short, context-aware reply based on the summary.
    """
    if "funny" in summary.lower():
        return "ok that was actually pretty funny"
    return "lol"
