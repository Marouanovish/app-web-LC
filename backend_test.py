import requests
import sys
import json
from datetime import datetime, date
import uuid

class LeadersCenterAPITester:
    def __init__(self, base_url="https://bc0e8694-8fd1-45df-9043-6955b275764f.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.tests_run = 0
        self.tests_passed = 0
        self.created_ids = {
            'etudiants': [],
            'professeurs': [],
            'absences': []
        }

    def run_test(self, name, method, endpoint, expected_status, data=None, params=None):
        """Run a single API test"""
        url = f"{self.api_url}/{endpoint}"
        headers = {'Content-Type': 'application/json'}

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, params=params)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=headers)
            elif method == 'DELETE':
                response = requests.delete(url, headers=headers)
            elif method == 'PATCH':
                response = requests.patch(url, json=data, headers=headers, params=params)

            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    response_data = response.json()
                    if isinstance(response_data, dict) and 'id' in response_data:
                        print(f"   Created ID: {response_data['id']}")
                    return True, response_data
                except:
                    return True, {}
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                try:
                    error_detail = response.json()
                    print(f"   Error: {error_detail}")
                except:
                    print(f"   Response: {response.text}")
                return False, {}

        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            return False, {}

    def test_health_check(self):
        """Test basic API health"""
        return self.run_test("API Health Check", "GET", "", 200)

    def test_create_etudiant(self, student_name="Dupont", student_prenom="Jean"):
        """Test student creation with automatic ID generation and enhanced date fields"""
        test_data = {
            "nom": student_name,
            "prenom": student_prenom,
            "date_naissance": "2008-05-15",  # Enhanced date picker field
            "date_inscription": "2024-08-01",  # Enhanced date picker field
            "niveau_scolaire": "3AC",
            "matieres": ["Maths", "Français", "Anglais"],
            "prix_initial": 1000.0,
            "remise": 100.0,
            "prix_final": 900.0,
            "telephone1": "0612345678",
            "telephone2": "0687654321",
            "mois": ["Septembre", "Octobre", "Novembre", "Août"],
            "paiements_mensuels": [],
            "statut_paiement": "Payé"
        }
        
        success, response = self.run_test(f"Create Student {student_name} {student_prenom}", "POST", "etudiants", 201, test_data)
        if success and 'id' in response:
            self.created_ids['etudiants'].append(response['id'])
            # Check if automatic ID was generated
            if 'identifiant' in response:
                print(f"   ✅ Automatic ID Generated: {response['identifiant']}")
            else:
                print(f"   ⚠️  No automatic ID found in response")
        return success, response

    def test_get_etudiants(self):
        """Test getting all students"""
        return self.run_test("Get All Students", "GET", "etudiants", 200)

    def test_get_etudiant_by_id(self, etudiant_id):
        """Test getting student by ID"""
        return self.run_test(f"Get Student by ID", "GET", f"etudiants/{etudiant_id}", 200)

    def test_update_etudiant(self, etudiant_id):
        """Test updating student with enhanced date fields"""
        update_data = {
            "nom": "Dupont",
            "prenom": "Jean-Updated",
            "date_naissance": "2007-08-20",  # Updated date_naissance
            "date_inscription": "2024-07-15",  # Updated date_inscription
            "niveau_scolaire": "3AC",
            "matieres": ["Maths", "Français"],
            "prix_initial": 1200.0,
            "remise": 200.0,
            "prix_final": 1000.0,
            "telephone1": "0612345679",
            "telephone2": "0687654322",
            "mois": ["Septembre", "Octobre", "Août"],
            "paiements_mensuels": [],
            "statut_paiement": "Partiel"
        }
        return self.run_test("Update Student with Enhanced Dates", "PUT", f"etudiants/{etudiant_id}", 200, update_data)

    def test_create_professeur(self):
        """Test professor creation"""
        test_data = {
            "nom": "Martin",
            "prenom": "Sophie",
            "matiere": "Maths",
            "niveau": "3AC"
        }
        
        success, response = self.run_test("Create Professor", "POST", "professeurs", 201, test_data)
        if success and 'id' in response:
            self.created_ids['professeurs'].append(response['id'])
        return success, response

    def test_get_professeurs(self):
        """Test getting all professors"""
        return self.run_test("Get All Professors", "GET", "professeurs", 200)

    def test_create_absence(self, etudiant_id):
        """Test absence creation"""
        test_data = {
            "etudiant_id": etudiant_id,
            "nom_etudiant": "Dupont",
            "prenom_etudiant": "Jean",
            "niveau": "3AC",
            "matiere": "Maths",
            "date_seance": "2024-01-15",
            "statut": "A",
            "mois": "Janvier"
        }
        
        success, response = self.run_test("Create Absence", "POST", "absences", 201, test_data)
        if success and 'id' in response:
            self.created_ids['absences'].append(response['id'])
        return success, response

    def test_get_absences(self):
        """Test getting all absences"""
        return self.run_test("Get All Absences", "GET", "absences", 200)

    def test_get_remunerations(self):
        """Test salary calculations"""
        return self.run_test("Get Salary Calculations", "GET", "remunerations", 200)

    def test_export_etudiants(self):
        """Test student export"""
        return self.run_test("Export Students Excel", "GET", "export/etudiants", 200)

    def test_export_absences(self):
        """Test absence export"""
        return self.run_test("Export Absences Excel", "GET", "export/absences", 200)

    def test_export_remunerations(self):
        """Test remuneration export"""
        return self.run_test("Export Remunerations Excel", "GET", "export/remunerations", 200)

    def test_delete_etudiant(self, etudiant_id):
        """Test student deletion"""
        return self.run_test("Delete Student", "DELETE", f"etudiants/{etudiant_id}", 200)

    def test_delete_professeur(self, professeur_id):
        """Test professor deletion"""
        return self.run_test("Delete Professor", "DELETE", f"professeurs/{professeur_id}", 200)

    def test_check_late_payments(self):
        """Test late payment checking for current month"""
        return self.run_test("Check Late Payments", "GET", "etudiants/check-payments/Août", 200)

    def test_update_monthly_payment(self, etudiant_id):
        """Test updating monthly payment status"""
        params = {"mois": "Août", "statut": "Payé"}
        return self.run_test("Update Monthly Payment", "PATCH", f"etudiants/{etudiant_id}/paiement", 200, data=None, params=params)

    def test_automatic_id_generation(self):
        """Test automatic sequential ID generation (LC001, LC002, etc.)"""
        print(f"\n🆔 Testing Automatic ID Generation...")
        
        # Create multiple students to test sequential ID generation
        students_data = [
            ("Martin", "Alice"),
            ("Bernard", "Bob"),
            ("Durand", "Claire")
        ]
        
        generated_ids = []
        
        for nom, prenom in students_data:
            success, response = self.test_create_etudiant(nom, prenom)
            if success and 'identifiant' in response:
                generated_ids.append(response['identifiant'])
                print(f"   Generated ID: {response['identifiant']} for {nom} {prenom}")
            else:
                print(f"   ❌ Failed to generate ID for {nom} {prenom}")
                return False
        
        # Verify IDs are sequential
        if len(generated_ids) >= 2:
            for i in range(1, len(generated_ids)):
                current_num = int(generated_ids[i].replace("LC", ""))
                previous_num = int(generated_ids[i-1].replace("LC", ""))
                if current_num != previous_num + 1:
                    print(f"   ❌ IDs are not sequential: {generated_ids[i-1]} -> {generated_ids[i]}")
                    return False
            print(f"   ✅ Sequential ID generation verified: {' -> '.join(generated_ids)}")
        
        return True

    def test_monthly_payment_filtering(self, etudiant_id):
        """Test monthly payment system with different months"""
        print(f"\n💳 Testing Monthly Payment System...")
        
        # Test updating payment for different months
        months_to_test = ["Septembre", "Octobre", "Novembre"]
        statuses = ["Payé", "Non payé", "Partiel"]
        
        for i, mois in enumerate(months_to_test):
            statut = statuses[i % len(statuses)]
            params = {"mois": mois, "statut": statut}
            success, _ = self.run_test(f"Update Payment for {mois}", "PATCH", f"etudiants/{etudiant_id}/paiement", 200, data=None, params=params)
            if not success:
                return False
        
        # Test checking late payments for different months
        for mois in months_to_test:
            success, _ = self.run_test(f"Check Late Payments for {mois}", "GET", f"etudiants/check-payments/{mois}", 200)
            if not success:
                return False
        
        return True

    def cleanup_created_data(self):
        """Clean up test data"""
        print(f"\n🧹 Cleaning up test data...")
        
        # Delete created absences
        for absence_id in self.created_ids['absences']:
            try:
                requests.delete(f"{self.api_url}/absences/{absence_id}")
                print(f"   Deleted absence: {absence_id}")
            except:
                pass
        
        # Delete created students
        for etudiant_id in self.created_ids['etudiants']:
            try:
                requests.delete(f"{self.api_url}/etudiants/{etudiant_id}")
                print(f"   Deleted student: {etudiant_id}")
            except:
                pass
        
        # Delete created professors
        for professeur_id in self.created_ids['professeurs']:
            try:
                requests.delete(f"{self.api_url}/professeurs/{professeur_id}")
                print(f"   Deleted professor: {professeur_id}")
            except:
                pass

def main():
    print("🚀 Starting Leaders Center API Testing...")
    print("=" * 60)
    
    tester = LeadersCenterAPITester()
    
    try:
        # Test 1: Health Check
        success, _ = tester.test_health_check()
        if not success:
            print("❌ API is not responding. Stopping tests.")
            return 1

        # Test 2: Automatic ID Generation (NEW FEATURE)
        print(f"\n🆔 Testing Automatic ID Generation Feature...")
        tester.test_automatic_id_generation()

        # Test 3: Student CRUD Operations
        print(f"\n📚 Testing Student Management...")
        success, etudiant_data = tester.test_create_etudiant()
        if not success:
            print("❌ Student creation failed. Stopping student tests.")
        else:
            etudiant_id = etudiant_data.get('id')
            if etudiant_id:
                tester.test_get_etudiant_by_id(etudiant_id)
                tester.test_update_etudiant(etudiant_id)
        
        tester.test_get_etudiants()

        # Test 4: Professor Management
        print(f"\n👨‍🏫 Testing Professor Management...")
        tester.test_create_professeur()
        tester.test_get_professeurs()

        # Test 5: Absence Management
        print(f"\n📅 Testing Absence Management...")
        if tester.created_ids['etudiants']:
            tester.test_create_absence(tester.created_ids['etudiants'][0])
        tester.test_get_absences()

        # Test 6: Salary Calculations
        print(f"\n💰 Testing Salary Calculations...")
        tester.test_get_remunerations()

        # Test 7: Enhanced Monthly Payment System (NEW FEATURE)
        print(f"\n💳 Testing Enhanced Monthly Payment System...")
        tester.test_check_late_payments()
        if tester.created_ids['etudiants']:
            tester.test_update_monthly_payment(tester.created_ids['etudiants'][0])
            tester.test_monthly_payment_filtering(tester.created_ids['etudiants'][0])

        # Test 8: Export Functions
        print(f"\n📊 Testing Export Functions...")
        tester.test_export_etudiants()
        tester.test_export_absences()
        tester.test_export_remunerations()

        # Print final results
        print(f"\n" + "=" * 60)
        print(f"📊 FINAL RESULTS:")
        print(f"   Tests Run: {tester.tests_run}")
        print(f"   Tests Passed: {tester.tests_passed}")
        print(f"   Success Rate: {(tester.tests_passed/tester.tests_run)*100:.1f}%")
        
        if tester.tests_passed == tester.tests_run:
            print(f"🎉 All tests passed! Backend API is working correctly.")
            return 0
        else:
            print(f"⚠️  Some tests failed. Check the details above.")
            return 1

    except KeyboardInterrupt:
        print(f"\n⏹️  Tests interrupted by user")
        return 1
    except Exception as e:
        print(f"\n💥 Unexpected error: {str(e)}")
        return 1
    finally:
        # Always cleanup
        tester.cleanup_created_data()

if __name__ == "__main__":
    sys.exit(main())