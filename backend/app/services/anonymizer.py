import re

def anonymize(text):
    text = re.sub(r"https?://\S+", "<url>", text)
    text = re.sub(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b", "<email>", text)
    text = re.sub(r"(\+?254|0)[17]\d{8}", "<phone>", text)
    return re.sub(r"(?<!\w)@\w+", "@user", text)
