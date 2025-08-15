import requests
import json

# Test the salary calculation business logic specifically
API_URL = "https://bc0e8694-8fd1-45df-9043-6955b275764f.preview.emergentagent.com/api"

def test_salary_calculation():
    print("🧮 Testing Salary Calculation Business Logic...")
    
    # Create a student with specific payment details
    student_data = {
        "nom": "TestStudent",
        "prenom": "SalaryTest",
        "age": 16,
        "niveau_scolaire": "1 BAC",
        "matieres": ["Maths", "Français"],  # 2 subjects
        "prix_initial": 1000.0,
        "remise": 0.0,
        "prix_final": 1000.0,  # Final price = 1000 DH
        "mois": ["Septembre"],
        "statut_paiement": "Payé"
    }
    
    # Create professor for Maths at 1 BAC level
    professor_data = {
        "nom": "TestProf",
        "prenom": "MathsTeacher",
        "matiere": "Maths",
        "niveau": "1 BAC"
    }
    
    try:
        # Create student
        student_response = requests.post(f"{API_URL}/etudiants", json=student_data)
        print(f"✅ Created student: {student_response.status_code}")
        student_id = student_response.json()['id']
        
        # Create professor
        prof_response = requests.post(f"{API_URL}/professeurs", json=professor_data)
        print(f"✅ Created professor: {prof_response.status_code}")
        prof_id = prof_response.json()['id']
        
        # Get salary calculations
        salary_response = requests.get(f"{API_URL}/remunerations")
        salaries = salary_response.json()
        
        # Find our test professor's salary
        test_prof_salary = None
        for salary in salaries:
            if salary['professeur_id'] == prof_id:
                test_prof_salary = salary
                break
        
        if test_prof_salary:
            print(f"\n💰 Salary Calculation Results:")
            print(f"   Professor: {test_prof_salary['nom_professeur']} {test_prof_salary['prenom_professeur']}")
            print(f"   Subject: {test_prof_salary['matiere']}")
            print(f"   Level: {test_prof_salary['niveau']}")
            print(f"   Number of Students: {test_prof_salary['nombre_etudiants']}")
            print(f"   Total Salary: {test_prof_salary['montant_total']} DH")
            
            # Expected calculation:
            # Student pays 1000 DH for 2 subjects
            # Per subject = 1000 / 2 = 500 DH
            # Teacher gets 50% = 500 * 0.5 = 250 DH
            expected_salary = (1000.0 / 2) * 0.5  # 250 DH
            
            print(f"\n🔍 Business Logic Verification:")
            print(f"   Student Final Price: 1000 DH")
            print(f"   Number of Subjects: 2")
            print(f"   Price per Subject: 1000 / 2 = 500 DH")
            print(f"   Teacher Share (50%): 500 * 0.5 = 250 DH")
            print(f"   Expected Salary: {expected_salary} DH")
            print(f"   Actual Salary: {test_prof_salary['montant_total']} DH")
            
            if abs(test_prof_salary['montant_total'] - expected_salary) < 0.01:
                print(f"✅ Salary calculation is CORRECT!")
            else:
                print(f"❌ Salary calculation is INCORRECT!")
        else:
            print(f"❌ Could not find salary for test professor")
        
        # Cleanup
        requests.delete(f"{API_URL}/etudiants/{student_id}")
        requests.delete(f"{API_URL}/professeurs/{prof_id}")
        print(f"\n🧹 Cleaned up test data")
        
    except Exception as e:
        print(f"❌ Error during salary test: {str(e)}")

if __name__ == "__main__":
    test_salary_calculation()