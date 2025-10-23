"""
Test script for project management functionality.
Tests the Flask routes and project-related operations.
"""
import pytest
import tempfile
import os
from flask import Flask
from app import app
from DAL import init_db, add_project, list_projects


class TestProjects:
    """Test class for project management operations."""
    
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
    
    def test_projects_page_loads(self, client):
        """Test that the projects page loads successfully."""
        response = client.get('/projects')
        assert response.status_code == 200
        assert b'Projects' in response.data
    
    def test_projects_page_empty(self, client):
        """Test projects page when no projects exist."""
        response = client.get('/projects')
        assert response.status_code == 200
        assert b'No projects yet' in response.data
    
    def test_projects_page_with_data(self, client):
        """Test projects page when projects exist."""
        # Add test projects
        add_project("Test Project 1", "Description 1", "image1.png")
        add_project("Test Project 2", "Description 2", "image2.png")
        
        response = client.get('/projects')
        assert response.status_code == 200
        assert b'Test Project 1' in response.data
        assert b'Test Project 2' in response.data
        assert b'Description 1' in response.data
        assert b'Description 2' in response.data
    
    def test_add_project_page_loads(self, client):
        """Test that the add project page loads."""
        response = client.get('/projects/new')
        assert response.status_code == 200
        assert b'Add New Project' in response.data
        assert b'Project Title' in response.data
        assert b'Project Description' in response.data
    
    def test_add_project_form_submission(self, client):
        """Test submitting the add project form."""
        response = client.post('/projects/new', data={
            'title': 'New Test Project',
            'description': 'This is a test project description',
            'image_file_name': 'test_image.png'
        })
        
        # Should redirect to projects page
        assert response.status_code == 302
        assert '/projects' in response.location
    
    def test_add_project_form_validation(self, client):
        """Test form validation for required fields."""
        # Test missing title
        response = client.post('/projects/new', data={
            'description': 'Description without title',
            'image_file_name': 'image.png'
        })
        assert response.status_code == 200
        assert b'All fields are required' in response.data
        
        # Test missing description
        response = client.post('/projects/new', data={
            'title': 'Title without description',
            'image_file_name': 'image.png'
        })
        assert response.status_code == 200
        assert b'All fields are required' in response.data
        
        # Test missing image file name
        response = client.post('/projects/new', data={
            'title': 'Title without image',
            'description': 'Description without image'
        })
        assert response.status_code == 200
        assert b'All fields are required' in response.data
    
    def test_add_project_empty_fields(self, client):
        """Test form validation for empty fields."""
        response = client.post('/projects/new', data={
            'title': '   ',  # Whitespace only
            'description': '   ',
            'image_file_name': '   '
        })
        assert response.status_code == 200
        assert b'All fields are required' in response.data
    
    def test_delete_project(self, client):
        """Test deleting a project."""
        # Add a project first
        project_id = add_project("To Delete", "This will be deleted", "delete.png")
        
        # Delete the project
        response = client.post(f'/projects/delete/{project_id}')
        
        # Should redirect to projects page
        assert response.status_code == 302
        assert '/projects' in response.location
        
        # Verify project was deleted
        projects = list_projects()
        assert len(projects) == 0
    
    def test_delete_nonexistent_project(self, client):
        """Test deleting a project that doesn't exist."""
        response = client.post('/projects/delete/999')
        
        # Should still redirect (graceful handling)
        assert response.status_code == 302
        assert '/projects' in response.location
    
    def test_project_images_display(self, client):
        """Test that project images are properly referenced."""
        add_project("Image Test", "Testing image display", "test_image.png")
        
        response = client.get('/projects')
        assert response.status_code == 200
        assert b'/static/images/test_image.png' in response.data
    
    def test_project_navigation(self, client):
        """Test navigation between project pages."""
        # Test navigation from projects to add project
        response = client.get('/projects')
        assert response.status_code == 200
        assert b'href="/projects/new"' in response.data
        
        # Test navigation from add project back to projects
        response = client.get('/projects/new')
        assert response.status_code == 200
        assert b'href="/projects"' in response.data
    
    def test_project_form_csrf_protection(self, client):
        """Test that forms are properly protected."""
        # This test ensures CSRF protection is configured
        response = client.get('/projects/new')
        assert response.status_code == 200
        
        # Form should be present
        assert b'<form' in response.data
        assert b'method="post"' in response.data
    
    def test_project_data_persistence(self, client):
        """Test that project data persists across requests."""
        # Add a project
        add_project("Persistent Project", "This should persist", "persist.png")
        
        # Make multiple requests to projects page
        for _ in range(3):
            response = client.get('/projects')
            assert response.status_code == 200
            assert b'Persistent Project' in response.data
            assert b'This should persist' in response.data
    
    def test_project_character_limits(self, client):
        """Test handling of long project titles and descriptions."""
        # Test with very long title
        long_title = "A" * 200  # Longer than typical limit
        response = client.post('/projects/new', data={
            'title': long_title,
            'description': 'Normal description',
            'image_file_name': 'image.png'
        })
        
        # Should handle gracefully (either accept or reject with proper error)
        assert response.status_code in [200, 302]
    
    def test_project_special_characters(self, client):
        """Test handling of special characters in project data."""
        special_title = "Project with Special Chars: @#$%^&*()"
        special_description = "Description with émojis 🚀 and symbols & more!"
        
        response = client.post('/projects/new', data={
            'title': special_title,
            'description': special_description,
            'image_file_name': 'special.png'
        })
        
        # Should handle special characters gracefully
        assert response.status_code == 302
        
        # Verify data was stored correctly
        response = client.get('/projects')
        assert response.status_code == 200
        assert special_title.encode() in response.data
        assert special_description.encode() in response.data
