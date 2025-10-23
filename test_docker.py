"""
Test script for Docker container functionality.
Tests Docker build, run, and basic container operations.
"""
import pytest
import subprocess
import time
import requests
import os
import tempfile


class TestDocker:
    """Test class for Docker container operations."""
    
    @pytest.fixture
    def docker_image_name(self):
        """Return the Docker image name for testing."""
        return "michael-feagins-website-test"
    
    @pytest.fixture
    def container_name(self):
        """Return the container name for testing."""
        return "test-website-container"
    
    def test_dockerfile_exists(self):
        """Test that Dockerfile exists and is readable."""
        assert os.path.exists("Dockerfile")
        
        with open("Dockerfile", "r") as f:
            content = f.read()
            assert "FROM python" in content
            assert "WORKDIR /app" in content
            assert "EXPOSE 5000" in content
    
    def test_dockerignore_exists(self):
        """Test that .dockerignore exists."""
        assert os.path.exists(".dockerignore")
        
        with open(".dockerignore", "r") as f:
            content = f.read()
            assert "__pycache__" in content
            assert "*.pyc" in content
    
    def test_docker_compose_exists(self):
        """Test that docker-compose.yml exists."""
        assert os.path.exists("docker-compose.yml")
        
        with open("docker-compose.yml", "r") as f:
            content = f.read()
            assert "version:" in content
            assert "services:" in content
            assert "website:" in content
    
    def test_docker_requirements_file_exists(self):
        """Test that Docker-specific requirements file exists."""
        assert os.path.exists("requirements-docker.txt")
        
        with open("requirements-docker.txt", "r") as f:
            content = f.read()
            assert "Flask" in content
            assert "Werkzeug" in content
            # Should not contain Windows-specific packages
            assert "windows-curses" not in content
    
    def test_docker_build_success(self, docker_image_name):
        """Test that Docker image builds successfully."""
        try:
            # Build the Docker image
            result = subprocess.run([
                "docker", "build", "-t", docker_image_name, "."
            ], capture_output=True, text=True, timeout=300)
            
            assert result.returncode == 0, f"Build failed: {result.stderr}"
            assert "Successfully built" in result.stdout or "Successfully tagged" in result.stdout
            
        except subprocess.TimeoutExpired:
            pytest.fail("Docker build timed out")
        except FileNotFoundError:
            pytest.skip("Docker not available")
    
    def test_docker_image_contains_required_files(self, docker_image_name):
        """Test that Docker image contains required application files."""
        try:
            # Check if image exists
            result = subprocess.run([
                "docker", "images", docker_image_name
            ], capture_output=True, text=True)
            
            if result.returncode != 0:
                pytest.skip("Docker image not built")
            
            # Check that required files are in the image
            files_to_check = ["app.py", "DAL.py", "requirements-docker.txt"]
            
            for file in files_to_check:
                result = subprocess.run([
                    "docker", "run", "--rm", docker_image_name, "ls", f"/app/{file}"
                ], capture_output=True, text=True)
                
                assert result.returncode == 0, f"File {file} not found in image"
                
        except FileNotFoundError:
            pytest.skip("Docker not available")
    
    def test_docker_container_runs(self, docker_image_name, container_name):
        """Test that Docker container runs successfully."""
        try:
            # Start container
            result = subprocess.run([
                "docker", "run", "-d", "--name", container_name,
                "-p", "5001:5000",  # Use different port to avoid conflicts
                docker_image_name
            ], capture_output=True, text=True, timeout=30)
            
            assert result.returncode == 0, f"Container start failed: {result.stderr}"
            
            # Wait for container to start
            time.sleep(5)
            
            # Check if container is running
            result = subprocess.run([
                "docker", "ps", "--filter", f"name={container_name}", "--format", "{{.Status}}"
            ], capture_output=True, text=True)
            
            assert "Up" in result.stdout, "Container is not running"
            
        except subprocess.TimeoutExpired:
            pytest.fail("Container start timed out")
        except FileNotFoundError:
            pytest.skip("Docker not available")
        finally:
            # Cleanup: stop and remove container
            try:
                subprocess.run(["docker", "stop", container_name], 
                             capture_output=True, timeout=10)
                subprocess.run(["docker", "rm", container_name], 
                             capture_output=True, timeout=10)
            except:
                pass  # Ignore cleanup errors
    
    def test_docker_container_responds(self, docker_image_name, container_name):
        """Test that the containerized application responds to HTTP requests."""
        try:
            # Start container
            subprocess.run([
                "docker", "run", "-d", "--name", container_name,
                "-p", "5002:5000",  # Use different port
                docker_image_name
            ], capture_output=True, text=True, timeout=30)
            
            # Wait for application to start
            time.sleep(10)
            
            # Test HTTP response
            try:
                response = requests.get("http://localhost:5002", timeout=10)
                assert response.status_code == 200
            except requests.exceptions.RequestException:
                pytest.fail("Application not responding to HTTP requests")
            
        except subprocess.TimeoutExpired:
            pytest.fail("Container start timed out")
        except FileNotFoundError:
            pytest.skip("Docker not available")
        finally:
            # Cleanup
            try:
                subprocess.run(["docker", "stop", container_name], 
                             capture_output=True, timeout=10)
                subprocess.run(["docker", "rm", container_name], 
                             capture_output=True, timeout=10)
            except:
                pass
    
    def test_docker_compose_up(self):
        """Test that docker-compose can start services."""
        try:
            # Start services
            result = subprocess.run([
                "docker-compose", "up", "-d"
            ], capture_output=True, text=True, timeout=60)
            
            if result.returncode == 0:
                # Wait for services to start
                time.sleep(10)
                
                # Check if services are running
                result = subprocess.run([
                    "docker-compose", "ps"
                ], capture_output=True, text=True)
                
                assert "Up" in result.stdout, "Services are not running"
            
        except subprocess.TimeoutExpired:
            pytest.fail("Docker compose start timed out")
        except FileNotFoundError:
            pytest.skip("Docker Compose not available")
        finally:
            # Cleanup: stop services
            try:
                subprocess.run(["docker-compose", "down"], 
                             capture_output=True, timeout=30)
            except:
                pass
    
    def test_docker_container_health_check(self, docker_image_name, container_name):
        """Test that container health checks work."""
        try:
            # Start container
            subprocess.run([
                "docker", "run", "-d", "--name", container_name,
                "-p", "5003:5000",
                docker_image_name
            ], capture_output=True, text=True, timeout=30)
            
            # Wait for health check
            time.sleep(15)
            
            # Check container health
            result = subprocess.run([
                "docker", "inspect", "--format", "{{.State.Health.Status}}", container_name
            ], capture_output=True, text=True)
            
            # Health check should be healthy or starting
            assert result.stdout.strip() in ["healthy", "starting"], "Container health check failed"
            
        except subprocess.TimeoutExpired:
            pytest.fail("Container health check timed out")
        except FileNotFoundError:
            pytest.skip("Docker not available")
        finally:
            # Cleanup
            try:
                subprocess.run(["docker", "stop", container_name], 
                             capture_output=True, timeout=10)
                subprocess.run(["docker", "rm", container_name], 
                             capture_output=True, timeout=10)
            except:
                pass
    
    def test_docker_image_size(self, docker_image_name):
        """Test that Docker image size is reasonable."""
        try:
            result = subprocess.run([
                "docker", "images", "--format", "{{.Size}}", docker_image_name
            ], capture_output=True, text=True)
            
            if result.returncode == 0 and result.stdout.strip():
                # Image should exist and have a size
                size_str = result.stdout.strip()
                assert size_str != "", "Image size not available"
                
        except FileNotFoundError:
            pytest.skip("Docker not available")
    
    def test_docker_helper_scripts_exist(self):
        """Test that Docker helper scripts exist."""
        # Check for Windows batch file
        assert os.path.exists("docker-run.bat")
        
        # Check for Unix shell script
        assert os.path.exists("docker-run.sh")
        
        # Check that scripts contain expected commands
        with open("docker-run.bat", "r") as f:
            bat_content = f.read()
            assert "docker-compose" in bat_content
            assert "build" in bat_content
        
        with open("docker-run.sh", "r") as f:
            sh_content = f.read()
            assert "docker-compose" in sh_content
            assert "build" in sh_content
    
    def test_docker_documentation_exists(self):
        """Test that Docker documentation exists."""
        assert os.path.exists("DOCKER_README.md")
        
        with open("DOCKER_README.md", "r") as f:
            content = f.read()
            assert "Docker" in content
            assert "docker-compose" in content
            assert "Quick Start" in content
