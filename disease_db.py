# Disease Database with symptoms, descriptions, treatments, and warnings

DISEASES = {
    "Flu": {
        "symptoms": ["fever", "cough", "body ache", "fatigue", "chills"],
        "description": "Influenza is a viral infection that affects the respiratory system.",
        "treatment": "Get adequate rest, stay hydrated, use over-the-counter pain relievers. Antiviral medications like oseltamivir may help.",
        "warning": "Seek medical attention if symptoms persist beyond 10 days or worsen significantly.",
    },
    "Viral Fever": {
        "symptoms": ["fever", "headache", "body ache", "weakness", "fatigue"],
        "description": "A viral infection causing elevated body temperature.",
        "treatment": "Rest, drink plenty of fluids, use paracetamol/ibuprofen for fever. Most viral fevers resolve within 5-7 days.",
        "warning": "If fever exceeds 104°F (40°C) or persists for more than a week, consult a doctor.",
    },
    "Dengue": {
        "symptoms": ["fever", "rash", "joint pain", "muscle ache", "headache"],
        "description": "A viral disease transmitted by mosquitoes, characterized by fever and rash.",
        "treatment": "Supportive care with fluids, rest, and pain management. Avoid NSAIDs. Monitor for complications.",
        "warning": "Dengue can be severe. Watch for warning signs: severe vomiting, bleeding, lethargy. Seek immediate medical care.",
    },
    "Common Cold": {
        "symptoms": ["sneezing", "runny nose", "cough", "sore throat", "congestion"],
        "description": "A mild viral infection of the upper respiratory tract.",
        "treatment": "Rest, drink warm fluids, use saline nasal drops. Symptoms typically resolve in 7-10 days.",
        "warning": "If symptoms last more than 2 weeks or worsen, consult a healthcare provider.",
    },
    "Malaria": {
        "symptoms": ["chills", "high fever", "sweating", "fatigue", "body ache"],
        "description": "A parasitic disease transmitted by infected mosquitoes.",
        "treatment": "Antimalarial medications like artemisinin derivatives. Requires medical supervision and hospitalization in severe cases.",
        "warning": "Malaria is a serious condition. Seek immediate medical attention if you have chills and high fever.",
    },
    "Diabetes Warning": {
        "symptoms": [
            "thirst",
            "frequent urination",
            "fatigue",
            "blurred vision",
            "weight loss",
        ],
        "description": "Early signs suggesting glucose metabolism issues.",
        "treatment": "Lifestyle changes: regular exercise, balanced diet, weight management. Medical consultation and blood tests required.",
        "warning": "High blood sugar can lead to serious complications. Get blood glucose tested immediately.",
    },
    "Allergy": {
        "symptoms": ["itching", "skin irritation", "sneezing", "runny nose", "rash"],
        "description": "An immune response to foreign substances causing inflammation.",
        "treatment": "Antihistamines, topical steroids, avoid allergens. For severe reactions, seek immediate medical help.",
        "warning": "If itching is severe or spreads to the throat/mouth, seek emergency care due to risk of anaphylaxis.",
    },
    
    "Typhoid": {
        "symptoms": [
            "stomach pain",
            "fever",
            "diarrhea",
            "abdominal pain",
            "loss of appetite",
        ],
        "description": "A bacterial infection (Salmonella typhi) transmitted through contaminated food/water.",
        "treatment": "Antibiotics like fluoroquinolones or third-generation cephalosporins. Hospitalization may be needed.",
        "warning": "Typhoid can be life-threatening. Seek medical attention immediately for proper diagnosis and treatment.",
    },
    "Asthma": {
        "symptoms": [
            "cough",
            "breathing problem",
            "wheezing",
            "shortness of breath",
            "chest tightness",
        ],
        "description": "A chronic respiratory condition causing airway inflammation and narrowing.",
        "treatment": "Inhalers (bronchodilators, steroids), avoiding triggers, regular monitoring. Consult pulmonologist.",
        "warning": "Difficulty breathing or chest pain requires emergency medical attention immediately.",
    },
    "COVID-19": {
        "symptoms": ["loss of taste", "fever", "cough", "fatigue", "loss of smell"],
        "description": "A viral respiratory illness caused by SARS-CoV-2.",
        "treatment": "Isolation, rest, fluids, monitoring. Supportive care for symptoms. Consult doctor for severity assessment.",
        "warning": "If experiencing shortness of breath, persistent chest pain, or confusion, seek emergency medical care.",
    },
}


def get_all_diseases():
    """Return all diseases in the database"""
    return DISEASES


def get_disease_info(disease_name):
    """Get information about a specific disease"""
    return DISEASES.get(disease_name, None)


def get_disease_list():
    """Return list of all disease names"""
    return list(DISEASES.keys())
