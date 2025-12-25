import re

def clean_text(text):
    """
    Cleans raw HTML text extracted from a webpage.
    """
    text = re.sub(r"\s+", " ", text)  # remove extra spaces
    text = re.sub(r"\n+", "\n", text) # normalize new lines
    return text.strip()
