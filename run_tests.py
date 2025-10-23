#!/usr/bin/env python3
"""
Test runner script for Michael Feagins Portfolio Website.
Runs all tests and provides a summary.
"""
import subprocess
import sys
import os


def run_command(command, description):
    """Run a command and return success status."""
    print(f"\n🔍 {description}")
    print(f"Running: {' '.join(command)}")
    print("-" * 50)
    
    try:
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        print("✅ SUCCESS")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print("❌ FAILED")
        if e.stdout:
            print("STDOUT:", e.stdout)
        if e.stderr:
            print("STDERR:", e.stderr)
        return False


def main():
    """Run all tests."""
    print("🚀 Michael Feagins Portfolio Website - Test Suite")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not os.path.exists("app.py"):
        print("❌ Error: app.py not found. Please run from the project root directory.")
        sys.exit(1)
    
    # Install test dependencies
    if not run_command([sys.executable, "-m", "pip", "install", "-r", "requirements-test.txt"], 
                      "Installing test dependencies"):
        print("❌ Failed to install test dependencies")
        sys.exit(1)
    
    # Run tests
    tests = [
        (["pytest", "test_database.py", "-v"], "Database Tests"),
        (["pytest", "test_app.py", "-v"], "Application Tests"),
        (["pytest", "test_projects.py", "-v"], "Project Management Tests"),
        (["pytest", "test_docker.py", "-v", "-m", "not docker"], "Docker Tests (without Docker)"),
    ]
    
    results = []
    for command, description in tests:
        success = run_command(command, description)
        results.append((description, success))
    
    # Run all tests together
    print(f"\n🔍 Running All Tests Together")
    print("-" * 50)
    all_success = run_command(["pytest", "-v", "--tb=short"], "All Tests")
    results.append(("All Tests Combined", all_success))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 TEST SUMMARY")
    print("=" * 60)
    
    passed = 0
    failed = 0
    
    for description, success in results:
        status = "✅ PASSED" if success else "❌ FAILED"
        print(f"{description:<30} {status}")
        if success:
            passed += 1
        else:
            failed += 1
    
    print("-" * 60)
    print(f"Total: {passed + failed} | Passed: {passed} | Failed: {failed}")
    
    if failed > 0:
        print("\n❌ Some tests failed. Please check the output above.")
        sys.exit(1)
    else:
        print("\n🎉 All tests passed!")
        sys.exit(0)


if __name__ == "__main__":
    main()
