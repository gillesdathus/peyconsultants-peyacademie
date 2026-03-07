#!/usr/bin/env python3
"""
Comprehensive Backend API Testing for PEY Consultants
Tests all major API endpoints including auth, clients, projects, files, etc.
"""

import requests
import sys
import json
from datetime import datetime
from pathlib import Path
import tempfile
import os

class PEYConsultantsAPITester:
    def __init__(self, base_url="https://academy-preview-7.preview.emergentagent.com"):
        self.base_url = base_url
        self.token = None
        self.user_data = None
        self.tests_run = 0
        self.tests_passed = 0
        self.test_results = []
        
        # Test data storage
        self.created_client_id = None
        self.created_project_id = None
        self.created_file_id = None
        self.created_required_doc_id = None

    def log_test(self, name, success, details="", response_data=None):
        """Log test result"""
        self.tests_run += 1
        if success:
            self.tests_passed += 1
            print(f"✅ {name}")
        else:
            print(f"❌ {name} - {details}")
        
        self.test_results.append({
            "name": name,
            "success": success,
            "details": details,
            "response_data": response_data
        })

    def make_request(self, method, endpoint, data=None, files=None, expected_status=200):
        """Make HTTP request with proper headers"""
        url = f"{self.base_url}/api/{endpoint}"
        headers = {'Content-Type': 'application/json'}
        
        if self.token:
            headers['Authorization'] = f'Bearer {self.token}'
        
        if files:
            # Remove Content-Type for file uploads
            headers.pop('Content-Type', None)
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=30)
            elif method == 'POST':
                if files:
                    response = requests.post(url, headers={k: v for k, v in headers.items() if k != 'Content-Type'}, files=files, data=data, timeout=30)
                else:
                    response = requests.post(url, json=data, headers=headers, timeout=30)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=headers, timeout=30)
            elif method == 'DELETE':
                response = requests.delete(url, headers=headers, timeout=30)
            else:
                raise ValueError(f"Unsupported method: {method}")

            success = response.status_code == expected_status
            response_data = None
            
            try:
                response_data = response.json()
            except:
                response_data = {"text": response.text[:200]}

            return success, response_data, response.status_code

        except Exception as e:
            return False, {"error": str(e)}, 0

    # ==================== AUTHENTICATION TESTS ====================
    
    def test_health_check(self):
        """Test API health endpoint"""
        success, data, status = self.make_request('GET', 'health')
        self.log_test("Health Check", success, f"Status: {status}", data)
        return success

    def test_admin_login(self):
        """Test admin login with provided credentials"""
        login_data = {
            "email": "admin@peyconsultants.ca",
            "password": "Admin123!"
        }
        
        success, data, status = self.make_request('POST', 'auth/login', login_data)
        
        if success and 'access_token' in data:
            self.token = data['access_token']
            self.user_data = data.get('user', {})
            self.log_test("Admin Login", True, f"Logged in as {self.user_data.get('email')}")
            return True
        else:
            self.log_test("Admin Login", False, f"Status: {status}, Response: {data}")
            return False

    def test_get_current_user(self):
        """Test getting current user info"""
        if not self.token:
            self.log_test("Get Current User", False, "No token available")
            return False
        
        success, data, status = self.make_request('GET', 'auth/me')
        self.log_test("Get Current User", success, f"Status: {status}", data)
        return success

    def test_user_registration(self):
        """Test user registration"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        register_data = {
            "email": f"test_user_{timestamp}@example.com",
            "password": "TestPass123!",
            "nom": "Test",
            "prenom": "User",
            "role": "client"
        }
        
        success, data, status = self.make_request('POST', 'auth/register', register_data)
        self.log_test("User Registration", success, f"Status: {status}", data)
        return success

    # ==================== CLIENT MANAGEMENT TESTS ====================
    
    def test_create_client(self):
        """Test creating a new client"""
        if not self.token:
            self.log_test("Create Client", False, "No authentication token")
            return False
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        client_data = {
            "nom_entreprise": f"Test Company {timestamp}",
            "adresse": "123 Test Street, Montreal, QC",
            "telephone": "514-555-0123",
            "email_contact": f"contact_{timestamp}@testcompany.com",
            "personne_contact": "Jean Dupont"
        }
        
        success, data, status = self.make_request('POST', 'clients/', client_data, expected_status=200)
        
        if success and 'id' in data:
            self.created_client_id = data['id']
            self.log_test("Create Client", True, f"Created client ID: {self.created_client_id}")
            return True
        else:
            self.log_test("Create Client", False, f"Status: {status}, Response: {data}")
            return False

    def test_get_clients(self):
        """Test retrieving all clients"""
        if not self.token:
            self.log_test("Get Clients", False, "No authentication token")
            return False
        
        success, data, status = self.make_request('GET', 'clients/')
        
        if success:
            client_count = len(data) if isinstance(data, list) else 0
            self.log_test("Get Clients", True, f"Retrieved {client_count} clients")
            return True
        else:
            self.log_test("Get Clients", False, f"Status: {status}, Response: {data}")
            return False

    def test_get_client_by_id(self):
        """Test retrieving a specific client"""
        if not self.token or not self.created_client_id:
            self.log_test("Get Client by ID", False, "No token or client ID")
            return False
        
        success, data, status = self.make_request('GET', f'clients/{self.created_client_id}')
        self.log_test("Get Client by ID", success, f"Status: {status}", data)
        return success

    # ==================== PROJECT MANAGEMENT TESTS ====================
    
    def test_create_project(self):
        """Test creating a new project"""
        if not self.token or not self.created_client_id:
            self.log_test("Create Project", False, "No token or client ID")
            return False
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        project_data = {
            "client_id": self.created_client_id,
            "nom": f"Test Project {timestamp}",
            "description": "Test project for API validation",
            "statut": "actif"
        }
        
        success, data, status = self.make_request('POST', 'projects/', project_data, expected_status=200)
        
        if success and 'id' in data:
            self.created_project_id = data['id']
            self.log_test("Create Project", True, f"Created project ID: {self.created_project_id}")
            return True
        else:
            self.log_test("Create Project", False, f"Status: {status}, Response: {data}")
            return False

    def test_get_projects(self):
        """Test retrieving all projects"""
        if not self.token:
            self.log_test("Get Projects", False, "No authentication token")
            return False
        
        success, data, status = self.make_request('GET', 'projects/')
        
        if success:
            project_count = len(data) if isinstance(data, list) else 0
            self.log_test("Get Projects", True, f"Retrieved {project_count} projects")
            return True
        else:
            self.log_test("Get Projects", False, f"Status: {status}, Response: {data}")
            return False

    def test_get_project_by_id(self):
        """Test retrieving a specific project"""
        if not self.token or not self.created_project_id:
            self.log_test("Get Project by ID", False, "No token or project ID")
            return False
        
        success, data, status = self.make_request('GET', f'projects/{self.created_project_id}')
        self.log_test("Get Project by ID", success, f"Status: {status}", data)
        return success

    # ==================== FOLDER MANAGEMENT TESTS ====================
    
    def test_create_folder(self):
        """Test creating a folder in project"""
        if not self.token or not self.created_project_id:
            self.log_test("Create Folder", False, "No token or project ID")
            return False
        
        folder_data = {
            "project_id": self.created_project_id,
            "nom": "Test Folder",
            "dossier_parent_id": None
        }
        
        success, data, status = self.make_request('POST', 'folders/', folder_data, expected_status=200)
        self.log_test("Create Folder", success, f"Status: {status}", data)
        return success

    def test_get_project_folders(self):
        """Test retrieving project folders"""
        if not self.token or not self.created_project_id:
            self.log_test("Get Project Folders", False, "No token or project ID")
            return False
        
        success, data, status = self.make_request('GET', f'folders/project/{self.created_project_id}')
        
        if success:
            folder_count = len(data) if isinstance(data, list) else 0
            self.log_test("Get Project Folders", True, f"Retrieved {folder_count} folders")
            return True
        else:
            self.log_test("Get Project Folders", False, f"Status: {status}, Response: {data}")
            return False

    # ==================== FILE MANAGEMENT TESTS ====================
    
    def test_file_upload(self):
        """Test file upload functionality"""
        if not self.token or not self.created_project_id:
            self.log_test("File Upload", False, "No token or project ID")
            return False
        
        # Create a temporary test file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write("This is a test file for PEY Consultants API testing.")
            temp_file_path = f.name
        
        try:
            # Use query parameters for file upload as expected by the API
            url = f"{self.base_url}/api/files/upload?project_id={self.created_project_id}"
            headers = {'Authorization': f'Bearer {self.token}'}
            
            with open(temp_file_path, 'rb') as f:
                files = {'file': ('test_document.txt', f, 'text/plain')}
                
                response = requests.post(url, headers=headers, files=files, timeout=30)
                success = response.status_code == 200
                
                try:
                    response_data = response.json()
                except:
                    response_data = {"text": response.text[:200]}
                
                if success and 'id' in response_data:
                    self.created_file_id = response_data['id']
                    self.log_test("File Upload", True, f"Uploaded file ID: {self.created_file_id}")
                    return True
                else:
                    self.log_test("File Upload", False, f"Status: {response.status_code}, Response: {response_data}")
                    return False
        
        except Exception as e:
            self.log_test("File Upload", False, f"Error: {str(e)}")
            return False
        
        finally:
            # Clean up temp file
            try:
                os.unlink(temp_file_path)
            except:
                pass

    def test_get_project_files(self):
        """Test retrieving project files"""
        if not self.token or not self.created_project_id:
            self.log_test("Get Project Files", False, "No token or project ID")
            return False
        
        success, data, status = self.make_request('GET', f'files/project/{self.created_project_id}')
        
        if success:
            file_count = len(data) if isinstance(data, list) else 0
            self.log_test("Get Project Files", True, f"Retrieved {file_count} files")
            return True
        else:
            self.log_test("Get Project Files", False, f"Status: {status}, Response: {data}")
            return False

    def test_update_file_status(self):
        """Test updating file status"""
        if not self.token or not self.created_file_id:
            self.log_test("Update File Status", False, "No token or file ID")
            return False
        
        status_data = {"statut": "approuve"}
        success, data, status = self.make_request('PUT', f'files/{self.created_file_id}/status', status_data)
        self.log_test("Update File Status", success, f"Status: {status}", data)
        return success

    def test_file_search(self):
        """Test file search functionality"""
        if not self.token:
            self.log_test("File Search", False, "No authentication token")
            return False
        
        success, data, status = self.make_request('GET', 'files/search/query?q=test')
        
        if success:
            result_count = len(data) if isinstance(data, list) else 0
            self.log_test("File Search", True, f"Found {result_count} files")
            return True
        else:
            self.log_test("File Search", False, f"Status: {status}, Response: {data}")
            return False

    # ==================== NOTIFICATION TESTS ====================
    
    def test_get_notifications(self):
        """Test retrieving notifications"""
        if not self.token:
            self.log_test("Get Notifications", False, "No authentication token")
            return False
        
        success, data, status = self.make_request('GET', 'notifications/')
        
        if success:
            notif_count = len(data) if isinstance(data, list) else 0
            self.log_test("Get Notifications", True, f"Retrieved {notif_count} notifications")
            return True
        else:
            self.log_test("Get Notifications", False, f"Status: {status}, Response: {data}")
            return False

    def test_get_unread_count(self):
        """Test getting unread notification count"""
        if not self.token:
            self.log_test("Get Unread Count", False, "No authentication token")
            return False
        
        success, data, status = self.make_request('GET', 'notifications/unread/count')
        self.log_test("Get Unread Count", success, f"Status: {status}", data)
        return success

    # ==================== CONTACT FORM TESTS ====================
    
    def test_contact_submission(self):
        """Test contact form submission"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        contact_data = {
            "nom": "Test Contact",
            "email": f"test_{timestamp}@example.com",
            "telephone": "514-555-0199",
            "entreprise": "Test Company",
            "message": "This is a test contact form submission for API validation."
        }
        
        success, data, status = self.make_request('POST', 'contact/', contact_data, expected_status=200)
        self.log_test("Contact Submission", success, f"Status: {status}", data)
        return success

    def test_get_contacts(self):
        """Test retrieving contact submissions (admin only)"""
        if not self.token:
            self.log_test("Get Contacts", False, "No authentication token")
            return False
        
        success, data, status = self.make_request('GET', 'contact/')
        
        if success:
            contact_count = len(data) if isinstance(data, list) else 0
            self.log_test("Get Contacts", True, f"Retrieved {contact_count} contacts")
            return True
        else:
            self.log_test("Get Contacts", False, f"Status: {status}, Response: {data}")
            return False

    # ==================== REQUIRED DOCUMENTS TESTS ====================
    
    def test_create_required_document(self):
        """Test creating a required document for a project"""
        if not self.token or not self.created_project_id:
            self.log_test("Create Required Document", False, "No token or project ID")
            return False
        
        doc_data = {
            "project_id": self.created_project_id,
            "titre": "Test Required Document",
            "description": "This is a test required document for API validation"
        }
        
        success, data, status = self.make_request('POST', 'required-documents/', doc_data, expected_status=200)
        
        if success and 'id' in data:
            self.created_required_doc_id = data['id']
            self.log_test("Create Required Document", True, f"Created required doc ID: {self.created_required_doc_id}")
            return True
        else:
            self.log_test("Create Required Document", False, f"Status: {status}, Response: {data}")
            return False

    def test_get_required_documents(self):
        """Test retrieving required documents for a project"""
        if not self.token or not self.created_project_id:
            self.log_test("Get Required Documents", False, "No token or project ID")
            return False
        
        success, data, status = self.make_request('GET', f'required-documents/project/{self.created_project_id}')
        
        if success:
            doc_count = len(data) if isinstance(data, list) else 0
            self.log_test("Get Required Documents", True, f"Retrieved {doc_count} required documents")
            return True
        else:
            self.log_test("Get Required Documents", False, f"Status: {status}, Response: {data}")
            return False

    def test_upload_required_document(self):
        """Test uploading a file for a required document"""
        if not self.token or not hasattr(self, 'created_required_doc_id'):
            self.log_test("Upload Required Document", False, "No token or required doc ID")
            return False
        
        # Create a temporary test file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write("This is a test file for required document upload.")
            temp_file_path = f.name
        
        try:
            url = f"{self.base_url}/api/required-documents/{self.created_required_doc_id}/upload"
            headers = {'Authorization': f'Bearer {self.token}'}
            
            with open(temp_file_path, 'rb') as f:
                files = {'file': ('required_doc_test.txt', f, 'text/plain')}
                
                response = requests.post(url, headers=headers, files=files, timeout=30)
                success = response.status_code == 200
                
                try:
                    response_data = response.json()
                except:
                    response_data = {"text": response.text[:200]}
                
                if success:
                    self.log_test("Upload Required Document", True, f"Uploaded required document file")
                    return True
                else:
                    self.log_test("Upload Required Document", False, f"Status: {response.status_code}, Response: {response_data}")
                    return False
        
        except Exception as e:
            self.log_test("Upload Required Document", False, f"Error: {str(e)}")
            return False
        
        finally:
            # Clean up temp file
            try:
                os.unlink(temp_file_path)
            except:
                pass

    # ==================== ADMIN DASHBOARD TESTS ====================
    
    def test_admin_dashboard(self):
        """Test admin dashboard data"""
        if not self.token:
            self.log_test("Admin Dashboard", False, "No authentication token")
            return False
        
        success, data, status = self.make_request('GET', 'admin/dashboard')
        
        if success and 'stats' in data:
            stats = data['stats']
            self.log_test("Admin Dashboard", True, f"Stats: {stats}")
            return True
        else:
            self.log_test("Admin Dashboard", False, f"Status: {status}, Response: {data}")
            return False

    def test_audit_log(self):
        """Test audit log retrieval"""
        if not self.token:
            self.log_test("Audit Log", False, "No authentication token")
            return False
        
        success, data, status = self.make_request('GET', 'admin/audit-log')
        
        if success:
            log_count = len(data) if isinstance(data, list) else 0
            self.log_test("Audit Log", True, f"Retrieved {log_count} audit entries")
            return True
        else:
            self.log_test("Audit Log", False, f"Status: {status}, Response: {data}")
            return False

    # ==================== MAIN TEST RUNNER ====================
    
    def run_all_tests(self):
        """Run all API tests in sequence"""
        print(f"🚀 Starting PEY Consultants API Tests")
        print(f"📍 Base URL: {self.base_url}")
        print("=" * 60)
        
        # Basic connectivity
        self.test_health_check()
        
        # Authentication tests
        if self.test_admin_login():
            self.test_get_current_user()
            self.test_user_registration()
            
            # Client management tests
            if self.test_create_client():
                self.test_get_clients()
                self.test_get_client_by_id()
                
                # Project management tests
                if self.test_create_project():
                    self.test_get_projects()
                    self.test_get_project_by_id()
                    
                    # Folder tests
                    self.test_create_folder()
                    self.test_get_project_folders()
                    
                    # File management tests
                    if self.test_file_upload():
                        self.test_get_project_files()
                        self.test_update_file_status()
                    
                    self.test_file_search()
                    
                    # Required documents tests
                    if self.test_create_required_document():
                        self.test_get_required_documents()
                        self.test_upload_required_document()
            
            # Notification tests
            self.test_get_notifications()
            self.test_get_unread_count()
            
            # Contact form tests
            self.test_contact_submission()
            self.test_get_contacts()
            
            # Admin tests
            self.test_admin_dashboard()
            self.test_audit_log()
        
        # Print summary
        print("=" * 60)
        print(f"📊 Test Results: {self.tests_passed}/{self.tests_run} passed")
        
        if self.tests_passed == self.tests_run:
            print("🎉 All tests passed!")
            return 0
        else:
            print(f"⚠️  {self.tests_run - self.tests_passed} tests failed")
            return 1

def main():
    """Main function"""
    tester = PEYConsultantsAPITester()
    return tester.run_all_tests()

if __name__ == "__main__":
    sys.exit(main())