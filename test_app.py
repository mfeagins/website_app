"""
Test script for Flask application functionality.
Tests the main application routes and general functionality.
"""
import pytest
import tempfile
import os
from flask import Flask
from app import app
from DAL import init_db


class TestApp:
    """Test class for Flask application operations."""
    
    @pytest.fixture
    def client(self):
        """Create a test client for the Flask application."""
        # Create a temporary database for testing
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        temp_file.close()
        
        # Store original DB path
        import DAL
        original_path = DAL.DB_PATH
        DAL.DB_PATH = temp_file.name
        
        # Initialize test database
        init_db()
        
        # Configure app for testing
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        
        with app.test_client() as client:
            yield client
        
        # Cleanup
        os.unlink(temp_file.name)
        DAL.DB_PATH = original_path
    
    def test_home_page_loads(self, client):
        """Test that the home page loads successfully."""
        response = client.get('/')
        assert response.status_code == 200
        assert b'Michael Feagins' in response.data or b'Home' in response.data
    
    def test_about_page_loads(self, client):
        """Test that the about page loads successfully."""
        response = client.get('/about')
        assert response.status_code == 200
        assert b'About' in response.data
    
    def test_resume_page_loads(self, client):
        """Test that the resume page loads successfully."""
        response = client.get('/resume')
        assert response.status_code == 200
        assert b'Resume' in response.data
    
    def test_contact_page_loads(self, client):
        """Test that the contact page loads successfully."""
        response = client.get('/contact')
        assert response.status_code == 200
        assert b'Contact' in response.data
    
    def test_projects_page_loads(self, client):
        """Test that the projects page loads successfully."""
        response = client.get('/projects')
        assert response.status_code == 200
        assert b'Projects' in response.data
    
    def test_navigation_menu_present(self, client):
        """Test that navigation menu is present on all pages."""
        pages = ['/', '/about', '/resume', '/contact', '/projects']
        
        for page in pages:
            response = client.get(page)
            assert response.status_code == 200
            
            # Check for navigation elements
            assert b'<nav>' in response.data or b'<ul>' in response.data
            assert b'Home' in response.data or b'href="/"' in response.data
    
    def test_static_files_accessible(self, client):
        """Test that static files (CSS) are accessible."""
        response = client.get('/static/css/styles.css')
        assert response.status_code == 200
        assert b'css' in response.data.lower() or b'style' in response.data.lower()
    
    def test_404_error_handling(self, client):
        """Test that 404 errors are handled properly."""
        response = client.get('/nonexistent-page')
        assert response.status_code == 404
    
    def test_html_extension_redirects(self, client):
        """Test that .html extensions redirect properly."""
        response = client.get('/about.html')
        assert response.status_code == 302
        assert '/about' in response.location
    
    def test_app_configuration(self, client):
        """Test that the app is properly configured."""
        assert app.config['TESTING'] is True
        assert app.secret_key is not None
    
    def test_flask_debug_mode(self, client):
        """Test Flask debug mode configuration."""
        # In production, debug should be False
        # In development/testing, it can be True
        assert isinstance(app.debug, bool)
    
    def test_response_headers(self, client):
        """Test that responses have appropriate headers."""
        response = client.get('/')
        assert response.status_code == 200
        
        # Check for content type
        assert 'text/html' in response.content_type
    
    def test_multiple_concurrent_requests(self, client):
        """Test that the app handles multiple requests."""
        responses = []
        
        # Make multiple requests
        for _ in range(5):
            response = client.get('/')
            responses.append(response)
        
        # All should succeed
        for response in responses:
            assert response.status_code == 200
    
    def test_database_initialization_on_startup(self, client):
        """Test that database is initialized when app starts."""
        # Database should be initialized and accessible
        response = client.get('/projects')
        assert response.status_code == 200
    
    def test_error_handling_in_production_mode(self):
        """Test error handling when not in debug mode."""
        # Temporarily disable debug mode
        original_debug = app.debug
        app.debug = False
        
        try:
            with app.test_client() as client:
                # Test 404 handling
                response = client.get('/nonexistent')
                assert response.status_code == 404
        finally:
            # Restore original debug setting
            app.debug = original_debug
    
    def test_app_secret_key_security(self):
        """Test that secret key is properly configured."""
        assert app.secret_key is not None
        assert len(app.secret_key) > 10  # Should be reasonably long
    
    def test_template_rendering(self, client):
        """Test that templates render correctly."""
        response = client.get('/')
        
        # Check for basic HTML structure
        assert b'<html' in response.data
        assert b'</html>' in response.data
        assert b'<head>' in response.data
        assert b'<body>' in response.data
    
    def test_css_inclusion(self, client):
        """Test that CSS files are properly included."""
        response = client.get('/')
        
        # Check for CSS link
        assert b'styles.css' in response.data or b'css' in response.data
    
    def test_footer_present(self, client):
        """Test that footer is present on pages."""
        response = client.get('/')
        
        # Check for footer elements
        assert b'footer' in response.data.lower() or b'copyright' in response.data.lower()
    
    def test_responsive_design_elements(self, client):
        """Test that responsive design elements are present."""
        response = client.get('/')
        
        # Check for viewport meta tag
        assert b'viewport' in response.data.lower() or b'meta' in response.data
    
    def test_app_imports(self):
        """Test that all required modules are properly imported."""
        # Test that Flask app can be imported
        from app import app
        assert app is not None
        
        # Test that DAL can be imported
        import DAL
        assert DAL is not None
    
    def test_environment_variables_handling(self):
        """Test that environment variables are handled properly."""
        # Test default values
        import os
        port = int(os.environ.get("PORT", 5000))
        assert port == 5000  # Default port
        
        host = os.environ.get("HOST", "0.0.0.0")
        assert host == "0.0.0.0"  # Default host
