"""
Test script for database functionality.
Tests the Data Access Layer (DAL) operations.
"""
import pytest
import sqlite3
import os
import tempfile
from DAL import init_db, list_projects, add_project, get_project, update_project, delete_project


class TestDatabase:
    """Test class for database operations."""
    
    @pytest.fixture
    def temp_db(self):
        """Create a temporary database for testing."""
        # Create a temporary file for the database
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        temp_file.close()
        
        # Store original DB path
        original_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "projects.db"))
        
        # Temporarily change the DB path
        import DAL
        DAL.DB_PATH = temp_file.name
        
        # Initialize the test database
        init_db()
        
        yield temp_file.name
        
        # Cleanup - close any connections first
        try:
            import gc
            gc.collect()  # Force garbage collection to close connections
        except:
            pass
        
        # Try to remove the file
        try:
            os.unlink(temp_file.name)
        except (PermissionError, OSError):
            # On Windows, sometimes files are locked - that's okay for tests
            pass
        
        # Restore original path
        DAL.DB_PATH = original_path
    
    def test_database_connection(self, temp_db):
        """Test that database connection works."""
        conn = sqlite3.connect(temp_db)
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        conn.close()
        assert result[0] == 1
    
    def test_database_initialization(self, temp_db):
        """Test that database tables are created correctly."""
        conn = sqlite3.connect(temp_db)
        cursor = conn.cursor()
        
        # Check if projects table exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='projects'")
        result = cursor.fetchone()
        conn.close()
        
        assert result is not None
        assert result[0] == 'projects'
    
    def test_database_table_structure(self, temp_db):
        """Test that projects table has correct structure."""
        conn = sqlite3.connect(temp_db)
        cursor = conn.cursor()
        
        # Get table structure
        cursor.execute("PRAGMA table_info(projects)")
        columns = cursor.fetchall()
        conn.close()
        
        # Check column names (case-insensitive)
        column_names = [col[1].lower() for col in columns]
        assert 'title' in column_names
        assert 'description' in column_names
        assert 'image_file_name' in column_names
    
    def test_add_project(self, temp_db):
        """Test adding a project to the database."""
        project_id = add_project(
            "Test Project",
            "This is a test project description",
            "test_image.png"
        )
        
        assert project_id is not None
        assert isinstance(project_id, int)
        assert project_id > 0
    
    def test_list_projects_empty(self, temp_db):
        """Test listing projects when database is empty."""
        projects = list_projects()
        assert isinstance(projects, list)
        assert len(projects) == 0
    
    def test_list_projects_with_data(self, temp_db):
        """Test listing projects with data."""
        # Add test projects
        add_project("Project 1", "Description 1", "image1.png")
        add_project("Project 2", "Description 2", "image2.png")
        
        projects = list_projects()
        assert len(projects) == 2
        
        # Check project structure
        for project in projects:
            assert 'id' in project
            assert 'title' in project
            assert 'description' in project
            assert 'image_file_name' in project
    
    def test_get_project(self, temp_db):
        """Test retrieving a specific project."""
        # Add a project
        project_id = add_project("Test Project", "Test Description", "test.png")
        
        # Retrieve the project
        project = get_project(project_id)
        
        assert project is not None
        assert project['title'] == "Test Project"
        assert project['description'] == "Test Description"
        assert project['image_file_name'] == "test.png"
    
    def test_get_nonexistent_project(self, temp_db):
        """Test retrieving a project that doesn't exist."""
        project = get_project(999)
        assert project is None
    
    def test_update_project(self, temp_db):
        """Test updating a project."""
        # Add a project
        project_id = add_project("Original Title", "Original Description", "original.png")
        
        # Update the project
        success = update_project(project_id, "Updated Title", "Updated Description", "updated.png")
        
        assert success is True
        
        # Verify the update
        project = get_project(project_id)
        assert project['title'] == "Updated Title"
        assert project['description'] == "Updated Description"
        assert project['image_file_name'] == "updated.png"
    
    def test_update_nonexistent_project(self, temp_db):
        """Test updating a project that doesn't exist."""
        success = update_project(999, "Title", "Description", "image.png")
        assert success is False
    
    def test_delete_project(self, temp_db):
        """Test deleting a project."""
        # Add a project
        project_id = add_project("To Delete", "This will be deleted", "delete.png")
        
        # Verify it exists
        project = get_project(project_id)
        assert project is not None
        
        # Delete the project
        success = delete_project(project_id)
        assert success is True
        
        # Verify it's deleted
        project = get_project(project_id)
        assert project is None
    
    def test_delete_nonexistent_project(self, temp_db):
        """Test deleting a project that doesn't exist."""
        success = delete_project(999)
        assert success is False
    
    def test_project_id_consistency(self, temp_db):
        """Test that project IDs are consistent across operations."""
        # Add multiple projects
        id1 = add_project("Project 1", "Description 1", "image1.png")
        id2 = add_project("Project 2", "Description 2", "image2.png")
        
        # Verify IDs are different
        assert id1 != id2
        
        # Verify we can retrieve projects by their IDs
        project1 = get_project(id1)
        project2 = get_project(id2)
        
        assert project1['title'] == "Project 1"
        assert project2['title'] == "Project 2"
    
    def test_database_transaction_safety(self, temp_db):
        """Test that database operations are transaction-safe."""
        # Add a project
        project_id = add_project("Transaction Test", "Testing transactions", "trans.png")
        
        # Verify it was added
        projects = list_projects()
        assert len(projects) == 1
        
        # Delete the project
        delete_project(project_id)
        
        # Verify it was deleted
        projects = list_projects()
        assert len(projects) == 0
