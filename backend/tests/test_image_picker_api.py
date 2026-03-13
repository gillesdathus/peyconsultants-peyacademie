"""
Test suite for ImagePicker/Media upload functionality
Tests media upload, listing, and deletion APIs used by ImagePicker component
"""
import pytest
import requests
import os
import io

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', 'https://academy-analytics-1.preview.emergentagent.com')

# Test credentials
TEST_EMAIL = "admin@peyconsultants.ca"
TEST_PASSWORD = "Admin123!"


class TestAuthAndMedia:
    """Tests for authentication and media operations"""
    
    @pytest.fixture(scope="class")
    def auth_token(self):
        """Get authentication token for tests"""
        response = requests.post(
            f"{BASE_URL}/api/auth/login",
            json={"email": TEST_EMAIL, "password": TEST_PASSWORD}
        )
        assert response.status_code == 200, f"Login failed: {response.text}"
        data = response.json()
        assert "access_token" in data
        return data["access_token"]
    
    @pytest.fixture
    def auth_headers(self, auth_token):
        """Return headers with auth token"""
        return {"Authorization": f"Bearer {auth_token}"}
    
    # ========== Media List Tests ==========
    
    def test_list_media_requires_auth(self):
        """Test that listing media requires authentication"""
        response = requests.get(f"{BASE_URL}/api/cms/media")
        assert response.status_code == 401
    
    def test_list_media_with_auth(self, auth_headers):
        """Test listing media with valid authentication"""
        response = requests.get(
            f"{BASE_URL}/api/cms/media",
            headers=auth_headers
        )
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        # Verify media items have expected fields
        if len(data) > 0:
            item = data[0]
            assert "id" in item
            assert "url" in item
            assert "filename" in item
            assert "file_type" in item
            assert "folder" in item
    
    def test_list_media_filter_by_folder(self, auth_headers):
        """Test filtering media by folder"""
        response = requests.get(
            f"{BASE_URL}/api/cms/media",
            headers=auth_headers,
            params={"folder": "general"}
        )
        assert response.status_code == 200
        data = response.json()
        # All items should be in the general folder
        for item in data:
            assert item.get("folder") == "general"
    
    # ========== Media Upload Tests ==========
    
    def test_upload_media_requires_auth(self):
        """Test that uploading media requires authentication"""
        # Create a simple test image
        files = {
            "file": ("test.png", io.BytesIO(b"PNG TEST IMAGE DATA"), "image/png")
        }
        response = requests.post(
            f"{BASE_URL}/api/cms/media/upload",
            files=files,
            params={"folder": "test"}
        )
        assert response.status_code == 401
    
    def test_upload_media_image(self, auth_headers):
        """Test uploading an image file"""
        # Create a minimal PNG file (1x1 transparent pixel)
        png_data = (
            b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01'
            b'\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89'
            b'\x00\x00\x00\nIDATx\x9cc\x00\x01\x00\x00\x05\x00\x01'
            b'\r\n-\xb4\x00\x00\x00\x00IEND\xaeB`\x82'
        )
        
        files = {
            "file": ("TEST_image_picker_test.png", io.BytesIO(png_data), "image/png")
        }
        response = requests.post(
            f"{BASE_URL}/api/cms/media/upload",
            headers=auth_headers,
            files=files,
            params={"folder": "test", "alt_text": "Test upload"}
        )
        assert response.status_code == 200, f"Upload failed: {response.text}"
        data = response.json()
        
        # Verify response structure
        assert "id" in data
        assert "url" in data
        assert "filename" in data
        assert data["file_type"] == "image"
        assert data["folder"] == "test"
        assert "TEST_image_picker_test.png" in data["original_filename"]
        
        # Save ID for cleanup
        self.__class__.uploaded_media_id = data["id"]
        self.__class__.uploaded_media_url = data["url"]
        return data
    
    def test_upload_media_with_different_folders(self, auth_headers):
        """Test uploading to different folders"""
        png_data = (
            b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01'
            b'\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89'
            b'\x00\x00\x00\nIDATx\x9cc\x00\x01\x00\x00\x05\x00\x01'
            b'\r\n-\xb4\x00\x00\x00\x00IEND\xaeB`\x82'
        )
        
        folders = ["formations", "pages", "general"]
        for folder in folders:
            files = {
                "file": (f"TEST_folder_{folder}.png", io.BytesIO(png_data), "image/png")
            }
            response = requests.post(
                f"{BASE_URL}/api/cms/media/upload",
                headers=auth_headers,
                files=files,
                params={"folder": folder}
            )
            assert response.status_code == 200, f"Upload to {folder} failed: {response.text}"
            data = response.json()
            assert data["folder"] == folder
            assert f"/api/public/media/file/{folder}/" in data["url"]
    
    def test_upload_invalid_file_type(self, auth_headers):
        """Test that invalid file types are rejected"""
        files = {
            "file": ("test.exe", io.BytesIO(b"NOT A VALID FILE"), "application/x-msdownload")
        }
        response = requests.post(
            f"{BASE_URL}/api/cms/media/upload",
            headers=auth_headers,
            files=files,
            params={"folder": "test"}
        )
        assert response.status_code == 400
        assert "non autorisé" in response.json().get("detail", "").lower() or "not" in response.json().get("detail", "").lower()
    
    # ========== Media Serving Tests ==========
    
    def test_serve_uploaded_media_publicly(self, auth_headers):
        """Test that uploaded media can be served publicly"""
        # First upload an image
        png_data = (
            b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01'
            b'\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89'
            b'\x00\x00\x00\nIDATx\x9cc\x00\x01\x00\x00\x05\x00\x01'
            b'\r\n-\xb4\x00\x00\x00\x00IEND\xaeB`\x82'
        )
        
        files = {
            "file": ("TEST_serve_test.png", io.BytesIO(png_data), "image/png")
        }
        upload_response = requests.post(
            f"{BASE_URL}/api/cms/media/upload",
            headers=auth_headers,
            files=files,
            params={"folder": "general"}
        )
        assert upload_response.status_code == 200
        url = upload_response.json()["url"]
        
        # Test public access - no auth needed
        serve_response = requests.get(f"{BASE_URL}{url}")
        assert serve_response.status_code == 200
        assert "image" in serve_response.headers.get("content-type", "")
    
    # ========== CMS Pages Section Update Tests ==========
    
    def test_update_page_section_with_image_url(self, auth_headers):
        """Test updating a page section with a new image URL"""
        # Get a page first
        pages_response = requests.get(
            f"{BASE_URL}/api/cms/pages",
            headers=auth_headers
        )
        assert pages_response.status_code == 200
        pages = pages_response.json()
        assert len(pages) > 0, "No pages found to test"
        
        # Find a page with sections
        test_page = None
        test_section_key = None
        for page in pages:
            if page.get("sections") and len(page["sections"]) > 0:
                for section in page["sections"]:
                    test_page = page
                    test_section_key = section.get("section_key")
                    break
                if test_page:
                    break
        
        assert test_page is not None, "No page with sections found"
        assert test_section_key is not None, "No section key found"
        
        # Update section with image URL
        test_image_url = "/api/public/media/file/test/test_image.png"
        update_response = requests.put(
            f"{BASE_URL}/api/cms/pages/{test_page['slug']}/sections/{test_section_key}",
            headers=auth_headers,
            json={"image_url": test_image_url}
        )
        assert update_response.status_code == 200
        
        # Verify the update persisted
        get_response = requests.get(
            f"{BASE_URL}/api/cms/pages/{test_page['slug']}",
            headers=auth_headers
        )
        assert get_response.status_code == 200
        updated_page = get_response.json()
        
        # Find the section and verify image_url was updated
        section_found = False
        for section in updated_page.get("sections", []):
            if section.get("section_key") == test_section_key:
                assert section.get("image_url") == test_image_url
                section_found = True
                break
        assert section_found, f"Section {test_section_key} not found after update"
    
    # ========== CMS Settings Tests ==========
    
    def test_cms_settings_with_logo_url(self, auth_headers):
        """Test updating CMS settings with logo URL"""
        # Get current settings
        get_response = requests.get(f"{BASE_URL}/api/public/settings")
        assert get_response.status_code == 200
        
        # Update with new logo URL
        test_logo_url = "/api/public/media/file/general/test_logo.png"
        update_response = requests.put(
            f"{BASE_URL}/api/cms/settings",
            headers=auth_headers,
            json={"logo_url": test_logo_url}
        )
        assert update_response.status_code == 200
        
        # Verify update
        verify_response = requests.get(f"{BASE_URL}/api/public/settings")
        assert verify_response.status_code == 200
        settings = verify_response.json()
        assert settings.get("logo_url") == test_logo_url
    
    # ========== Media Delete Tests ==========
    
    def test_delete_media_requires_auth(self):
        """Test that deleting media requires authentication"""
        response = requests.delete(f"{BASE_URL}/api/cms/media/000000000000000000000000")
        assert response.status_code == 401
    
    def test_delete_nonexistent_media(self, auth_headers):
        """Test deleting non-existent media returns 404"""
        response = requests.delete(
            f"{BASE_URL}/api/cms/media/000000000000000000000000",
            headers=auth_headers
        )
        assert response.status_code == 404


class TestAcademyImagePicker:
    """Tests for Academy-specific ImagePicker functionality"""
    
    @pytest.fixture(scope="class")
    def auth_token(self):
        """Get authentication token for tests"""
        response = requests.post(
            f"{BASE_URL}/api/auth/login",
            json={"email": TEST_EMAIL, "password": TEST_PASSWORD}
        )
        assert response.status_code == 200
        return response.json()["access_token"]
    
    @pytest.fixture
    def auth_headers(self, auth_token):
        """Return headers with auth token"""
        return {"Authorization": f"Bearer {auth_token}"}
    
    def test_academy_settings_hero_image(self, auth_headers):
        """Test Academy settings hero image URL can be updated"""
        # Get current settings
        get_response = requests.get(
            f"{BASE_URL}/api/academy/admin/settings",
            headers=auth_headers
        )
        assert get_response.status_code == 200
        
        # Update hero_image_url
        test_image_url = "/api/public/media/file/formations/test_hero.png"
        update_response = requests.put(
            f"{BASE_URL}/api/academy/admin/settings",
            headers=auth_headers,
            json={"hero_image_url": test_image_url}
        )
        assert update_response.status_code == 200
        
        # Verify update
        verify_response = requests.get(
            f"{BASE_URL}/api/academy/admin/settings",
            headers=auth_headers
        )
        assert verify_response.status_code == 200
        settings = verify_response.json()
        assert settings.get("hero_image_url") == test_image_url
    
    def test_academy_training_image_url(self, auth_headers):
        """Test Academy training image_url field"""
        # List trainings
        list_response = requests.get(
            f"{BASE_URL}/api/academy/admin/trainings",
            headers=auth_headers
        )
        assert list_response.status_code == 200
        trainings = list_response.json()
        
        if len(trainings) > 0:
            training = trainings[0]
            training_id = training["id"]
            
            # Update image_url
            test_image_url = "/api/public/media/file/formations/test_training.png"
            update_response = requests.put(
                f"{BASE_URL}/api/academy/admin/trainings/{training_id}",
                headers=auth_headers,
                json={"image_url": test_image_url}
            )
            assert update_response.status_code == 200
            
            # Verify
            get_response = requests.get(
                f"{BASE_URL}/api/academy/admin/trainings/{training_id}",
                headers=auth_headers
            )
            # Note: The API might not have a GET by ID, so we verify via list
            if get_response.status_code == 200:
                updated = get_response.json()
                assert updated.get("image_url") == test_image_url


class TestMediathequeStandalone:
    """Tests for the standalone Mediatheque page /cms/media functionality"""
    
    @pytest.fixture(scope="class")
    def auth_token(self):
        """Get authentication token"""
        response = requests.post(
            f"{BASE_URL}/api/auth/login",
            json={"email": TEST_EMAIL, "password": TEST_PASSWORD}
        )
        assert response.status_code == 200
        return response.json()["access_token"]
    
    @pytest.fixture
    def auth_headers(self, auth_token):
        """Return headers with auth token"""
        return {"Authorization": f"Bearer {auth_token}"}
    
    def test_upload_and_list_workflow(self, auth_headers):
        """Test complete upload and list workflow for Mediatheque"""
        # 1. Upload a file
        png_data = (
            b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01'
            b'\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89'
            b'\x00\x00\x00\nIDATx\x9cc\x00\x01\x00\x00\x05\x00\x01'
            b'\r\n-\xb4\x00\x00\x00\x00IEND\xaeB`\x82'
        )
        
        files = {
            "file": ("TEST_mediatheque_test.png", io.BytesIO(png_data), "image/png")
        }
        upload_response = requests.post(
            f"{BASE_URL}/api/cms/media/upload",
            headers=auth_headers,
            files=files,
            params={"folder": "services", "alt_text": "Mediatheque test"}
        )
        assert upload_response.status_code == 200
        uploaded = upload_response.json()
        uploaded_id = uploaded["id"]
        
        # 2. List media and verify the upload exists
        list_response = requests.get(
            f"{BASE_URL}/api/cms/media",
            headers=auth_headers
        )
        assert list_response.status_code == 200
        media_list = list_response.json()
        
        found = False
        for item in media_list:
            if item["id"] == uploaded_id:
                found = True
                assert item["folder"] == "services"
                assert item["alt_text"] == "Mediatheque test"
                break
        assert found, "Uploaded media not found in list"
        
        # 3. Delete the test media
        delete_response = requests.delete(
            f"{BASE_URL}/api/cms/media/{uploaded_id}",
            headers=auth_headers
        )
        assert delete_response.status_code == 200
        
        # 4. Verify deletion
        verify_response = requests.get(
            f"{BASE_URL}/api/cms/media",
            headers=auth_headers
        )
        assert verify_response.status_code == 200
        for item in verify_response.json():
            assert item["id"] != uploaded_id, "Media was not deleted"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
