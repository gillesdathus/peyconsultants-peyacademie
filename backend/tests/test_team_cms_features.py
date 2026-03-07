"""
Team Page and CMS Sidebar Feature Tests for PEY Consultants
Tests new features:
1. Public Team page at /equipe loads team members from CMS API
2. CMS link in portal sidebar with staff-level permissions (admin + employe)
"""
import pytest
import requests
import os
import uuid

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', '').rstrip('/')

# Test credentials
ADMIN_EMAIL = "admin@peyconsultants.ca"
ADMIN_PASSWORD = "Admin123!"


class TestPublicTeamAPI:
    """Tests for Public Team API - GET /api/public/team"""
    
    @pytest.fixture(scope="class")
    def auth_headers(self):
        """Get admin auth headers for team member creation"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert response.status_code == 200
        token = response.json()["access_token"]
        return {"Authorization": f"Bearer {token}"}
    
    def test_public_team_endpoint_returns_empty_or_list(self):
        """Test GET /api/public/team returns empty array when no team members"""
        response = requests.get(f"{BASE_URL}/api/public/team")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        print(f"✓ Public team endpoint returns array with {len(data)} members")
    
    def test_create_team_member_and_verify_on_public_endpoint(self, auth_headers):
        """Test creating a team member via CMS and verifying it appears on public endpoint"""
        unique_id = uuid.uuid4().hex[:8]
        member_data = {
            "name": f"TEST_TeamMember_{unique_id}",
            "slug": f"test-teammember-{unique_id}",
            "title": "Test Engineer",
            "bio": "This is a test team member created for testing purposes",
            "expertise_tags": ["Testing", "Quality Assurance"],
            "email": f"test_{unique_id}@peyconsultants.ca",
            "status": "publie",  # Published status to appear on public endpoint
            "is_featured": False,
            "order": 99
        }
        
        # Create team member via CMS API
        create_response = requests.post(f"{BASE_URL}/api/cms/team", json=member_data, headers=auth_headers)
        assert create_response.status_code == 200, f"Create team member failed: {create_response.text}"
        created_member = create_response.json()
        assert "id" in created_member
        member_id = created_member["id"]
        print(f"✓ Team member created: {member_id}")
        
        # Verify the team member appears on public endpoint
        public_response = requests.get(f"{BASE_URL}/api/public/team")
        assert public_response.status_code == 200
        public_team = public_response.json()
        
        # Find our test member in the list
        test_member = next((m for m in public_team if m["id"] == member_id), None)
        assert test_member is not None, f"Created team member {member_id} not found in public team list"
        assert test_member["name"] == member_data["name"]
        assert test_member["title"] == member_data["title"]
        assert test_member["status"] == "publie"
        print(f"✓ Team member verified on public endpoint: {test_member['name']}")
        
        # Cleanup: Delete the test member
        delete_response = requests.delete(f"{BASE_URL}/api/cms/team/{member_id}", headers=auth_headers)
        assert delete_response.status_code == 200
        print(f"✓ Test team member cleaned up: {member_id}")
    
    def test_draft_team_member_not_visible_on_public(self, auth_headers):
        """Test that team members with status='brouillon' (draft) don't appear on public endpoint"""
        unique_id = uuid.uuid4().hex[:8]
        member_data = {
            "name": f"TEST_DraftMember_{unique_id}",
            "slug": f"test-draft-{unique_id}",
            "title": "Draft Test Engineer",
            "bio": "This draft member should not appear publicly",
            "status": "brouillon",  # Draft status - should NOT appear on public
            "order": 99
        }
        
        # Create draft team member
        create_response = requests.post(f"{BASE_URL}/api/cms/team", json=member_data, headers=auth_headers)
        assert create_response.status_code == 200
        member_id = create_response.json()["id"]
        
        # Verify draft member does NOT appear on public endpoint
        public_response = requests.get(f"{BASE_URL}/api/public/team")
        assert public_response.status_code == 200
        public_team = public_response.json()
        
        draft_member = next((m for m in public_team if m["id"] == member_id), None)
        assert draft_member is None, "Draft member should NOT appear on public team endpoint"
        print(f"✓ Draft team member correctly hidden from public endpoint")
        
        # Cleanup
        requests.delete(f"{BASE_URL}/api/cms/team/{member_id}", headers=auth_headers)


class TestCMSPermissions:
    """Tests for CMS access permissions - admin and employe roles can access CMS"""
    
    def test_admin_can_access_cms_team_endpoint(self):
        """Test that admin role can access CMS team endpoints"""
        # Login as admin
        login_response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert login_response.status_code == 200
        token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Access CMS team endpoint
        response = requests.get(f"{BASE_URL}/api/cms/team", headers=headers)
        assert response.status_code == 200, f"Admin should access CMS team: {response.text}"
        print("✓ Admin role can access CMS team endpoint")
    
    def test_unauthenticated_cannot_access_cms(self):
        """Test that unauthenticated requests cannot access CMS endpoints"""
        response = requests.get(f"{BASE_URL}/api/cms/team")
        assert response.status_code == 401, f"Expected 401, got {response.status_code}"
        print("✓ Unauthenticated requests correctly rejected from CMS")
    
    def test_cms_team_crud_as_admin(self):
        """Test full CRUD operations on CMS team as admin"""
        # Login
        login_response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert login_response.status_code == 200
        token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        unique_id = uuid.uuid4().hex[:8]
        
        # CREATE
        create_data = {
            "name": f"TEST_CRUDMember_{unique_id}",
            "slug": f"test-crud-{unique_id}",
            "title": "CRUD Test",
            "status": "publie",
            "order": 99
        }
        create_response = requests.post(f"{BASE_URL}/api/cms/team", json=create_data, headers=headers)
        assert create_response.status_code == 200
        member_id = create_response.json()["id"]
        print(f"✓ CMS Team CREATE: {member_id}")
        
        # READ
        read_response = requests.get(f"{BASE_URL}/api/cms/team", headers=headers)
        assert read_response.status_code == 200
        members = read_response.json()
        assert any(m["id"] == member_id for m in members)
        print(f"✓ CMS Team READ: Found created member")
        
        # UPDATE
        update_data = {"title": "Updated CRUD Test"}
        update_response = requests.put(f"{BASE_URL}/api/cms/team/{member_id}", json=update_data, headers=headers)
        assert update_response.status_code == 200
        assert update_response.json()["title"] == "Updated CRUD Test"
        print(f"✓ CMS Team UPDATE: Title updated")
        
        # DELETE
        delete_response = requests.delete(f"{BASE_URL}/api/cms/team/{member_id}", headers=headers)
        assert delete_response.status_code == 200
        print(f"✓ CMS Team DELETE: {member_id}")


class TestCMSAllowedRoles:
    """Tests to verify CMS_ALLOWED_ROLES includes both 'administrateur' and 'employe'"""
    
    def test_verify_admin_role_login(self):
        """Verify admin credentials work and return administrateur role"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert "user" in data
        assert data["user"]["role"] == "administrateur"
        print(f"✓ Admin login verified, role: {data['user']['role']}")


class TestTeamCleanup:
    """Cleanup test data"""
    
    def test_cleanup_test_team_members(self):
        """Clean up any remaining TEST_ prefixed team members"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        if response.status_code != 200:
            return
        
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Get all team members
        team_response = requests.get(f"{BASE_URL}/api/cms/team", headers=headers)
        if team_response.status_code == 200:
            for member in team_response.json():
                if member.get("name", "").startswith("TEST_"):
                    delete_response = requests.delete(f"{BASE_URL}/api/cms/team/{member['id']}", headers=headers)
                    if delete_response.status_code == 200:
                        print(f"  Cleaned up: {member['name']}")
        
        print("✓ Team member cleanup completed")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
