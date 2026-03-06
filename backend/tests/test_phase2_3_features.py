"""
Phase 2/3 Backend API Tests for PEY Consultants
Tests: Client Profile, Messaging, Archives, File Comments, Document Approval, Export
"""
import pytest
import requests
import os
import uuid

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', '').rstrip('/')

# Test credentials
ADMIN_EMAIL = "admin@peyconsultants.ca"
ADMIN_PASSWORD = "Admin123!"


class TestSetup:
    """Setup and authentication tests"""
    
    @pytest.fixture(scope="class")
    def auth_token(self):
        """Get admin authentication token"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        assert response.status_code == 200, f"Login failed: {response.text}"
        data = response.json()
        assert "access_token" in data
        return data["access_token"]
    
    @pytest.fixture(scope="class")
    def auth_headers(self, auth_token):
        """Get headers with auth token"""
        return {"Authorization": f"Bearer {auth_token}"}
    
    def test_health_check(self):
        """Test API health endpoint"""
        response = requests.get(f"{BASE_URL}/api/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        print("✓ Health check passed")


class TestClientProfile:
    """Client Profile API tests"""
    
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
    def test_client(self, auth_headers):
        """Create a test client for profile tests"""
        client_data = {
            "nom_entreprise": f"TEST_ProfileClient_{uuid.uuid4().hex[:8]}",
            "personne_contact": "Test Contact",
            "email_contact": f"test_{uuid.uuid4().hex[:8]}@test.com",
            "telephone": "514-555-0001",
            "adresse": "123 Test Street"
        }
        response = requests.post(f"{BASE_URL}/api/clients", json=client_data, headers=auth_headers)
        assert response.status_code in [200, 201], f"Create client failed: {response.text}"
        return response.json()
    
    def test_get_client_profile(self, auth_headers, test_client):
        """Test GET /api/clients/{id}/profile - extended profile with stats"""
        response = requests.get(f"{BASE_URL}/api/clients/{test_client['id']}/profile", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        
        # Verify profile fields
        assert data["id"] == test_client["id"]
        assert data["nom_entreprise"] == test_client["nom_entreprise"]
        assert "projets_count" in data
        assert "fichiers_count" in data
        assert "statut" in data
        print(f"✓ Client profile retrieved: {data['nom_entreprise']}, projects: {data['projets_count']}, files: {data['fichiers_count']}")
    
    def test_get_client_projects(self, auth_headers, test_client):
        """Test GET /api/clients/{id}/projects - client's projects list"""
        response = requests.get(f"{BASE_URL}/api/clients/{test_client['id']}/projects", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        print(f"✓ Client projects retrieved: {len(data)} projects")
    
    def test_get_client_files(self, auth_headers, test_client):
        """Test GET /api/clients/{id}/files - all files across projects"""
        response = requests.get(f"{BASE_URL}/api/clients/{test_client['id']}/files", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        print(f"✓ Client files retrieved: {len(data)} files")
    
    def test_get_client_required_documents(self, auth_headers, test_client):
        """Test GET /api/clients/{id}/required-documents"""
        response = requests.get(f"{BASE_URL}/api/clients/{test_client['id']}/required-documents", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        print(f"✓ Client required documents retrieved: {len(data)} docs")
    
    def test_update_client_status(self, auth_headers, test_client):
        """Test PUT /api/clients/{id}/status - update active/inactive"""
        # Set to inactive
        response = requests.put(f"{BASE_URL}/api/clients/{test_client['id']}/status?statut=inactif", headers=auth_headers)
        assert response.status_code == 200
        
        # Verify change
        profile_response = requests.get(f"{BASE_URL}/api/clients/{test_client['id']}/profile", headers=auth_headers)
        assert profile_response.status_code == 200
        assert profile_response.json()["statut"] == "inactif"
        
        # Set back to active
        response = requests.put(f"{BASE_URL}/api/clients/{test_client['id']}/status?statut=actif", headers=auth_headers)
        assert response.status_code == 200
        print("✓ Client status update works")


class TestMessaging:
    """Internal Messaging API tests"""
    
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
    def test_client(self, auth_headers):
        """Create a test client for messaging tests"""
        client_data = {
            "nom_entreprise": f"TEST_MsgClient_{uuid.uuid4().hex[:8]}",
            "personne_contact": "Msg Contact",
            "email_contact": f"msg_{uuid.uuid4().hex[:8]}@test.com"
        }
        response = requests.post(f"{BASE_URL}/api/clients", json=client_data, headers=auth_headers)
        assert response.status_code in [200, 201], f"Create client failed: {response.text}"
        return response.json()
    
    def test_send_message(self, auth_headers, test_client):
        """Test POST /api/messages - send a message"""
        message_data = {
            "client_id": test_client["id"],
            "contenu": f"Test message {uuid.uuid4().hex[:8]}"
        }
        response = requests.post(f"{BASE_URL}/api/messages", json=message_data, headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        
        assert data["client_id"] == test_client["id"]
        assert data["contenu"] == message_data["contenu"]
        assert "id" in data
        assert "created_at" in data
        print(f"✓ Message sent: {data['id']}")
        return data
    
    def test_get_client_messages(self, auth_headers, test_client):
        """Test GET /api/messages/client/{client_id} - get messages for client"""
        # First send a message
        message_data = {
            "client_id": test_client["id"],
            "contenu": f"Test message for retrieval {uuid.uuid4().hex[:8]}"
        }
        requests.post(f"{BASE_URL}/api/messages", json=message_data, headers=auth_headers)
        
        # Get messages
        response = requests.get(f"{BASE_URL}/api/messages/client/{test_client['id']}", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        
        assert isinstance(data, list)
        assert len(data) > 0
        assert data[0]["client_id"] == test_client["id"]
        print(f"✓ Client messages retrieved: {len(data)} messages")
    
    def test_mark_message_read(self, auth_headers, test_client):
        """Test PUT /api/messages/{id}/read - mark message as read"""
        # Send a message first
        message_data = {
            "client_id": test_client["id"],
            "contenu": f"Test message to mark read {uuid.uuid4().hex[:8]}"
        }
        send_response = requests.post(f"{BASE_URL}/api/messages", json=message_data, headers=auth_headers)
        message_id = send_response.json()["id"]
        
        # Mark as read
        response = requests.put(f"{BASE_URL}/api/messages/{message_id}/read", headers=auth_headers)
        assert response.status_code == 200
        print(f"✓ Message marked as read: {message_id}")


class TestArchives:
    """Archive API tests"""
    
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
    def test_project(self, auth_headers):
        """Create a test project for archive tests"""
        # First create a client
        client_data = {
            "nom_entreprise": f"TEST_ArchiveClient_{uuid.uuid4().hex[:8]}",
            "personne_contact": "Archive Contact",
            "email_contact": f"archive_{uuid.uuid4().hex[:8]}@test.com"
        }
        client_response = requests.post(f"{BASE_URL}/api/clients", json=client_data, headers=auth_headers)
        client = client_response.json()
        
        # Create project
        project_data = {
            "nom": f"TEST_ArchiveProject_{uuid.uuid4().hex[:8]}",
            "client_id": client["id"],
            "description": "Test project for archiving"
        }
        response = requests.post(f"{BASE_URL}/api/projects", json=project_data, headers=auth_headers)
        assert response.status_code in [200, 201], f"Create project failed: {response.text}"
        return response.json()
    
    def test_archive_project(self, auth_headers, test_project):
        """Test POST /api/archive/project/{id} - archive a project"""
        response = requests.post(f"{BASE_URL}/api/archive/project/{test_project['id']}", headers=auth_headers)
        assert response.status_code == 200
        print(f"✓ Project archived: {test_project['id']}")
    
    def test_get_archived_projects(self, auth_headers):
        """Test GET /api/archive/projects - list archived projects"""
        response = requests.get(f"{BASE_URL}/api/archive/projects", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        print(f"✓ Archived projects retrieved: {len(data)} projects")
    
    def test_restore_project(self, auth_headers, test_project):
        """Test POST /api/archive/project/{id}/restore - restore archived project"""
        # First ensure it's archived
        requests.post(f"{BASE_URL}/api/archive/project/{test_project['id']}", headers=auth_headers)
        
        # Restore
        response = requests.post(f"{BASE_URL}/api/archive/project/{test_project['id']}/restore", headers=auth_headers)
        assert response.status_code == 200
        print(f"✓ Project restored: {test_project['id']}")
    
    def test_get_archived_files(self, auth_headers):
        """Test GET /api/archive/files - list archived files"""
        response = requests.get(f"{BASE_URL}/api/archive/files", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        print(f"✓ Archived files retrieved: {len(data)} files")


class TestFileComments:
    """File Comments API tests"""
    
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
    def test_file(self, auth_headers):
        """Get an existing file or create test data"""
        # Get existing projects
        projects_response = requests.get(f"{BASE_URL}/api/projects", headers=auth_headers)
        projects = projects_response.json()
        
        if projects:
            # Get files from first project
            files_response = requests.get(f"{BASE_URL}/api/files/project/{projects[0]['id']}", headers=auth_headers)
            files = files_response.json()
            if files:
                return files[0]
        
        # If no files exist, skip test
        pytest.skip("No files available for comment testing")
    
    def test_add_file_comment(self, auth_headers, test_file):
        """Test POST /api/comments/file/{file_id} - add comment to file"""
        comment_data = {
            "contenu": f"Test comment {uuid.uuid4().hex[:8]}"
        }
        response = requests.post(f"{BASE_URL}/api/comments/file/{test_file['id']}", json=comment_data, headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        
        assert data["file_id"] == test_file["id"]
        assert data["contenu"] == comment_data["contenu"]
        assert "id" in data
        assert "user_nom" in data
        print(f"✓ Comment added to file: {data['id']}")
    
    def test_get_file_comments(self, auth_headers, test_file):
        """Test GET /api/comments/file/{file_id} - get file comments"""
        response = requests.get(f"{BASE_URL}/api/comments/file/{test_file['id']}", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        
        assert isinstance(data, list)
        print(f"✓ File comments retrieved: {len(data)} comments")


class TestDocumentApproval:
    """Document Approval Workflow API tests"""
    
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
    def test_file(self, auth_headers):
        """Get an existing file for approval testing"""
        projects_response = requests.get(f"{BASE_URL}/api/projects", headers=auth_headers)
        projects = projects_response.json()
        
        if projects:
            files_response = requests.get(f"{BASE_URL}/api/files/project/{projects[0]['id']}", headers=auth_headers)
            files = files_response.json()
            if files:
                return files[0]
        
        pytest.skip("No files available for approval testing")
    
    def test_approve_file(self, auth_headers, test_file):
        """Test POST /api/files/{file_id}/approve - approve a file"""
        approval_data = {
            "status": "approuve",
            "commentaire": "Approved for testing"
        }
        response = requests.post(f"{BASE_URL}/api/files/{test_file['id']}/approve", json=approval_data, headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        
        assert data["statut"] == "approuve"
        print(f"✓ File approved: {test_file['id']}")
    
    def test_reject_file_requires_comment(self, auth_headers, test_file):
        """Test that rejecting a file requires a comment"""
        approval_data = {
            "status": "refuse"
            # No comment - should fail
        }
        response = requests.post(f"{BASE_URL}/api/files/{test_file['id']}/approve", json=approval_data, headers=auth_headers)
        assert response.status_code == 400
        print("✓ Rejection without comment correctly rejected")
    
    def test_request_corrections(self, auth_headers, test_file):
        """Test POST /api/files/{file_id}/approve - request corrections"""
        approval_data = {
            "status": "corrections_demandees",
            "commentaire": "Please fix the formatting"
        }
        response = requests.post(f"{BASE_URL}/api/files/{test_file['id']}/approve", json=approval_data, headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        
        assert data["statut"] == "corrections_demandees"
        print(f"✓ Corrections requested for file: {test_file['id']}")


class TestExport:
    """Export API tests"""
    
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
    
    def test_export_project_zip_endpoint_exists(self, auth_headers):
        """Test GET /api/export/project/{id} - verify endpoint exists"""
        # Get a project
        projects_response = requests.get(f"{BASE_URL}/api/projects", headers=auth_headers)
        projects = projects_response.json()
        
        if not projects:
            pytest.skip("No projects available for export testing")
        
        # Test export endpoint (may return 200 with zip or error if no files)
        response = requests.get(f"{BASE_URL}/api/export/project/{projects[0]['id']}", headers=auth_headers, stream=True)
        # Accept 200 (success) or 404 (no files to export)
        assert response.status_code in [200, 404]
        print(f"✓ Export endpoint accessible for project: {projects[0]['id']}")


class TestCleanup:
    """Cleanup test data"""
    
    def test_cleanup_test_clients(self):
        """Clean up TEST_ prefixed clients"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        if response.status_code != 200:
            return
        
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Get all clients
        clients_response = requests.get(f"{BASE_URL}/api/clients", headers=headers)
        if clients_response.status_code == 200:
            clients = clients_response.json()
            for client in clients:
                if client["nom_entreprise"].startswith("TEST_"):
                    requests.delete(f"{BASE_URL}/api/clients/{client['id']}", headers=headers)
        
        print("✓ Test data cleanup completed")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
