"""
CMS API Tests for PEY Consultants
Tests: Services, Formations, Team, Projects, Partners, Media, Settings, Search
"""
import pytest
import requests
import os
import uuid
import io

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', '').rstrip('/')

# Test credentials
ADMIN_EMAIL = "admin@peyconsultants.ca"
ADMIN_PASSWORD = "Admin123!"


class TestCMSSetup:
    """Setup and authentication tests"""
    
    def test_health_check(self):
        """Test API health endpoint"""
        response = requests.get(f"{BASE_URL}/api/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        print("✓ Health check passed")
    
    def test_admin_login(self):
        """Test admin authentication"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert response.status_code == 200, f"Login failed: {response.text}"
        data = response.json()
        assert "access_token" in data
        print("✓ Admin login successful")


class TestCMSServicesCRUD:
    """CMS Services CRUD tests"""
    
    @pytest.fixture(scope="class")
    def auth_headers(self):
        """Get admin auth headers"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert response.status_code == 200
        token = response.json()["access_token"]
        return {"Authorization": f"Bearer {token}"}
    
    @pytest.fixture(scope="class")
    def created_service(self, auth_headers):
        """Create a test service"""
        unique_id = uuid.uuid4().hex[:8]
        service_data = {
            "title": f"TEST_Service_{unique_id}",
            "slug": f"test-service-{unique_id}",
            "short_description": "Test service description",
            "full_description": "Full test service description",
            "icon": "Droplets",
            "bullet_points": ["Point 1", "Point 2"],
            "status": "publie",
            "is_featured": True,
            "order": 99
        }
        response = requests.post(f"{BASE_URL}/api/cms/services", json=service_data, headers=auth_headers)
        assert response.status_code == 200, f"Create service failed: {response.text}"
        data = response.json()
        assert "id" in data
        print(f"✓ Service created: {data['id']}")
        return data
    
    def test_create_service(self, created_service):
        """Test POST /api/cms/services - create service"""
        assert created_service["title"].startswith("TEST_Service_")
        assert created_service["status"] == "publie"
        print("✓ Service creation verified")
    
    def test_get_services_admin(self, auth_headers):
        """Test GET /api/cms/services - list all services (admin)"""
        response = requests.get(f"{BASE_URL}/api/cms/services", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        print(f"✓ Admin services list retrieved: {len(data)} services")
    
    def test_update_service(self, auth_headers, created_service):
        """Test PUT /api/cms/services/{id} - update service"""
        update_data = {
            "title": f"UPDATED_{created_service['title']}",
            "short_description": "Updated description"
        }
        response = requests.put(f"{BASE_URL}/api/cms/services/{created_service['id']}", json=update_data, headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["title"].startswith("UPDATED_")
        assert data["short_description"] == "Updated description"
        print(f"✓ Service updated: {data['id']}")
    
    def test_get_public_services(self):
        """Test GET /api/public/services - public services list"""
        response = requests.get(f"{BASE_URL}/api/public/services")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        # All returned services should be published
        for service in data:
            assert service["status"] == "publie"
        print(f"✓ Public services retrieved: {len(data)} published services")
    
    def test_get_public_services_featured(self):
        """Test GET /api/public/services?featured_only=true"""
        response = requests.get(f"{BASE_URL}/api/public/services?featured_only=true")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        for service in data:
            assert service["is_featured"] == True
        print(f"✓ Featured services retrieved: {len(data)} services")
    
    def test_delete_service(self, auth_headers, created_service):
        """Test DELETE /api/cms/services/{id} - delete service"""
        response = requests.delete(f"{BASE_URL}/api/cms/services/{created_service['id']}", headers=auth_headers)
        assert response.status_code == 200
        
        # Verify deletion
        get_response = requests.get(f"{BASE_URL}/api/cms/services", headers=auth_headers)
        services = get_response.json()
        service_ids = [s["id"] for s in services]
        assert created_service["id"] not in service_ids
        print(f"✓ Service deleted: {created_service['id']}")


class TestCMSFormationsCRUD:
    """CMS Formations CRUD tests"""
    
    @pytest.fixture(scope="class")
    def auth_headers(self):
        """Get admin auth headers"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert response.status_code == 200
        token = response.json()["access_token"]
        return {"Authorization": f"Bearer {token}"}
    
    @pytest.fixture(scope="class")
    def created_formation(self, auth_headers):
        """Create a test formation"""
        unique_id = uuid.uuid4().hex[:8]
        formation_data = {
            "title": f"TEST_Formation_{unique_id}",
            "slug": f"test-formation-{unique_id}",
            "short_intro": "Test formation intro",
            "description": "Full formation description",
            "learning_outcomes": ["Outcome 1", "Outcome 2"],
            "collaborator": "Test Partner",
            "status": "publie",
            "is_featured": False,
            "order": 99
        }
        response = requests.post(f"{BASE_URL}/api/cms/formations", json=formation_data, headers=auth_headers)
        assert response.status_code == 200, f"Create formation failed: {response.text}"
        data = response.json()
        assert "id" in data
        print(f"✓ Formation created: {data['id']}")
        return data
    
    def test_create_formation(self, created_formation):
        """Test POST /api/cms/formations - create formation"""
        assert created_formation["title"].startswith("TEST_Formation_")
        assert created_formation["status"] == "publie"
        print("✓ Formation creation verified")
    
    def test_update_formation(self, auth_headers, created_formation):
        """Test PUT /api/cms/formations/{id} - update formation"""
        update_data = {
            "title": f"UPDATED_{created_formation['title']}",
            "short_intro": "Updated intro"
        }
        response = requests.put(f"{BASE_URL}/api/cms/formations/{created_formation['id']}", json=update_data, headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["title"].startswith("UPDATED_")
        print(f"✓ Formation updated: {data['id']}")
    
    def test_get_public_formations(self):
        """Test GET /api/public/formations - public formations list"""
        response = requests.get(f"{BASE_URL}/api/public/formations")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        for formation in data:
            assert formation["status"] == "publie"
        print(f"✓ Public formations retrieved: {len(data)} formations")
    
    def test_delete_formation(self, auth_headers, created_formation):
        """Test DELETE /api/cms/formations/{id} - delete formation"""
        response = requests.delete(f"{BASE_URL}/api/cms/formations/{created_formation['id']}", headers=auth_headers)
        assert response.status_code == 200
        print(f"✓ Formation deleted: {created_formation['id']}")


class TestCMSTeamCRUD:
    """CMS Team Members CRUD tests"""
    
    @pytest.fixture(scope="class")
    def auth_headers(self):
        """Get admin auth headers"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert response.status_code == 200
        token = response.json()["access_token"]
        return {"Authorization": f"Bearer {token}"}
    
    @pytest.fixture(scope="class")
    def created_member(self, auth_headers):
        """Create a test team member"""
        unique_id = uuid.uuid4().hex[:8]
        member_data = {
            "name": f"TEST_Member_{unique_id}",
            "slug": f"test-member-{unique_id}",
            "title": "Test Engineer",
            "bio": "Test bio description",
            "expertise_tags": ["Testing", "Quality"],
            "email": f"test_{unique_id}@test.com",
            "status": "publie",
            "is_featured": False,
            "order": 99
        }
        response = requests.post(f"{BASE_URL}/api/cms/team", json=member_data, headers=auth_headers)
        assert response.status_code == 200, f"Create team member failed: {response.text}"
        data = response.json()
        assert "id" in data
        print(f"✓ Team member created: {data['id']}")
        return data
    
    def test_create_team_member(self, created_member):
        """Test POST /api/cms/team - create team member"""
        assert created_member["name"].startswith("TEST_Member_")
        assert created_member["status"] == "publie"
        print("✓ Team member creation verified")
    
    def test_update_team_member(self, auth_headers, created_member):
        """Test PUT /api/cms/team/{id} - update team member"""
        update_data = {
            "name": f"UPDATED_{created_member['name']}",
            "title": "Senior Test Engineer"
        }
        response = requests.put(f"{BASE_URL}/api/cms/team/{created_member['id']}", json=update_data, headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["name"].startswith("UPDATED_")
        assert data["title"] == "Senior Test Engineer"
        print(f"✓ Team member updated: {data['id']}")
    
    def test_get_public_team(self):
        """Test GET /api/public/team - public team list"""
        response = requests.get(f"{BASE_URL}/api/public/team")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        for member in data:
            assert member["status"] == "publie"
        print(f"✓ Public team retrieved: {len(data)} members")
    
    def test_delete_team_member(self, auth_headers, created_member):
        """Test DELETE /api/cms/team/{id} - delete team member"""
        response = requests.delete(f"{BASE_URL}/api/cms/team/{created_member['id']}", headers=auth_headers)
        assert response.status_code == 200
        print(f"✓ Team member deleted: {created_member['id']}")


class TestCMSProjectsCRUD:
    """CMS Public Projects CRUD tests"""
    
    @pytest.fixture(scope="class")
    def auth_headers(self):
        """Get admin auth headers"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert response.status_code == 200
        token = response.json()["access_token"]
        return {"Authorization": f"Bearer {token}"}
    
    @pytest.fixture(scope="class")
    def created_project(self, auth_headers):
        """Create a test CMS project"""
        unique_id = uuid.uuid4().hex[:8]
        project_data = {
            "title": f"TEST_Project_{unique_id}",
            "slug": f"test-project-{unique_id}",
            "location": "Montreal, QC",
            "category": "Infrastructure",
            "short_description": "Test project short description",
            "full_description": "Full test project description",
            "client_name": "Test Client",
            "year": 2024,
            "services_used": ["Service 1", "Service 2"],
            "status": "publie",
            "is_featured": True,
            "order": 99
        }
        response = requests.post(f"{BASE_URL}/api/cms/projects", json=project_data, headers=auth_headers)
        assert response.status_code == 200, f"Create CMS project failed: {response.text}"
        data = response.json()
        assert "id" in data
        print(f"✓ CMS Project created: {data['id']}")
        return data
    
    def test_create_project(self, created_project):
        """Test POST /api/cms/projects - create CMS project"""
        assert created_project["title"].startswith("TEST_Project_")
        assert created_project["status"] == "publie"
        print("✓ CMS Project creation verified")
    
    def test_update_project(self, auth_headers, created_project):
        """Test PUT /api/cms/projects/{id} - update CMS project"""
        update_data = {
            "title": f"UPDATED_{created_project['title']}",
            "location": "Toronto, ON"
        }
        response = requests.put(f"{BASE_URL}/api/cms/projects/{created_project['id']}", json=update_data, headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["title"].startswith("UPDATED_")
        assert data["location"] == "Toronto, ON"
        print(f"✓ CMS Project updated: {data['id']}")
    
    def test_get_public_projects(self):
        """Test GET /api/public/projects - public projects list"""
        response = requests.get(f"{BASE_URL}/api/public/projects")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        for project in data:
            assert project["status"] == "publie"
        print(f"✓ Public projects retrieved: {len(data)} projects")
    
    def test_get_public_projects_featured(self):
        """Test GET /api/public/projects?featured_only=true"""
        response = requests.get(f"{BASE_URL}/api/public/projects?featured_only=true")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        for project in data:
            assert project["is_featured"] == True
        print(f"✓ Featured projects retrieved: {len(data)} projects")
    
    def test_delete_project(self, auth_headers, created_project):
        """Test DELETE /api/cms/projects/{id} - delete CMS project"""
        response = requests.delete(f"{BASE_URL}/api/cms/projects/{created_project['id']}", headers=auth_headers)
        assert response.status_code == 200
        print(f"✓ CMS Project deleted: {created_project['id']}")


class TestCMSPartnersCRUD:
    """CMS Partners CRUD tests"""
    
    @pytest.fixture(scope="class")
    def auth_headers(self):
        """Get admin auth headers"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert response.status_code == 200
        token = response.json()["access_token"]
        return {"Authorization": f"Bearer {token}"}
    
    @pytest.fixture(scope="class")
    def created_partner(self, auth_headers):
        """Create a test partner"""
        unique_id = uuid.uuid4().hex[:8]
        partner_data = {
            "name": f"TEST_Partner_{unique_id}",
            "website_url": "https://test-partner.com",
            "is_visible": True,
            "order": 99
        }
        response = requests.post(f"{BASE_URL}/api/cms/partners", json=partner_data, headers=auth_headers)
        assert response.status_code == 200, f"Create partner failed: {response.text}"
        data = response.json()
        assert "id" in data
        print(f"✓ Partner created: {data['id']}")
        return data
    
    def test_create_partner(self, created_partner):
        """Test POST /api/cms/partners - create partner"""
        assert created_partner["name"].startswith("TEST_Partner_")
        assert created_partner["is_visible"] == True
        print("✓ Partner creation verified")
    
    def test_update_partner(self, auth_headers, created_partner):
        """Test PUT /api/cms/partners/{id} - update partner"""
        update_data = {
            "name": f"UPDATED_{created_partner['name']}",
            "is_visible": False
        }
        response = requests.put(f"{BASE_URL}/api/cms/partners/{created_partner['id']}", json=update_data, headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["name"].startswith("UPDATED_")
        assert data["is_visible"] == False
        print(f"✓ Partner updated: {data['id']}")
    
    def test_get_public_partners(self):
        """Test GET /api/public/partners - public partners list"""
        response = requests.get(f"{BASE_URL}/api/public/partners")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        # All returned partners should be visible
        for partner in data:
            assert partner["is_visible"] == True
        print(f"✓ Public partners retrieved: {len(data)} partners")
    
    def test_delete_partner(self, auth_headers, created_partner):
        """Test DELETE /api/cms/partners/{id} - delete partner"""
        response = requests.delete(f"{BASE_URL}/api/cms/partners/{created_partner['id']}", headers=auth_headers)
        assert response.status_code == 200
        print(f"✓ Partner deleted: {created_partner['id']}")


class TestCMSSettings:
    """CMS Site Settings tests"""
    
    @pytest.fixture(scope="class")
    def auth_headers(self):
        """Get admin auth headers"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert response.status_code == 200
        token = response.json()["access_token"]
        return {"Authorization": f"Bearer {token}"}
    
    def test_get_public_settings(self):
        """Test GET /api/public/settings - get site settings"""
        response = requests.get(f"{BASE_URL}/api/public/settings")
        assert response.status_code == 200
        data = response.json()
        assert "company_name" in data
        assert "email" in data
        assert "id" in data
        print(f"✓ Public settings retrieved: {data['company_name']}")
    
    def test_update_settings(self, auth_headers):
        """Test PUT /api/cms/settings - update site settings"""
        # First get current settings
        get_response = requests.get(f"{BASE_URL}/api/public/settings")
        current_settings = get_response.json()
        
        update_data = {
            "company_name": current_settings.get("company_name", "PEY Consultants Inc."),
            "tagline": "Updated tagline for testing",
            "email": current_settings.get("email", "info@peyconsultants.ca"),
            "address": current_settings.get("address", "Montréal, Québec, Canada"),
            "footer_text": current_settings.get("footer_text", "Test footer"),
            "copyright_text": current_settings.get("copyright_text", "© {year} PEY"),
            "developer_credit": "DG Solutions",
            "developer_url": "https://www.dgsolutionscanada.com",
            "social_links": current_settings.get("social_links", {}),
            "primary_cta_text": current_settings.get("primary_cta_text", "Contact"),
            "secondary_cta_text": current_settings.get("secondary_cta_text", "Learn More"),
            "seo_title": current_settings.get("seo_title", "PEY"),
            "seo_description": current_settings.get("seo_description", "Desc"),
            "seo_keywords": current_settings.get("seo_keywords", [])
        }
        response = requests.put(f"{BASE_URL}/api/cms/settings", json=update_data, headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["tagline"] == "Updated tagline for testing"
        print("✓ Settings updated successfully")
        
        # Restore original tagline
        update_data["tagline"] = current_settings.get("tagline", "Experts en hydrologie urbaine")
        requests.put(f"{BASE_URL}/api/cms/settings", json=update_data, headers=auth_headers)


class TestCMSMedia:
    """CMS Media Upload tests"""
    
    @pytest.fixture(scope="class")
    def auth_headers(self):
        """Get admin auth headers"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert response.status_code == 200
        token = response.json()["access_token"]
        return {"Authorization": f"Bearer {token}"}
    
    def test_upload_media(self, auth_headers):
        """Test POST /api/cms/media/upload - upload an image"""
        # Create a simple test image (1x1 pixel PNG)
        png_data = bytes([
            0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A,  # PNG signature
            0x00, 0x00, 0x00, 0x0D, 0x49, 0x48, 0x44, 0x52,  # IHDR chunk
            0x00, 0x00, 0x00, 0x01, 0x00, 0x00, 0x00, 0x01,
            0x08, 0x02, 0x00, 0x00, 0x00, 0x90, 0x77, 0x53,
            0xDE, 0x00, 0x00, 0x00, 0x0C, 0x49, 0x44, 0x41,  # IDAT chunk
            0x54, 0x08, 0xD7, 0x63, 0xF8, 0xFF, 0xFF, 0x3F,
            0x00, 0x05, 0xFE, 0x02, 0xFE, 0xDC, 0xCC, 0x59,
            0xE7, 0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4E,  # IEND chunk
            0x44, 0xAE, 0x42, 0x60, 0x82
        ])
        
        files = {
            'file': ('test_image.png', io.BytesIO(png_data), 'image/png')
        }
        
        response = requests.post(
            f"{BASE_URL}/api/cms/media/upload?folder=test&alt_text=Test+Image",
            files=files,
            headers=auth_headers
        )
        assert response.status_code == 200, f"Upload failed: {response.text}"
        data = response.json()
        
        assert "id" in data
        assert data["file_type"] == "image"
        assert data["url"].startswith("/uploads/cms/")
        print(f"✓ Media uploaded: {data['id']}, URL: {data['url']}")
        return data
    
    def test_list_media(self, auth_headers):
        """Test GET /api/cms/media - list all media"""
        response = requests.get(f"{BASE_URL}/api/cms/media", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        print(f"✓ Media list retrieved: {len(data)} files")
    
    def test_delete_media(self, auth_headers):
        """Test DELETE /api/cms/media/{id} - delete media"""
        # First upload a file to delete
        png_data = bytes([
            0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A,
            0x00, 0x00, 0x00, 0x0D, 0x49, 0x48, 0x44, 0x52,
            0x00, 0x00, 0x00, 0x01, 0x00, 0x00, 0x00, 0x01,
            0x08, 0x02, 0x00, 0x00, 0x00, 0x90, 0x77, 0x53,
            0xDE, 0x00, 0x00, 0x00, 0x0C, 0x49, 0x44, 0x41,
            0x54, 0x08, 0xD7, 0x63, 0xF8, 0xFF, 0xFF, 0x3F,
            0x00, 0x05, 0xFE, 0x02, 0xFE, 0xDC, 0xCC, 0x59,
            0xE7, 0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4E,
            0x44, 0xAE, 0x42, 0x60, 0x82
        ])
        
        files = {
            'file': ('delete_test.png', io.BytesIO(png_data), 'image/png')
        }
        
        upload_response = requests.post(
            f"{BASE_URL}/api/cms/media/upload?folder=test",
            files=files,
            headers=auth_headers
        )
        assert upload_response.status_code == 200
        media_id = upload_response.json()["id"]
        
        # Delete the uploaded file
        delete_response = requests.delete(f"{BASE_URL}/api/cms/media/{media_id}", headers=auth_headers)
        assert delete_response.status_code == 200
        print(f"✓ Media deleted: {media_id}")


class TestGlobalSearch:
    """Global Search API tests"""
    
    @pytest.fixture(scope="class")
    def auth_headers(self):
        """Get admin auth headers"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert response.status_code == 200
        token = response.json()["access_token"]
        return {"Authorization": f"Bearer {token}"}
    
    def test_search_requires_auth(self):
        """Test that search endpoint requires authentication"""
        response = requests.get(f"{BASE_URL}/api/search?q=test")
        assert response.status_code == 401
        print("✓ Search endpoint requires authentication")
    
    def test_search_with_query(self, auth_headers):
        """Test GET /api/search?q=eau - search across collections"""
        response = requests.get(f"{BASE_URL}/api/search?q=eau", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        
        assert "query" in data
        assert data["query"] == "eau"
        assert "total" in data
        assert "results" in data
        
        # Verify result structure
        results = data["results"]
        assert "projets" in results
        assert "fichiers" in results
        assert "messages" in results
        assert "services" in results
        assert "formations" in results
        
        print(f"✓ Search returned {data['total']} results across collections")
    
    def test_search_empty_query(self, auth_headers):
        """Test search with short query - should fail validation"""
        response = requests.get(f"{BASE_URL}/api/search?q=", headers=auth_headers)
        # Empty query should fail validation
        assert response.status_code == 422
        print("✓ Empty search query correctly rejected")


class TestMediaServing:
    """Test that uploaded media files are served correctly"""
    
    @pytest.fixture(scope="class")
    def auth_headers(self):
        """Get admin auth headers"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert response.status_code == 200
        token = response.json()["access_token"]
        return {"Authorization": f"Bearer {token}"}
    
    def test_uploaded_media_served(self, auth_headers):
        """Test that uploaded media is accessible via /uploads/cms/..."""
        # Upload a test file
        png_data = bytes([
            0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A,
            0x00, 0x00, 0x00, 0x0D, 0x49, 0x48, 0x44, 0x52,
            0x00, 0x00, 0x00, 0x01, 0x00, 0x00, 0x00, 0x01,
            0x08, 0x02, 0x00, 0x00, 0x00, 0x90, 0x77, 0x53,
            0xDE, 0x00, 0x00, 0x00, 0x0C, 0x49, 0x44, 0x41,
            0x54, 0x08, 0xD7, 0x63, 0xF8, 0xFF, 0xFF, 0x3F,
            0x00, 0x05, 0xFE, 0x02, 0xFE, 0xDC, 0xCC, 0x59,
            0xE7, 0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4E,
            0x44, 0xAE, 0x42, 0x60, 0x82
        ])
        
        files = {
            'file': ('serve_test.png', io.BytesIO(png_data), 'image/png')
        }
        
        upload_response = requests.post(
            f"{BASE_URL}/api/cms/media/upload?folder=serve_test",
            files=files,
            headers=auth_headers
        )
        assert upload_response.status_code == 200
        media_data = upload_response.json()
        media_url = media_data["url"]
        media_id = media_data["id"]
        
        # Try to access the file via the URL
        file_response = requests.get(f"{BASE_URL}{media_url}")
        assert file_response.status_code == 200, f"Failed to serve file at {media_url}: {file_response.status_code}"
        assert file_response.headers.get("content-type", "").startswith("image/")
        print(f"✓ Media served correctly at {media_url}")
        
        # Cleanup
        requests.delete(f"{BASE_URL}/api/cms/media/{media_id}", headers=auth_headers)


class TestCMSCleanup:
    """Cleanup test data"""
    
    def test_cleanup_test_data(self):
        """Clean up any remaining TEST_ prefixed CMS data"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        if response.status_code != 200:
            return
        
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Cleanup services
        services_response = requests.get(f"{BASE_URL}/api/cms/services", headers=headers)
        if services_response.status_code == 200:
            for service in services_response.json():
                if service.get("title", "").startswith("TEST_") or service.get("title", "").startswith("UPDATED_TEST_"):
                    requests.delete(f"{BASE_URL}/api/cms/services/{service['id']}", headers=headers)
        
        # Cleanup formations
        formations_response = requests.get(f"{BASE_URL}/api/cms/formations", headers=headers)
        if formations_response.status_code == 200:
            for formation in formations_response.json():
                if formation.get("title", "").startswith("TEST_") or formation.get("title", "").startswith("UPDATED_TEST_"):
                    requests.delete(f"{BASE_URL}/api/cms/formations/{formation['id']}", headers=headers)
        
        # Cleanup team members
        team_response = requests.get(f"{BASE_URL}/api/cms/team", headers=headers)
        if team_response.status_code == 200:
            for member in team_response.json():
                if member.get("name", "").startswith("TEST_") or member.get("name", "").startswith("UPDATED_TEST_"):
                    requests.delete(f"{BASE_URL}/api/cms/team/{member['id']}", headers=headers)
        
        # Cleanup CMS projects
        projects_response = requests.get(f"{BASE_URL}/api/cms/projects", headers=headers)
        if projects_response.status_code == 200:
            for project in projects_response.json():
                if project.get("title", "").startswith("TEST_") or project.get("title", "").startswith("UPDATED_TEST_"):
                    requests.delete(f"{BASE_URL}/api/cms/projects/{project['id']}", headers=headers)
        
        # Cleanup partners
        partners_response = requests.get(f"{BASE_URL}/api/cms/partners", headers=headers)
        if partners_response.status_code == 200:
            for partner in partners_response.json():
                if partner.get("name", "").startswith("TEST_") or partner.get("name", "").startswith("UPDATED_TEST_"):
                    requests.delete(f"{BASE_URL}/api/cms/partners/{partner['id']}", headers=headers)
        
        print("✓ Test data cleanup completed")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
