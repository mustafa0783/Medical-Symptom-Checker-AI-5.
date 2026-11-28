"""
Quick Start Guide for Medical Symptom Checker
Get the application running in 60 seconds
"""

# ============================================
# 🚀 QUICK START (60 SECONDS)
# ============================================

# Step 1: Install dependencies (takes ~10 seconds)
# Open Command Prompt/Terminal and run:
#   pip install -r requirements.txt

# Step 2: Run the application
# Windows: Double-click run.bat OR run: python app.py
# Mac/Linux: Run: bash run.sh OR python3 app.py

# Step 3: Open browser
# Go to: http://localhost:5000

# ============================================
# BASIC USAGE
# ============================================

# In the chatbot:
# 1. Type your symptoms in the input box
# 2. Example: "fever cough body ache"
# 3. Click Send (or press Enter)
# 4. View the prediction with:
#    - Disease name
#    - Confidence score
#    - Matched symptoms
#    - Treatment recommendations
#    - Medical warnings

# ============================================
# EXAMPLE SYMPTOMS TO TRY
# ============================================

examples = [
    "fever cough",  # → Flu
    "fever rash",  # → Dengue
    "sneezing runny nose",  # → Common Cold
    "chills high fever",  # → Malaria
    "loss of taste fever",  # → COVID-19
    "itching skin rash",  # → Allergy
    "cough breathing problem",  # → Asthma
    "stomach pain fever",  # → Typhoid
    "thirst frequent urination",  # → Diabetes Warning
    "fever headache fatigue",  # → Viral Fever
]

# ============================================
# TROUBLESHOOTING
# ============================================

troubles = {
    "ModuleNotFoundError: Flask": "Run: pip install -r requirements.txt",
    "Port 5000 in use": "Change port in app.py (search for port=5000)",
    "Page not loading": "Check Flask console for errors",
    "No response to chat": "Check browser console (F12) for errors",
}

# ============================================
# KEY FILES TO UNDERSTAND
# ============================================

files = {
    "app.py": "Main Flask web server",
    "beam_search.py": "AI algorithm implementation",
    "disease_db.py": "Disease database (10 diseases)",
    "templates/index.html": "Web interface",
    "static/css/style.css": "Styling (2000+ lines)",
    "static/js/script.js": "Frontend logic",
    "requirements.txt": "Python dependencies",
    "test_beam_search.py": "Test and validate algorithm",
}

# ============================================
# TESTING THE ALGORITHM
# ============================================

# Test the Beam Search algorithm directly:
#   python test_beam_search.py

# This will:
# - Run 10 test cases
# - Show algorithm traces
# - Measure performance
# - Test edge cases

# ============================================
# ARCHITECTURE
# ============================================

# User Types Symptoms
#        ↓
# JavaScript sends to Flask (AJAX)
#        ↓
# Flask /chat endpoint receives request
#        ↓
# Beam Search Algorithm processes symptoms
#        ↓
# Returns JSON prediction
#        ↓
# JavaScript displays in chat bubble
#        ↓
# User sees disease prediction + details

# ============================================
# THE ALGORITHM IN 30 SECONDS
# ============================================

# 1. INPUT: User types "fever cough"
# 2. CLEAN: Extract words → ["fever", "cough"]
# 3. SCORE: Compare against all 10 diseases
#    - Flu: 3/5 symptoms match = 0.60 (60%)
#    - Viral Fever: 2/5 = 0.40 (40%)
#    - COVID-19: 2/5 = 0.40 (40%)
# 4. BEAM: Keep top 3 predictions
# 5. SELECT: Pick highest score = FLU (60%)
# 6. OUTPUT: Show prediction with confidence

# ============================================
# FEATURES AT A GLANCE
# ============================================

print(
    """
✅ Beam Search Algorithm - AI-based prediction (not ML)
✅ 10 Common Diseases - Flu, Cold, COVID-19, Dengue, etc.
✅ ChatGPT-style UI - Modern conversation interface
✅ Medical Warnings - Safety disclaimers built-in
✅ Emergency Contacts - Quick access to 911, poison control
✅ Health Tips - 8 preventive health tips
✅ Disease Database - Full disease information
✅ Responsive Design - Works on desktop, tablet, mobile
✅ No ML Libraries - Pure Python algorithm
✅ Production Ready - Deploy on any server

NEXT STEPS:
1. Run: python app.py
2. Visit: http://localhost:5000
3. Try: "fever cough body ache"
4. Explore: Diseases, Health Tips, Emergency sections
"""
)
