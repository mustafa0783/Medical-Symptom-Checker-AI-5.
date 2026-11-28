

from flask import Flask, render_template, request, jsonify
from beam_search import beam_search_disease
from disease_db import get_disease_list, DISEASES
import json

# Initialize Flask App
app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False


# ==================== ROUTES ====================


@app.route("/")
def index():
    """Render the chatbot UI"""
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    """
    Accept POST request with user symptoms
    Apply Beam Search algorithm
    Return JSON response with disease prediction
    """
    try:
        # Get user input
        data = request.get_json()
        user_symptoms = data.get("message", "").strip()

        # Validate input
        if not user_symptoms:
            return (
                jsonify({"success": False, "message": "Please enter your symptoms."}),
                400,
            )

        # Apply Beam Search Algorithm
        result = beam_search_disease(user_symptoms)

        return jsonify(result), 200

    except Exception as e:
        return (
            jsonify(
                {"success": False, "message": f"Error processing request: {str(e)}"}
            ),
            500,
        )


@app.route("/diseases", methods=["GET"])
def get_diseases():
    """Get list of all diseases in the database"""
    try:
        disease_list = []
        for disease_name, disease_info in DISEASES.items():
            disease_list.append(
                {
                    "name": disease_name,
                    "symptoms": disease_info["symptoms"],
                    "description": disease_info["description"],
                }
            )

        return jsonify({"success": True, "diseases": disease_list}), 200

    except Exception as e:
        return (
            jsonify(
                {"success": False, "message": f"Error retrieving diseases: {str(e)}"}
            ),
            500,
        )


@app.route("/health-tips", methods=["GET"])
def get_health_tips():
    """Get health tips for prevention"""
    tips = [
        {
            "title": "Stay Hydrated",
            "description": "Drink at least 8 glasses of water daily to maintain optimal body function.",
        },
        {
            "title": "Get Quality Sleep",
            "description": "Aim for 7-9 hours of sleep per night to boost immunity and overall health.",
        },
        {
            "title": "Regular Exercise",
            "description": "Exercise for at least 30 minutes daily to maintain fitness and mental health.",
        },
        {
            "title": "Balanced Diet",
            "description": "Eat a variety of fruits, vegetables, and whole grains for essential nutrients.",
        },
        {
            "title": "Hygiene Matters",
            "description": "Wash hands frequently and maintain good personal hygiene to prevent infections.",
        },
        {
            "title": "Manage Stress",
            "description": "Practice meditation, yoga, or relaxation techniques to manage stress levels.",
        },
        {
            "title": "Avoid Smoking",
            "description": "Quit smoking and avoid secondhand smoke to protect respiratory health.",
        },
        {
            "title": "Seasonal Vaccines",
            "description": "Stay updated with recommended vaccines for protection against preventable diseases.",
        },
    ]

    return jsonify({"success": True, "tips": tips}), 200


@app.route("/emergency-contacts", methods=["GET"])
def get_emergency_contacts():
    """Get emergency contact information"""
    contacts = {
        "emergency_number": "911",
        "emergency_description": "Call 911 for life-threatening emergencies",
        "poison_control": "1-800-222-1222",
        "mental_health_crisis": "988",
        "non_emergency": "311",
    }

    return jsonify({"success": True, "contacts": contacts}), 200


# ==================== ERROR HANDLERS ====================


@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors"""
    return jsonify({"success": False, "message": "Resource not found."}), 404


@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    return jsonify({"success": False, "message": "Internal server error."}), 500


# ==================== RUN APP ====================

if __name__ == "__main__":
    # Run Flask Development Server
    print("=" * 60)
    print("Medical Symptom Checker Chatbot - Starting")
    print("=" * 60)
    print("Beam Search Algorithm: Enabled")
    print("Disease Database: 10 diseases loaded")
    print("Server: http://localhost:5000")
    print("=" * 60)

    app.run(debug=True, host="localhost", port=5000, threaded=True)
