# Disease Diagnosis System

class DiseaseDiagnosis:
    """A simple symptom-based disease diagnosis system."""
    def __init__(self):
        """Initialize disease-symptom mappings."""
        self.disease_data = {
            "Common Cold": ["sneezing", "runny nose", "sore throat", "cough", "fatigue"],
            "Flu": ["fever", "chills", "body aches", "cough", "fatigue"],
            "COVID-19": ["fever", "dry cough", "loss of taste", "loss of smell", "fatigue"],
            "Malaria": ["fever", "chills", "headache", "muscle pain", "nausea"],
            "Typhoid": ["fever", "abdominal pain", "weakness", "loss of appetite", "constipation"],
            "Pneumonia": ["cough", "difficulty breathing", "chest pain", "fever", "fatigue"],
            "Dengue Fever": ["high fever", "severe headache", "joint pain", "skin rash", "fatigue"],
            "Tuberculosis": ["chronic cough", "night sweats", "weight loss", "fever", "chest pain"],
            "Asthma": ["wheezing", "shortness of breath", "chest tightness", "cough"],
            "Bronchitis": ["cough", "mucus production", "chest discomfort", "fatigue"],
            "Sinusitis": ["facial pain", "nasal congestion", "headache", "post-nasal drip"],
            "Gastroenteritis": ["diarrhea", "nausea", "vomiting", "abdominal cramps", "dehydration"],
            "Food Poisoning": ["diarrhea", "nausea", "vomiting", "fever", "abdominal pain"],
            "Hypertension": ["headache", "dizziness", "chest pain", "blurred vision", "fatigue"],
            "Diabetes": ["frequent urination", "excessive thirst", "weight loss", "fatigue"],
            "Anaemia": ["pale skin", "fatigue", "shortness of breath", "dizziness", "weakness"]
        }

    def diagnose(self, symptoms):
        """Diagnose based on user-input symptoms."""
        possible_diseases = {}
        for disease, known_symptoms in self.disease_data.items():
            match_count = sum(1 for symptom in symptoms if symptom in known_symptoms)
            if match_count > 0:
                possible_diseases[disease] = match_count
        if possible_diseases:
            sorted_diseases = sorted(possible_diseases.items(), key=lambda x: x[1], reverse=True)
            print("\nPossible diagnoses (ranked by symptom match):")
            for disease, matches in sorted_diseases:
                print(f"- {disease} ({matches} symptom matches)")
        else:
            print("\nNo matching disease found. Please consult a medical professional.")

def main():
    """Run the disease diagnosis system."""
    print("Welcome to the Disease Diagnosis System!")
    symptoms = input("Enter symptoms (comma-separated): ").lower().split(", ")
    diagnosis_system = DiseaseDiagnosis()
    diagnosis_system.diagnose(symptoms)

if __name__ == "__main__":
    main()
