"""
PEY aCADemie - Backend API Tests
Tests for: Trainings, Categories, Sessions, Registrations, Certificates, Settings
"""
import pytest
import requests
import os

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', 'https://academy-analytics-1.preview.emergentagent.com')

# Test data tracking
TEST_SESSION_ID = None
TEST_REGISTRATION_ID = None
TEST_CERTIFICATE_ID = None


class TestPublicEndpoints:
    """Tests for public academy endpoints (no auth required)"""
    
    def test_get_trainings_returns_10_courses(self):
        """Test 1: GET /api/public/academy/trainings returns exactly 10 formations"""
        response = requests.get(f"{BASE_URL}/api/public/academy/trainings")
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        data = response.json()
        assert isinstance(data, list), "Response should be a list"
        assert len(data) == 10, f"Expected 10 trainings from catalog, got {len(data)}"
        
        # Verify training structure
        first = data[0]
        assert "id" in first
        assert "title" in first
        assert "slug" in first
        assert "price" in first
        assert "status" in first
        print(f"PASS: Found {len(data)} trainings in catalog")
    
    def test_get_categories_returns_3(self):
        """Test 2: GET /api/public/academy/categories returns 3 categories"""
        response = requests.get(f"{BASE_URL}/api/public/academy/categories")
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        data = response.json()
        assert isinstance(data, list), "Response should be a list"
        assert len(data) == 3, f"Expected 3 categories, got {len(data)}"
        
        # Verify category names
        category_names = [c["name"] for c in data]
        expected = ["Hydrologie", "Hydraulique urbaine", "Gestion des eaux pluviales"]
        for exp in expected:
            assert exp in category_names, f"Missing category: {exp}"
        
        print(f"PASS: Found 3 categories: {category_names}")
    
    def test_get_training_by_slug(self):
        """Test 8 partial: GET /api/public/academy/trainings/{slug} returns training details"""
        # Use a slug from the catalog
        slug = "reglement-20-030-montreal"
        response = requests.get(f"{BASE_URL}/api/public/academy/trainings/{slug}")
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        data = response.json()
        assert data["slug"] == slug
        assert "objectives" in data
        assert "outline" in data
        assert "target_audience" in data
        assert "certification" in data
        assert len(data["objectives"]) > 0, "Should have objectives"
        print(f"PASS: Training detail has objectives, outline, audience, certification")
    
    def test_public_settings(self):
        """Test: Public settings endpoint returns safe fields"""
        response = requests.get(f"{BASE_URL}/api/public/academy/settings")
        assert response.status_code == 200
        
        data = response.json()
        assert "intro_title" in data
        assert "intro_text" in data
        assert "allow_invoice_payment" in data
        # Should NOT expose stripe keys
        assert "stripe_settings" not in data
        print("PASS: Public settings return safe fields only")


class TestAuthentication:
    """Authentication and admin endpoint tests"""
    
    @pytest.fixture(scope="class")
    def auth_token(self):
        """Get authentication token for admin tests"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": "admin@peyconsultants.ca",
            "password": "Admin123!"
        })
        if response.status_code != 200:
            pytest.skip(f"Auth failed: {response.status_code} - {response.text}")
        token = response.json().get("access_token")
        assert token, "No token in response"
        return token
    
    @pytest.fixture(scope="class")
    def auth_headers(self, auth_token):
        return {"Authorization": f"Bearer {auth_token}", "Content-Type": "application/json"}
    
    def test_login_success(self):
        """Test admin login"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": "admin@peyconsultants.ca",
            "password": "Admin123!"
        })
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        print("PASS: Admin login successful")


class TestSessionsCRUD:
    """Test 3: Sessions CRUD - POST/GET/PUT/DELETE /api/academy/sessions"""
    
    @pytest.fixture(scope="class")
    def auth_headers(self):
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": "admin@peyconsultants.ca",
            "password": "Admin123!"
        })
        if response.status_code != 200:
            pytest.skip("Auth failed")
        token = response.json().get("access_token")
        return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    
    @pytest.fixture(scope="class")
    def training_id(self):
        """Get a training ID for session creation"""
        response = requests.get(f"{BASE_URL}/api/public/academy/trainings")
        if response.status_code != 200 or not response.json():
            pytest.skip("No trainings available")
        return response.json()[0]["id"]
    
    def test_create_session(self, auth_headers, training_id):
        """Test POST /api/academy/sessions"""
        global TEST_SESSION_ID
        
        payload = {
            "course_id": training_id,
            "session_title": "TEST_Session Juin 2026",
            "start_date": "2026-06-15",
            "end_date": "2026-06-15",
            "teams_link": "https://teams.microsoft.com/test-link",
            "max_participants": 15,
            "status": "open",
            "notes": "Test session created by pytest"
        }
        
        response = requests.post(f"{BASE_URL}/api/academy/sessions", json=payload, headers=auth_headers)
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        assert "id" in data
        assert data["course_id"] == training_id
        assert data["session_title"] == "TEST_Session Juin 2026"
        assert data["max_participants"] == 15
        TEST_SESSION_ID = data["id"]
        print(f"PASS: Session created with ID: {TEST_SESSION_ID}")
    
    def test_get_sessions(self, auth_headers):
        """Test GET /api/academy/sessions"""
        response = requests.get(f"{BASE_URL}/api/academy/sessions", headers=auth_headers)
        assert response.status_code == 200
        
        data = response.json()
        assert isinstance(data, list)
        # Verify our created session exists
        session_ids = [s["id"] for s in data]
        assert TEST_SESSION_ID in session_ids, "Created session not in list"
        print(f"PASS: Found {len(data)} sessions, test session present")
    
    def test_update_session(self, auth_headers):
        """Test PUT /api/academy/sessions/{id}"""
        assert TEST_SESSION_ID, "No session to update"
        
        payload = {
            "session_title": "TEST_Session Juin 2026 UPDATED",
            "max_participants": 20,
            "notes": "Updated by pytest"
        }
        
        response = requests.put(f"{BASE_URL}/api/academy/sessions/{TEST_SESSION_ID}", json=payload, headers=auth_headers)
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        assert data["session_title"] == "TEST_Session Juin 2026 UPDATED"
        assert data["max_participants"] == 20
        print("PASS: Session updated successfully")
    
    def test_delete_session(self, auth_headers):
        """Test DELETE /api/academy/sessions/{id}"""
        assert TEST_SESSION_ID, "No session to delete"
        
        response = requests.delete(f"{BASE_URL}/api/academy/sessions/{TEST_SESSION_ID}", headers=auth_headers)
        assert response.status_code == 200
        
        # Verify deletion
        response2 = requests.get(f"{BASE_URL}/api/academy/sessions", headers=auth_headers)
        session_ids = [s["id"] for s in response2.json()]
        assert TEST_SESSION_ID not in session_ids, "Session not deleted"
        print("PASS: Session deleted successfully")


class TestRegistrationWithInvoice:
    """Test 4: POST /api/public/academy/register with payment_method='invoice'"""
    
    @pytest.fixture(scope="class")
    def training_id(self):
        response = requests.get(f"{BASE_URL}/api/public/academy/trainings")
        if response.status_code != 200 or not response.json():
            pytest.skip("No trainings available")
        return response.json()[0]["id"]
    
    def test_register_with_invoice(self, training_id):
        """Test registration with invoice payment method"""
        global TEST_REGISTRATION_ID
        
        payload = {
            "training_id": training_id,
            "first_name": "TEST_Jean",
            "last_name": "TEST_Dupont",
            "email": "test_jean@example.com",
            "phone": "514-555-1234",
            "company": "TEST Corp",
            "professional_order_number": "12345",
            "payment_method": "invoice",
            "num_participants": 1,
            "comments": "Test registration via pytest"
        }
        
        response = requests.post(f"{BASE_URL}/api/public/academy/register", json=payload, headers={"Content-Type": "application/json"})
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        assert "registration_id" in data
        assert data.get("status") == "registered" or data.get("payment_method") == "invoice"
        TEST_REGISTRATION_ID = data["registration_id"]
        print(f"PASS: Invoice registration created: {TEST_REGISTRATION_ID}")


class TestCertificateGeneration:
    """Test 5: POST /api/academy/certificates/generate/{reg_id}"""
    
    @pytest.fixture(scope="class")
    def auth_headers(self):
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": "admin@peyconsultants.ca",
            "password": "Admin123!"
        })
        if response.status_code != 200:
            pytest.skip("Auth failed")
        token = response.json().get("access_token")
        return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    
    def test_generate_certificate(self, auth_headers):
        """Test certificate generation for a registration"""
        global TEST_CERTIFICATE_ID
        
        # Use the registration from previous test or find existing
        reg_id = TEST_REGISTRATION_ID
        if not reg_id:
            # Find an existing registration
            response = requests.get(f"{BASE_URL}/api/academy/registrations", headers=auth_headers)
            if response.status_code != 200 or not response.json():
                pytest.skip("No registrations available")
            regs = [r for r in response.json() if not r.get("certificate_generated")]
            if not regs:
                pytest.skip("No registrations without certificates")
            reg_id = regs[0]["id"]
        
        response = requests.post(f"{BASE_URL}/api/academy/certificates/generate/{reg_id}", headers=auth_headers)
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        assert "id" in data
        assert "certificate_url" in data
        assert data["certificate_url"].startswith("/api/public/media/file/certificates/")
        assert "participant_name" in data
        assert "course_title" in data
        TEST_CERTIFICATE_ID = data["id"]
        print(f"PASS: Certificate generated: {data['certificate_url']}")
    
    def test_certificate_pdf_accessible(self, auth_headers):
        """Test that generated certificate PDF is accessible"""
        # Get certificate list
        response = requests.get(f"{BASE_URL}/api/academy/certificates", headers=auth_headers)
        assert response.status_code == 200
        
        certs = response.json()
        if not certs:
            pytest.skip("No certificates found")
        
        # Try to access the PDF
        cert_url = certs[0].get("certificate_url")
        if cert_url:
            pdf_response = requests.get(f"{BASE_URL}{cert_url}")
            assert pdf_response.status_code == 200, f"Certificate PDF not accessible: {cert_url}"
            assert pdf_response.headers.get("content-type", "").startswith("application/pdf") or len(pdf_response.content) > 1000
            print("PASS: Certificate PDF is accessible")


class TestAdminSettings:
    """Test 6: GET /api/academy/settings returns settings including stripe_settings"""
    
    @pytest.fixture(scope="class")
    def auth_headers(self):
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": "admin@peyconsultants.ca",
            "password": "Admin123!"
        })
        if response.status_code != 200:
            pytest.skip("Auth failed")
        token = response.json().get("access_token")
        return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    
    def test_get_settings_with_stripe(self, auth_headers):
        """Test admin settings endpoint returns stripe_settings and allow_invoice_payment"""
        response = requests.get(f"{BASE_URL}/api/academy/settings", headers=auth_headers)
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        assert "stripe_settings" in data, "Missing stripe_settings"
        assert "allow_invoice_payment" in data, "Missing allow_invoice_payment"
        assert "intro_title" in data
        
        stripe = data["stripe_settings"]
        assert isinstance(stripe, dict)
        assert "publishable_key" in stripe
        assert "secret_key" in stripe
        assert "mode" in stripe
        
        print(f"PASS: Settings include stripe_settings (mode: {stripe.get('mode')}) and allow_invoice_payment: {data.get('allow_invoice_payment')}")
    
    def test_update_settings(self, auth_headers):
        """Test updating settings"""
        payload = {
            "allow_invoice_payment": True,
            "notification_email": "test-notification@test.com"
        }
        
        response = requests.put(f"{BASE_URL}/api/academy/settings", json=payload, headers=auth_headers)
        assert response.status_code == 200
        
        data = response.json()
        assert data["allow_invoice_payment"] == True
        print("PASS: Settings update successful")


class TestCleanup:
    """Cleanup test data"""
    
    @pytest.fixture(scope="class")
    def auth_headers(self):
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": "admin@peyconsultants.ca",
            "password": "Admin123!"
        })
        if response.status_code != 200:
            return {}
        token = response.json().get("access_token")
        return {"Authorization": f"Bearer {token}"}
    
    def test_cleanup_test_registrations(self, auth_headers):
        """Clean up TEST_ prefixed registrations"""
        if not auth_headers:
            pytest.skip("No auth")
        
        response = requests.get(f"{BASE_URL}/api/academy/registrations", headers=auth_headers)
        if response.status_code != 200:
            return
        
        for reg in response.json():
            name = f"{reg.get('first_name', '')} {reg.get('last_name', '')}".strip()
            if name.startswith("TEST_") or reg.get('email', '').startswith('test_'):
                requests.delete(f"{BASE_URL}/api/academy/registrations/{reg['id']}", headers=auth_headers)
                print(f"Cleaned up registration: {name}")
        
        print("Cleanup complete")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
