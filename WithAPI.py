import requests

class DiseaseDiagnosisAPI:
    """Fetch disease diagnostics using an external API."""
    
    def __init__(self, api_key):
        self.api_key = api_key
        self.api_url = "https://api.example.com/diseases"  # Replace with a real API
    
    def fetch_disease_data(self):
        """Retrieve disease and symptom data from the API."""
        headers = {"Authorization": f"Bearer {self.api_key}"}
        response = requests.get(self.api_url, headers=headers)
        
        if response.status_code == 200:
            return response.json()  # Return JSON data
        else:
            print("Error fetching data. Check your API key or URL.")
            return {}

    def diagnose(self, symptoms):
        """Match user symptoms with API data."""
        disease_data = self.fetch_disease_data()
        possible_diseases = {}

        for disease in disease_data:
            match_count = sum(1 for symptom in symptoms if symptom in disease["symptoms"])
            if match_count > 0:
                possible_diseases[disease["name"]] = match_count

        if possible_diseases:
            sorted_diseases = sorted(possible_diseases.items(), key=lambda x: x[1], reverse=True)
            print("\nPossible diagnoses based on API data:")
            for disease, matches in sorted_diseases:
                print(f"- {disease} ({matches} symptom matches)")
        else:
            print("\nNo matching disease found. Please consult a medical professional.")

def main():
    """Run the diagnosis system with API integration."""
    api_key = "your_api_key_here"  # Replace with your actual API key
    diagnosis_system = DiseaseDiagnosisAPI(api_key)

    symptoms = input("Enter symptoms (comma-separated): ").lower().split(", ")
    diagnosis_system.diagnose(symptoms)

if __name__ == "__main__":
    main()
