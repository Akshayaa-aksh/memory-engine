def extract_intent(text):
    text = text.lower()
    
    if any(word in text for word in ["not", "don't", "skip", "tired", "exhausted"]):
        return "avoid"
    
    elif any(word in text for word in ["like", "love", "want", "enjoy"]):
        return "prefer"
    
    return None