# 🩺 Medical Symptom Checker AI

An AI-based Medical Symptom Checker Chatbot built using Python and Flask. The system analyzes user-reported symptoms and predicts possible diseases using the **Beam Search Algorithm**. It provides disease information, matched symptoms, treatment suggestions, and health warnings through an interactive web interface.

## 🚀 Features

- **Symptom Analysis:** Accepts symptoms entered in natural language.
- **Disease Prediction:** Uses the Beam Search Algorithm to identify possible diseases.
- **Top Disease Matching:** Ranks disease matches using a heuristic scoring system.
- **Disease Information:** Displays descriptions, matched symptoms, and relevant information.
- **Treatment Suggestions:** Provides basic treatment information and health warnings.
- **Health Tips:** Offers general health and prevention recommendations.
- **Emergency Contacts:** Provides emergency contact information.
- **Interactive Interface:** User-friendly chatbot interface.

## 🖥️ Dashboard Preview

The application includes an interactive dashboard that provides users with an easy-to-use interface for checking symptoms, viewing disease predictions, and accessing health-related information.

### Dashboard

### Chatbot

<img width="1366" height="644" alt="1" src="https://github.com/user-attachments/assets/c0e80bb2-b7d5-4bb9-8045-a4b5c42c9698" />

### Disease Database

<img width="1366" height="644" alt="2" src="https://github.com/user-attachments/assets/7f4f8fac-7656-4a52-9664-80f48ae730de" />

### Health Tips

<img width="1366" height="642" alt="3" src="https://github.com/user-attachments/assets/7df70b58-f934-4cef-9dea-01bd4d75c835" />

### Emergency

<img width="1366" height="642" alt="4" src="https://github.com/user-attachments/assets/6326c0f3-ff69-4c2e-b518-41e85664a828" />


*Main dashboard of the Medical Symptom Checker AI application.*



## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Backend web framework |
| HTML5 | Webpage structure |
| CSS3 | Styling and design |
| JavaScript | Frontend functionality |
| Beam Search | Disease matching algorithm |

## 📂 Project Structure

```text
Medical-Symptom-Checker-AI/
│
├── app.py
├── beam_search.py
├── disease_db.py
├── test_beam_search.py
├── QUICK_START.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/mustafa0783/Medical-Symptom-Checker-AI-5.git
```

**2. Navigate to the project directory**

```bash
cd Medical-Symptom-Checker-AI-5
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
python app.py
```

**5. Open in your browser**

```text
http://localhost:5000
```

## 🧠 How It Works

The system uses the Beam Search Algorithm to match user-reported symptoms with symptoms stored in the disease database.

1. The user enters their symptoms.
2. The system processes and cleans the input.
3. Symptoms are compared with the disease database.
4. A heuristic score is calculated for each disease based on matched symptoms.
5. Diseases are ranked according to their matching scores.
6. The algorithm keeps the top three disease matches (Beam Width = 3) and returns the highest-ranked prediction.

### Heuristic Scoring

The system calculates the matching score using:

**Heuristic Score = Matched Symptoms / Total Symptoms of Disease**

A higher score indicates a stronger symptom match.

## 🧪 Testing

The project includes `test_beam_search.py` for testing the Beam Search algorithm with different symptom combinations.

Run the tests using:

```bash
python test_beam_search.py
```

## ⚠️ Disclaimer

This project is developed for educational and informational purposes only. Disease predictions are based on predefined symptom matching and should not be considered professional medical diagnoses. Always consult a qualified healthcare professional for medical advice and treatment.

## 👨‍💻 Author

**Mustafa Dawood**

Computer Science Student  
Interested in Artificial Intelligence and Software Development.

---

⭐ If you find this project useful, consider giving it a star!
