
from disease_db import get_all_diseases


def clean_symptoms(user_input):
    """
    Convert user input string into cleaned symptom list

    Args:
        user_input (str): User's symptom description

    Returns:
        list: Cleaned list of symptoms (lowercase, unique)
    """
    # Convert to lowercase and split
    symptoms = user_input.lower().split()

    # Remove special characters and empty strings
    cleaned = [
        symptom.strip(".,!?;:\"'") for symptom in symptoms if symptom.strip(".,!?;:\"'")
    ]

    # Return unique symptoms (set, then back to list)
    return list(set(cleaned))


def calculate_heuristic_score(user_symptoms, disease_symptoms):
    """
    Calculate heuristic score for disease match

    Heuristic: matched_symptoms / total_symptoms_in_disease
    Higher score = better match

    Args:
        user_symptoms (list): List of user's symptoms
        disease_symptoms (list): List of disease's symptoms

    Returns:
        dict: Contains score, matched_count, total_count
    """
    # Count matching symptoms (case-insensitive)
    user_symptoms_lower = [s.lower() for s in user_symptoms]
    disease_symptoms_lower = [s.lower() for s in disease_symptoms]

    matched = 0
    for symptom in user_symptoms_lower:
        for disease_symptom in disease_symptoms_lower:
            if symptom in disease_symptom or disease_symptom in symptom:
                matched += 1
                break

    # Calculate score
    total = len(disease_symptoms_lower)
    score = (matched / total) if total > 0 else 0

    return {
        "matched_count": matched,
        "total_count": total,
        "score": round(score, 3),
        "matched_symptoms_list": [
            s
            for s in disease_symptoms_lower
            if any(u in s or s in u for u in user_symptoms_lower)
        ],
    }


def beam_search_disease(user_input, beam_width=3):
    """
    Beam Search Algorithm for disease prediction

    Step 1: Clean user input into symptoms
    Step 2: Calculate heuristic score for each disease
    Step 3: Keep top K diseases (K = beam_width)
    Step 4: Return best disease

    Args:
        user_input (str): User's symptom description
        beam_width (int): Number of top diseases to keep (default: 3)

    Returns:
        dict: Best disease prediction with details
    """

    # Step 1: Input Processing - clean symptoms
    user_symptoms = clean_symptoms(user_input)

    # Check if we have valid input
    if not user_symptoms or len(user_symptoms) == 0:
        return {
            "success": False,
            "message": "Please provide clear symptoms separated by spaces.",
        }

    # Step 2: Define Heuristic and Score All Diseases
    diseases = get_all_diseases()
    scored_diseases = []

    for disease_name, disease_info in diseases.items():
        disease_symptoms = disease_info["symptoms"]

        # Calculate heuristic score
        heuristic = calculate_heuristic_score(user_symptoms, disease_symptoms)

        # Only consider diseases with at least 1 symptom match
        if heuristic["matched_count"] > 0:
            scored_diseases.append(
                {
                    "name": disease_name,
                    "score": heuristic["score"],
                    "matched_count": heuristic["matched_count"],
                    "total_count": heuristic["total_count"],
                    "matched_symptoms": heuristic["matched_symptoms_list"],
                    "info": disease_info,
                }
            )

    # Step 3: Beam Search - Keep Top K Diseases
    if not scored_diseases:
        return {"success": False, "message": "Please provide more clear symptoms."}

    # Sort by score (descending), then by matched_count (descending)
    scored_diseases.sort(key=lambda x: (x["score"], x["matched_count"]), reverse=True)

    # Keep top beam_width diseases (beam)
    beam = scored_diseases[:beam_width]

    # Step 4: Select Best Disease from Beam
    best_disease = beam[0]

    # Return results
    return {
        "success": True,
        "disease": best_disease["name"],
        "description": best_disease["info"]["description"],
        "matched_symptoms": ", ".join(best_disease["matched_symptoms"]),
        "score": best_disease["score"],
        "matched_count": best_disease["matched_count"],
        "total_count": best_disease["total_count"],
        "treatment": best_disease["info"]["treatment"],
        "warning": best_disease["info"]["warning"],
        "confidence": f"{round(best_disease['score'] * 100, 1)}%",
    }


# Test the algorithm (uncomment to test)
if __name__ == "__main__":
    # Test cases
    test_inputs = [
        "fever cough",
        "fever rash joint pain",
        "chills high fever sweating",
        "loss of taste fever cough",
        "itching skin irritation",
        "cough breathing problem wheezing",
    ]

    print("=" * 60)
    print("BEAM SEARCH DISEASE PREDICTION - TEST RESULTS")
    print("=" * 60)

    for test_input in test_inputs:
        result = beam_search_disease(test_input)
        print(f"\nUser Input: {test_input}")
        if result["success"]:
            print(f"Predicted Disease: {result['disease']}")
            print(f"Confidence: {result['confidence']}")
            print(f"Matched Symptoms: {result['matched_symptoms']}")
        else:
            print(f"Result: {result['message']}")
        print("-" * 60)
