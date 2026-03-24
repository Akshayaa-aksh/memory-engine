from collections import deque

# Store memory per user
user_memory = {}

def add_to_stm(user_id, text):
    if user_id not in user_memory:
        user_memory[user_id] = deque(maxlen=5)  # FIFO limit 5
    
    user_memory[user_id].append(text)

def get_stm(user_id):
    return list(user_memory.get(user_id, []))