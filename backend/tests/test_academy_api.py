"""
PEY aCADemie Backend API Tests
Tests all CRUD operations for academy module: categories, trainings, instructors, registrations, settings
"""
import pytest
import requests
import os

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', 'https://academy-preview-7.preview.emergentagent.com')

# Test credentials
ADMIN_EMAIL = "admin@peyconsultants.ca"
ADMIN_PASSWORD = "Admin123!"


@pytest.fixture(scope="module")
def api_client():
    """Shared requests session"""
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})
    return session


@pytest.fixture(scope="module")
def auth_token(api_client):
    """Get authentication token for admin user"""
    response = api_client.post(f"{BASE_URL}/api/auth/login", json={
        "email": ADMIN_EMAIL,
        "password": ADMIN_PASSWORD
    })
    assert response.status_code == 200, f"Login failed: {response.text}"
    return response.json().get("access_token")


@pytest.fixture(scope="module")
def authenticated_client(api_client, auth_token):
    """Session with auth header"""
    api_client.headers.update({"Authorization": f"Bearer {auth_token}"})
    return api_client


# ==================== PUBLIC ENDPOINTS ====================

class TestPublicEndpoints:
    """Tests for public academy endpoints (no auth required)"""
    
    def test_public_settings_returns_safe_data(self, api_client):
        """Public settings should NOT return Stripe keys"""
        response = api_client.get(f"{BASE_URL}/api/public/academy/settings")
        assert response.status_code == 200
        data = response.json()
        # Should have public fields
        assert "intro_title" in data
        # Should NOT have stripe_settings
        assert "stripe_settings" not in data
        assert "secret_key" not in str(data)
        print(f"Public settings: {list(data.keys())}")
    
    def test_public_categories_list(self, api_client):
        """Public categories endpoint returns active categories"""
        response = api_client.get(f"{BASE_URL}/api/public/academy/categories")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        print(f"Found {len(data)} public categories")
    
    def test_public_trainings_list(self, api_client):
        """Public trainings returns published trainings with enriched data"""
        response = api_client.get(f"{BASE_URL}/api/public/academy/trainings")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        if len(data) > 0:
            training = data[0]
            # Check for enriched fields
            assert "category_name" in training or training.get("category_id") is None
            print(f"Found {len(data)} public trainings")
    
    def test_public_training_by_slug(self, api_client):
        """Get training by slug"""
        # First get list to find a slug
        list_response = api_client.get(f"{BASE_URL}/api/public/academy/trainings")
        assert list_response.status_code == 200
        trainings = list_response.json()
        
        if len(trainings) > 0:
            slug = trainings[0]["slug"]
            response = api_client.get(f"{BASE_URL}/api/public/academy/trainings/{slug}")
            assert response.status_code == 200
            data = response.json()
            assert data["slug"] == slug
            print(f"Training by slug '{slug}': {data.get('title')}")
        else:
            pytest.skip("No trainings to test")
    
    def test_public_training_not_found(self, api_client):
        """Nonexistent slug returns 404"""
        response = api_client.get(f"{BASE_URL}/api/public/academy/trainings/nonexistent-training-xyz")
        assert response.status_code == 404


# ==================== ADMIN CATEGORIES ====================

class TestAdminCategories:
    """CRUD tests for academy categories (admin only)"""
    
    def test_categories_requires_auth(self, api_client):
        """Categories endpoint requires authentication"""
        # Use a fresh session without auth
        fresh_client = requests.Session()
        response = fresh_client.get(f"{BASE_URL}/api/academy/categories")
        assert response.status_code in [401, 403]
    
    def test_list_categories(self, authenticated_client):
        """List all categories"""
        response = authenticated_client.get(f"{BASE_URL}/api/academy/categories")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        print(f"Found {len(data)} admin categories")
    
    def test_create_update_delete_category(self, authenticated_client):
        """Full CRUD cycle for category"""
        # CREATE
        create_data = {
            "name": "TEST_Category_Delete",
            "slug": "test-category-delete",
            "description": "Test category for deletion",
            "order": 99,
            "is_active": True
        }
        create_response = authenticated_client.post(f"{BASE_URL}/api/academy/categories", json=create_data)
        assert create_response.status_code == 200
        created = create_response.json()
        assert created["name"] == create_data["name"]
        assert "id" in created
        cat_id = created["id"]
        print(f"Created category: {cat_id}")
        
        # UPDATE
        update_data = {"name": "TEST_Category_Updated"}
        update_response = authenticated_client.put(f"{BASE_URL}/api/academy/categories/{cat_id}", json=update_data)
        assert update_response.status_code == 200
        updated = update_response.json()
        assert updated["name"] == "TEST_Category_Updated"
        print(f"Updated category name to: {updated['name']}")
        
        # DELETE
        delete_response = authenticated_client.delete(f"{BASE_URL}/api/academy/categories/{cat_id}")
        assert delete_response.status_code == 200
        print(f"Deleted category: {cat_id}")
        
        # Verify deleted
        list_response = authenticated_client.get(f"{BASE_URL}/api/academy/categories")
        cats = list_response.json()
        assert not any(c["id"] == cat_id for c in cats)


# ==================== ADMIN INSTRUCTORS ====================

class TestAdminInstructors:
    """CRUD tests for academy instructors (admin only)"""
    
    def test_list_instructors(self, authenticated_client):
        """List all instructors"""
        response = authenticated_client.get(f"{BASE_URL}/api/academy/instructors")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        print(f"Found {len(data)} instructors")
    
    def test_create_update_delete_instructor(self, authenticated_client):
        """Full CRUD cycle for instructor"""
        # CREATE
        create_data = {
            "name": "TEST_Instructor_Delete",
            "slug": "test-instructor-delete",
            "title": "Test Expert",
            "bio": "Test bio for instructor",
            "expertise_areas": ["Testing", "QA"],
            "is_active": True
        }
        create_response = authenticated_client.post(f"{BASE_URL}/api/academy/instructors", json=create_data)
        assert create_response.status_code == 200
        created = create_response.json()
        assert created["name"] == create_data["name"]
        inst_id = created["id"]
        print(f"Created instructor: {inst_id}")
        
        # UPDATE
        update_data = {"title": "Senior Test Expert"}
        update_response = authenticated_client.put(f"{BASE_URL}/api/academy/instructors/{inst_id}", json=update_data)
        assert update_response.status_code == 200
        updated = update_response.json()
        assert updated["title"] == "Senior Test Expert"
        
        # DELETE
        delete_response = authenticated_client.delete(f"{BASE_URL}/api/academy/instructors/{inst_id}")
        assert delete_response.status_code == 200
        print(f"Deleted instructor: {inst_id}")


# ==================== ADMIN TRAININGS ====================

class TestAdminTrainings:
    """CRUD tests for academy trainings (admin only)"""
    
    def test_list_trainings(self, authenticated_client):
        """List all trainings"""
        response = authenticated_client.get(f"{BASE_URL}/api/academy/trainings")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        print(f"Found {len(data)} trainings")
    
    def test_create_update_delete_training(self, authenticated_client):
        """Full CRUD cycle for training"""
        # CREATE
        create_data = {
            "title": "TEST_Training_Delete",
            "slug": "test-training-delete",
            "short_description": "Test training for deletion",
            "price": 500.0,
            "mode": "presentiel",
            "status": "brouillon",  # Draft so it won't appear publicly
            "objectives": ["Learn testing", "Understand QA"]
        }
        create_response = authenticated_client.post(f"{BASE_URL}/api/academy/trainings", json=create_data)
        assert create_response.status_code == 200
        created = create_response.json()
        assert created["title"] == create_data["title"]
        training_id = created["id"]
        print(f"Created training: {training_id}")
        
        # GET single training
        get_response = authenticated_client.get(f"{BASE_URL}/api/academy/trainings/{training_id}")
        assert get_response.status_code == 200
        fetched = get_response.json()
        assert fetched["slug"] == "test-training-delete"
        
        # UPDATE
        update_data = {"price": 600.0, "status": "publie"}
        update_response = authenticated_client.put(f"{BASE_URL}/api/academy/trainings/{training_id}", json=update_data)
        assert update_response.status_code == 200
        updated = update_response.json()
        assert updated["price"] == 600.0
        assert updated["status"] == "publie"
        
        # DELETE
        delete_response = authenticated_client.delete(f"{BASE_URL}/api/academy/trainings/{training_id}")
        assert delete_response.status_code == 200
        print(f"Deleted training: {training_id}")

    def test_training_outline_persistence(self, authenticated_client):
        """Test that outline sections and items are properly persisted via PUT"""
        # CREATE a training with initial outline
        create_data = {
            "title": "TEST_Training_Outline",
            "slug": "test-training-outline",
            "short_description": "Test training with outline",
            "price": 500.0,
            "mode": "presentiel",
            "status": "brouillon",
            "outline": [
                {
                    "title": "Section 1 - Introduction",
                    "order": 0,
                    "items": [
                        {"title": "Module 1.1", "description": "First module", "duration": "1h", "order": 0},
                        {"title": "Module 1.2", "description": "Second module", "duration": "2h", "order": 1}
                    ]
                },
                {
                    "title": "Section 2 - Advanced",
                    "order": 1,
                    "items": [
                        {"title": "Module 2.1", "description": "Advanced topic", "duration": "3h", "order": 0}
                    ]
                }
            ]
        }
        create_response = authenticated_client.post(f"{BASE_URL}/api/academy/trainings", json=create_data)
        assert create_response.status_code == 200
        created = create_response.json()
        training_id = created["id"]
        print(f"Created training with outline: {training_id}")
        
        # VERIFY outline was saved
        assert "outline" in created
        assert len(created["outline"]) == 2
        assert created["outline"][0]["title"] == "Section 1 - Introduction"
        assert len(created["outline"][0]["items"]) == 2
        assert created["outline"][1]["title"] == "Section 2 - Advanced"
        assert len(created["outline"][1]["items"]) == 1
        print(f"Initial outline: {len(created['outline'])} sections")
        
        # GET to verify persistence
        get_response = authenticated_client.get(f"{BASE_URL}/api/academy/trainings/{training_id}")
        assert get_response.status_code == 200
        fetched = get_response.json()
        assert len(fetched["outline"]) == 2
        assert fetched["outline"][0]["items"][0]["title"] == "Module 1.1"
        
        # UPDATE - add a new section
        update_outline = [
            {
                "title": "Section 1 - Introduction (Updated)",
                "order": 0,
                "items": [
                    {"title": "Module 1.1", "description": "First module", "duration": "1h", "order": 0}
                ]
            },
            {
                "title": "Section 2 - Advanced",
                "order": 1,
                "items": [
                    {"title": "Module 2.1", "description": "Advanced topic", "duration": "3h", "order": 0}
                ]
            },
            {
                "title": "Section 3 - New Section",
                "order": 2,
                "items": []
            }
        ]
        update_response = authenticated_client.put(
            f"{BASE_URL}/api/academy/trainings/{training_id}", 
            json={"outline": update_outline}
        )
        assert update_response.status_code == 200
        updated = update_response.json()
        assert len(updated["outline"]) == 3
        assert updated["outline"][0]["title"] == "Section 1 - Introduction (Updated)"
        assert len(updated["outline"][0]["items"]) == 1  # Reduced from 2 to 1
        assert updated["outline"][2]["title"] == "Section 3 - New Section"
        print(f"Updated outline: {len(updated['outline'])} sections")
        
        # VERIFY persistence after update
        verify_response = authenticated_client.get(f"{BASE_URL}/api/academy/trainings/{training_id}")
        assert verify_response.status_code == 200
        verified = verify_response.json()
        assert len(verified["outline"]) == 3
        
        # DELETE cleanup
        delete_response = authenticated_client.delete(f"{BASE_URL}/api/academy/trainings/{training_id}")
        assert delete_response.status_code == 200
        print(f"Deleted test training: {training_id}")

    def test_existing_training_outline_has_data(self, authenticated_client):
        """Verify seeded training pcswmm-avance has outline with sections and items"""
        response = authenticated_client.get(f"{BASE_URL}/api/academy/trainings")
        assert response.status_code == 200
        trainings = response.json()
        
        # Find pcswmm-avance training
        pcswmm = next((t for t in trainings if t["slug"] == "pcswmm-avance"), None)
        if not pcswmm:
            pytest.skip("pcswmm-avance training not found")
        
        # Check outline
        assert "outline" in pcswmm
        assert len(pcswmm["outline"]) >= 3, f"Expected at least 3 sections, got {len(pcswmm['outline'])}"
        
        # Check first section has items
        first_section = pcswmm["outline"][0]
        assert "title" in first_section
        assert "items" in first_section
        assert len(first_section["items"]) > 0, "First section should have items"
        
        # Check item structure
        first_item = first_section["items"][0]
        assert "title" in first_item
        print(f"pcswmm-avance outline: {len(pcswmm['outline'])} sections, first section has {len(first_section['items'])} items")




# ==================== ADMIN SETTINGS ====================

class TestAdminSettings:
    """Tests for academy settings (admin only)"""
    
    def test_get_settings(self, authenticated_client):
        """Get academy settings (should include stripe keys)"""
        response = authenticated_client.get(f"{BASE_URL}/api/academy/settings")
        assert response.status_code == 200
        data = response.json()
        assert "intro_title" in data
        # Admin endpoint SHOULD have stripe_settings
        assert "stripe_settings" in data
        print(f"Settings keys: {list(data.keys())}")
    
    def test_update_settings(self, authenticated_client):
        """Update academy settings"""
        # First get current settings
        get_response = authenticated_client.get(f"{BASE_URL}/api/academy/settings")
        current = get_response.json()
        original_subtitle = current.get("hero_subtitle")
        
        # Update
        update_data = {"hero_subtitle": "TEST_Updated Subtitle"}
        update_response = authenticated_client.put(f"{BASE_URL}/api/academy/settings", json=update_data)
        assert update_response.status_code == 200
        updated = update_response.json()
        assert updated["hero_subtitle"] == "TEST_Updated Subtitle"
        
        # Restore original
        restore_response = authenticated_client.put(f"{BASE_URL}/api/academy/settings", json={"hero_subtitle": original_subtitle})
        assert restore_response.status_code == 200
        print("Settings update test passed")


# ==================== REGISTRATIONS ====================

class TestRegistrations:
    """Tests for registration endpoints"""
    
    def test_list_registrations(self, authenticated_client):
        """List all registrations (admin only)"""
        response = authenticated_client.get(f"{BASE_URL}/api/academy/registrations")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        # Check for enriched training_title field
        if len(data) > 0:
            assert "training_title" in data[0] or data[0].get("training_id") is not None
        print(f"Found {len(data)} registrations")
    
    def test_public_registration_creates_record(self, api_client, authenticated_client):
        """Test registration creates record and returns checkout_url or message"""
        # First get a training to register for
        trainings_response = api_client.get(f"{BASE_URL}/api/public/academy/trainings")
        trainings = trainings_response.json()
        
        if len(trainings) == 0:
            pytest.skip("No trainings available for registration test")
        
        training = trainings[0]
        
        # Register (this will try Stripe but fallback gracefully)
        reg_data = {
            "training_id": training["id"],
            "name": "TEST_Registrant_Delete",
            "email": "test-delete@example.com",
            "phone": "514-555-1234",
            "company": "Test Company",
            "num_participants": 1
        }
        
        # Use fresh client without auth for public endpoint
        fresh_client = requests.Session()
        fresh_client.headers.update({"Content-Type": "application/json"})
        
        response = fresh_client.post(f"{BASE_URL}/api/public/academy/register", json=reg_data)
        assert response.status_code == 200
        data = response.json()
        
        # Should have registration_id
        assert "registration_id" in data
        reg_id = data["registration_id"]
        print(f"Registration created: {reg_id}")
        
        # Either checkout_url or message (fallback when Stripe fails)
        assert "checkout_url" in data or "message" in data
        if "checkout_url" in data:
            print(f"Checkout URL provided")
        else:
            print(f"Fallback message: {data.get('message')}")
        
        # Cleanup - delete the test registration
        delete_response = authenticated_client.delete(f"{BASE_URL}/api/academy/registrations/{reg_id}")
        assert delete_response.status_code == 200
        print(f"Deleted test registration: {reg_id}")


# ==================== PAYMENTS ====================

class TestPayments:
    """Tests for payment endpoints"""
    
    def test_list_payments(self, authenticated_client):
        """List all payments (admin only)"""
        response = authenticated_client.get(f"{BASE_URL}/api/academy/payments")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        print(f"Found {len(data)} payment transactions")


# ==================== SEEDED DATA VERIFICATION ====================

class TestSeededData:
    """Verify seeded academy data exists"""
    
    def test_seeded_categories_exist(self, api_client):
        """Check seeded categories exist"""
        response = api_client.get(f"{BASE_URL}/api/public/academy/categories")
        assert response.status_code == 200
        categories = response.json()
        category_slugs = [c["slug"] for c in categories]
        
        # Check expected seeded categories
        expected = ["ingenierie", "maintenance", "gestion-projets", "formation-technique"]
        found = [s for s in expected if s in category_slugs]
        print(f"Found seeded categories: {found}")
        
        # At least some should exist
        assert len(categories) > 0, "Expected at least 1 seeded category"
    
    def test_seeded_trainings_exist(self, api_client):
        """Check seeded trainings exist"""
        response = api_client.get(f"{BASE_URL}/api/public/academy/trainings")
        assert response.status_code == 200
        trainings = response.json()
        training_slugs = [t["slug"] for t in trainings]
        
        # Check expected seeded trainings
        expected = ["pcswmm-avance", "modelisation-hec-ras", "gestion-eaux-pluviales", "autocad-ingenieurs"]
        found = [s for s in expected if s in training_slugs]
        print(f"Found seeded trainings: {found}")
        
        # At least some should exist
        assert len(trainings) > 0, "Expected at least 1 seeded training"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
