def categorize_summary(summary):
    categories = {
        "Stress": ["stress", "anxiety", "overwhelm", "panic"],
        "Focus": ["focus", "concentration", "distraction", "attention"],
        "Burnout": ["burnout", "exhaustion", "fatigue", "depression"],
        "Mindfulness": ["mindfulness", "meditation", "calm", "breath", "self-awareness"]
    }
    for category, keywords in categories.items():
        if any(word.lower() in summary.lower() for word in keywords):
            return category
    return "Other"
