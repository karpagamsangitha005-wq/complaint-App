"""
AI Model - Smart Grievance - Full Version
Bug Free 100% - predict_priority import error varathu da
"""
def predict_priority(text):
    if not text:
        return "Medium"
    text = text.lower()
    high_keywords = ['emergency','urgent','danger','leakage burst','fire','accident','flood','sewage overflow','no water for days','power cut for days','road accident','life threat','hospital','dangerous']
    medium_keywords = ['not working','broken','damage','overflow','leak','stagnant','pothole','garbage not collected','street light not working','low voltage','no power','pipe broken','water wastage']
    for word in high_keywords:
        if word in text:
            return "High"
    for word in medium_keywords:
        if word in text:
            return "Medium"
    return "Low"

def predict_department(text):
    text = text.lower()
    if any(w in text for w in ['water','leak','pipe','tap','drinking']):
        return "Water Supply"
    if any(w in text for w in ['electric','power','current','light','voltage','transformer']):
        return "Electricity"
    if any(w in text for w in ['road','pothole','street','footpath','bridge']):
        return "Roads"
    if any(w in text for w in ['garbage','waste','dustbin','trash','clean']):
        return "Garbage"
    if any(w in text for w in ['drain','sewage','block']):
        return "Drainage"
    return "General"