"""
Test Analytics API - /api/academy/analytics endpoint
Tests for: GET /api/academy/analytics - Dashboard analytics data
"""
import pytest
import requests
import os

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', '').rstrip('/')

class TestAnalyticsAPI:
    """Test Academy Analytics endpoint"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup for each test - get auth token"""
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": "admin@peyconsultants.ca",
            "password": "Admin123!"
        })
        if response.status_code == 200:
            self.token = response.json().get("access_token")
        else:
            pytest.skip("Authentication failed - skipping analytics tests")
    
    def get_auth_headers(self):
        return {"Authorization": f"Bearer {self.token}", "Content-Type": "application/json"}
    
    # Test 1: Analytics endpoint returns 200 with valid structure
    def test_analytics_endpoint_returns_200(self):
        """Analytics endpoint returns 200 status code"""
        response = requests.get(f"{BASE_URL}/api/academy/analytics", headers=self.get_auth_headers())
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        print("PASS: Analytics endpoint returns 200")
    
    # Test 2: Analytics response has summary field
    def test_analytics_has_summary(self):
        """Analytics response contains summary object with expected fields"""
        response = requests.get(f"{BASE_URL}/api/academy/analytics", headers=self.get_auth_headers())
        assert response.status_code == 200
        data = response.json()
        assert "summary" in data, "Missing 'summary' field"
        summary = data["summary"]
        
        # Check all expected summary fields
        expected_fields = ["total_revenue", "total_registrations", "active_registrations", 
                          "total_certificates", "total_sessions", "open_sessions", "total_trainings"]
        for field in expected_fields:
            assert field in summary, f"Missing '{field}' in summary"
        
        # Verify numeric types
        assert isinstance(summary["total_revenue"], (int, float)), "total_revenue should be numeric"
        assert isinstance(summary["total_registrations"], int), "total_registrations should be int"
        assert isinstance(summary["total_certificates"], int), "total_certificates should be int"
        print(f"PASS: Summary contains all fields - Revenue: {summary['total_revenue']}, Registrations: {summary['total_registrations']}, Certificates: {summary['total_certificates']}")
    
    # Test 3: Analytics response has revenue_by_training
    def test_analytics_has_revenue_by_training(self):
        """Analytics response contains revenue_by_training array"""
        response = requests.get(f"{BASE_URL}/api/academy/analytics", headers=self.get_auth_headers())
        assert response.status_code == 200
        data = response.json()
        assert "revenue_by_training" in data, "Missing 'revenue_by_training' field"
        
        revenue_data = data["revenue_by_training"]
        assert isinstance(revenue_data, list), "revenue_by_training should be a list"
        
        # Check structure of each item if not empty
        if len(revenue_data) > 0:
            item = revenue_data[0]
            expected_fields = ["title", "revenue", "registrations", "paid"]
            for field in expected_fields:
                assert field in item, f"Missing '{field}' in revenue_by_training item"
        
        print(f"PASS: revenue_by_training contains {len(revenue_data)} trainings")
    
    # Test 4: Analytics response has monthly_trends
    def test_analytics_has_monthly_trends(self):
        """Analytics response contains monthly_trends array"""
        response = requests.get(f"{BASE_URL}/api/academy/analytics", headers=self.get_auth_headers())
        assert response.status_code == 200
        data = response.json()
        assert "monthly_trends" in data, "Missing 'monthly_trends' field"
        
        monthly_data = data["monthly_trends"]
        assert isinstance(monthly_data, list), "monthly_trends should be a list"
        
        # Check structure if not empty
        if len(monthly_data) > 0:
            item = monthly_data[0]
            expected_fields = ["month", "inscriptions", "revenus"]
            for field in expected_fields:
                assert field in item, f"Missing '{field}' in monthly_trends item"
        
        print(f"PASS: monthly_trends contains {len(monthly_data)} months")
    
    # Test 5: Analytics response has session_fill_rates
    def test_analytics_has_session_fill_rates(self):
        """Analytics response contains session_fill_rates array"""
        response = requests.get(f"{BASE_URL}/api/academy/analytics", headers=self.get_auth_headers())
        assert response.status_code == 200
        data = response.json()
        assert "session_fill_rates" in data, "Missing 'session_fill_rates' field"
        
        session_data = data["session_fill_rates"]
        assert isinstance(session_data, list), "session_fill_rates should be a list"
        print(f"PASS: session_fill_rates is present (contains {len(session_data)} sessions)")
    
    # Test 6: Analytics response has status_distribution
    def test_analytics_has_status_distribution(self):
        """Analytics response contains status_distribution object"""
        response = requests.get(f"{BASE_URL}/api/academy/analytics", headers=self.get_auth_headers())
        assert response.status_code == 200
        data = response.json()
        assert "status_distribution" in data, "Missing 'status_distribution' field"
        
        status_dist = data["status_distribution"]
        assert isinstance(status_dist, dict), "status_distribution should be a dict"
        print(f"PASS: status_distribution contains {len(status_dist)} statuses: {list(status_dist.keys())}")
    
    # Test 7: Analytics response has payment_distribution
    def test_analytics_has_payment_distribution(self):
        """Analytics response contains payment_distribution object"""
        response = requests.get(f"{BASE_URL}/api/academy/analytics", headers=self.get_auth_headers())
        assert response.status_code == 200
        data = response.json()
        assert "payment_distribution" in data, "Missing 'payment_distribution' field"
        
        payment_dist = data["payment_distribution"]
        assert isinstance(payment_dist, dict), "payment_distribution should be a dict"
        print(f"PASS: payment_distribution contains {len(payment_dist)} methods: {list(payment_dist.keys())}")
    
    # Test 8: Analytics requires authentication
    def test_analytics_requires_auth(self):
        """Analytics endpoint requires authentication"""
        response = requests.get(f"{BASE_URL}/api/academy/analytics")
        assert response.status_code in [401, 403], f"Expected 401/403 without auth, got {response.status_code}"
        print("PASS: Analytics endpoint requires authentication")
    
    # Test 9: Summary numeric values are reasonable
    def test_analytics_summary_values_reasonable(self):
        """Summary values are non-negative and reasonable"""
        response = requests.get(f"{BASE_URL}/api/academy/analytics", headers=self.get_auth_headers())
        assert response.status_code == 200
        data = response.json()
        summary = data["summary"]
        
        # All values should be non-negative
        assert summary["total_revenue"] >= 0, "Revenue should be non-negative"
        assert summary["total_registrations"] >= 0, "Registrations should be non-negative"
        assert summary["active_registrations"] >= 0, "Active registrations should be non-negative"
        assert summary["total_certificates"] >= 0, "Certificates should be non-negative"
        assert summary["total_sessions"] >= 0, "Sessions should be non-negative"
        assert summary["open_sessions"] >= 0, "Open sessions should be non-negative"
        assert summary["total_trainings"] >= 0, "Trainings should be non-negative"
        
        # Active registrations <= total
        assert summary["active_registrations"] <= summary["total_registrations"], \
            "Active registrations should not exceed total"
        
        # Open sessions <= total sessions
        assert summary["open_sessions"] <= summary["total_sessions"], \
            "Open sessions should not exceed total"
        
        print("PASS: All summary values are reasonable and non-negative")
    
    # Test 10: Revenue by training matches expected data format
    def test_revenue_by_training_data_format(self):
        """Revenue by training data has correct format and numeric types"""
        response = requests.get(f"{BASE_URL}/api/academy/analytics", headers=self.get_auth_headers())
        assert response.status_code == 200
        data = response.json()
        
        for item in data["revenue_by_training"]:
            assert isinstance(item.get("title"), str), "title should be string"
            assert isinstance(item.get("revenue"), (int, float)), "revenue should be numeric"
            assert isinstance(item.get("registrations"), int), "registrations should be int"
            assert isinstance(item.get("paid"), int), "paid should be int"
            assert item["revenue"] >= 0, "revenue should be non-negative"
        
        print("PASS: All revenue_by_training items have correct format")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
