from fastapi import FastAPI
from pydantic import BaseModel

from memory.short_term import add_to_stm, get_stm
from memory.semantic import add_to_semantic, search_semantic
from memory.behavioral import update_behavior, get_behavior
from extractor.intent import extract_intent
from extractor.activity import extract_activity

app = FastAPI()

class Input(BaseModel):
    user_id: str
    text: str


@app.post("/add")
def add_interaction(data: Input):
    add_to_stm(data.user_id, data.text)
    
    try:
        add_to_semantic(data.user_id, data.text)
    except:
        pass
    
    try:
        intent = extract_intent(data.text)
        activity = extract_activity(data.text)
        update_behavior(intent, activity)
    except:
        pass
    
    return {"message": "Interaction stored successfully"}


@app.post("/memory")
def get_memory(data: Input):
    stm = get_stm(data.user_id)
    
    try:
        semantic = search_semantic(data.user_id, data.text)
    except:
        semantic = ["Semantic error - temporarily unavailable"]
    
    try:
        behavior = get_behavior()
    except:
        behavior = []
    
    return {
        "short_term_memory": stm,
        "semantic_memory": semantic,
        "behavioral_memory": behavior
    }