def extract_activity(text):
    text = text.lower()
    
    if "gym" in text or "workout" in text:
        return "gym"
    elif "work" in text or "office" in text:
        return "work"
    elif "sleep" in text:
        return "sleep"
    
    return "general"