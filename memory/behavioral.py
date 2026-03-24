from collections import defaultdict

patterns = defaultdict(int)

def update_behavior(intent, activity):
    key = f"{intent}_{activity}"
    patterns[key] += 1

def get_behavior():
    results = []
    
    for key, count in patterns.items():
        intent, activity = key.split("_")
        
        if intent is None:
            continue  # skip useless
        
        if count >= 2:
            results.append({
                "pattern": f"You usually {intent} {activity} when tired",
                "frequency": count,
                "confidence": round(min(1.0, count / 5), 2)
            })
    
    return results