# SMART GOVERNMENT GRIEVANCE - ADVANCED AI ENGINE
# Professional AI Classification System - Version 2.0

import re

# DEPARTMENT MAPPING - 20 Departments
DEPARTMENT_MAP = {
    "Water Supply": "Chennai Metro Water Supply and Sewerage Board (CMWSSB)",
    "Drinking Water": "CMWSSB - Drinking Water Division",
    "Drainage & Sewerage": "Greater Chennai Corporation - Drainage Dept",
    "Road Damage": "Greater Chennai Corporation - Roads & Infrastructure",
    "Garbage & Sanitation": "GCC - Solid Waste Management Department",
    "Electricity & Power": "TANGEDCO - Electricity Board",
    "Street Light": "GCC - Electrical Maintenance Department",
    "Public Health & Hospital": "Health & Family Welfare Department, TN",
    "Ration Card & PDS": "Civil Supplies & Consumer Protection Dept",
    "Birth & Death Certificate": "GCC - Birth & Death Certificate Dept",
    "Property Tax & Revenue": "Revenue Department - Chennai Corporation",
    "Building Approval": "Chennai Metropolitan Development Authority (CMDA)",
    "Law and Order & Police": "Tamil Nadu Police Department",
    "Public Transport": "Metropolitan Transport Corporation (MTC)",
    "Noise & Air Pollution": "Tamil Nadu Pollution Control Board",
    "Encroachment": "GCC - Encroachment Removal Department",
    "Park & Playground": "GCC - Parks and Playgrounds Department",
    "Corruption & Bribery": "Directorate of Vigilance and Anti-Corruption",
    "Education & School": "School Education Department, TN Govt",
    "Others": "District Collector Office - General Grievance Cell"
}

# KEYWORDS FOR AI DETECTION
KEYWORDS = {
    "Water Supply": ["water", "thanni", "pipe", "leak", "supply", "tank", "no water", "water not coming", "thanni varala"],
    "Drinking Water": ["drinking water", "kudineer", "borewell", "bore", "hand pump", "contaminated", "dirty water"],
    "Road Damage": ["road", "pothole", "road damage", "salai", "kuzhi", "street damage", "road broken", "speed breaker"],
    "Garbage & Sanitation": ["garbage", "kuppa", "kuppai", "waste", "dustbin", "trash", "clean", "sanitation", "mosquito", "smell"],
    "Drainage & Sewerage": ["drainage", "drain", "sewer", "sakadai", "manhole", "overflow", "block", "flooding"],
    "Electricity & Power": ["electricity", "power", "current", "power cut", "voltage", "transformer", "eb", "current illa"],
    "Street Light": ["street light", "theru vilakku", "light not working", "vilakku eriyala", "dark", "lamp post"],
    "Public Health & Hospital": ["hospital", "doctor", "health", "clinic", "fever", "dengue", "ambulance", "treatment"],
    "Ration Card & PDS": ["ration", "ration card", "pds", "rice", "ration shop", "smart card"],
    "Birth & Death Certificate": ["birth certificate", "death certificate", "certificate"],
    "Property Tax & Revenue": ["property tax", "tax", "patta", "chitta", "land", "revenue"],
    "Building Approval": ["building", "approval", "construction", "kattidam", "permission", "cmda"],
    "Law and Order & Police": ["police", "theft", "robbery", "fight", "harassment", "crime", "accident"],
    "Public Transport": ["bus", "transport", "mtc", "bus stop", "train", "metro", "auto"],
    "Noise & Air Pollution": ["noise", "pollution", "sound", "satham", "smoke", "pugai", "dust"],
    "Encroachment": ["encroachment", "aakramippu", "occupied", "footpath", "illegal shop"],
    "Park & Playground": ["park", "playground", "poonga", "garden", "children park"],
    "Corruption & Bribery": ["bribe", "corruption", "lancham", "money asking", "oozhal"],
    "Education & School": ["school", "teacher", "palli", "education", "college", "student", "fees"],
}

URGENT_WORDS = ["urgent", "emergency", "immediately", "danger", "accident", "death", "fire", "flood", "burst"]
HIGH_WORDS = ["2 days", "3 days", "many days", "daily", "always", "repeated", "heavy", "big pothole", "full block"]
LOW_WORDS = ["suggestion", "request", "small", "minor"]

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9 ]', ' ', text)
    return text

def classify_complaint(description):
    if not description:
        return {"category": "Others", "department": DEPARTMENT_MAP["Others"], "priority": "Medium", "confidence": 45, "sentiment": "Neutral", "action_required": "Review Required"}

    text = clean_text(description)
    original = description.lower()
    best_category = "Others"
    best_score = 0

    for category, words in KEYWORDS.items():
        score = 0
        for w in words:
            if w in original or w in text:
                score += len(w.split()) * 2 + 1
        if score > best_score:
            best_score = score
            best_category = category

    # Priority Logic
    priority = "Medium"
    if any(w in original for w in URGENT_WORDS):
        priority = "Urgent"
    elif any(w in original for w in HIGH_WORDS):
        priority = "High"
    elif any(w in original for w in LOW_WORDS):
        priority = "Low"
    else:
        if best_category in ["Law and Order & Police", "Corruption & Bribery", "Public Health & Hospital", "Water Supply", "Electricity & Power"]:
            priority = "High"

    # Sentiment
    sentiment = "Neutral"
    if any(w in original for w in ["worst", "very bad", "terrible", "angry", "useless", "mosam"]):
        sentiment = "Negative - Angry Citizen"
    elif any(w in original for w in ["thank", "good", "super"]):
        sentiment = "Positive"

    # Action Required
    action = "Standard Resolution (7 Days)"
    if priority == "Urgent":
        action = "Immediate Action (24 Hours)"
    elif priority == "High":
        action = "Priority Action (48 Hours)"

    confidence = min(95, 60 + best_score * 5) if best_score > 0 else 45

    return {
        "category": best_category,
        "department": DEPARTMENT_MAP.get(best_category, DEPARTMENT_MAP["Others"]),
        "priority": priority,
        "confidence": confidence,
        "sentiment": sentiment,
        "action_required": action
    }