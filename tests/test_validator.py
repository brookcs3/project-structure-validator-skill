#!/usr/bin/env python3
"""
Basic tests for Project Structure Validator

Run with: python3 -m pytest tests/
"""

import os
import sys
from pathlib import Path
import tempfile
import shutil
import unittest

# Add parent directory to path to import validator
sys.path.insert(0, str(Path(__file__).parent.parent))

from validator.validate_structure import (
    calculate_file_hash,
    find_duplicates,
    detect_project_type,
    analyze_folder_structure
)
from validator.check_links import (
    extract_markdown_links,
    extract_headings,
    heading_to_anchor
)


class TestFileHashing(unittest.TestCase):
    """Test file hashing functionality."""
    
    def test_calculate_file_hash(self):
        """Test SHA-256 hash calculation."""
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
            f.write("test content")
            temp_path = f.name
        
        try:
            hash_result = calculate_file_hash(Path(temp_path))
            assert len(hash_result) == 64  # SHA-256 produces 64 hex characters
            assert not hash_result.startswith("ERROR")
        finally:
            os.unlink(temp_path)
    
    def test_find_duplicates(self):
        """Test duplicate file detection."""
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            
            # Create two identical files
            (tmp_path / "file1.txt").write_text("identical content")
            (tmp_path / "file2.txt").write_text("identical content")
            (tmp_path / "file3.txt").write_text("different content")
            
            duplicates = find_duplicates(tmp_path)
            
            # Should find one set of duplicates (file1 and file2)
            assert len(duplicates) == 1
            duplicate_set = list(duplicates.values())[0]
            assert len(duplicate_set) == 2


class TestProjectDetection(unittest.TestCase):
    """Test project type detection."""
    
    def test_detect_course_materials(self):
        """Test detection of course materials."""
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            
            # Create course structure
            (tmp_path / "Week1").mkdir()
            (tmp_path / "Week2").mkdir()
            (tmp_path / "Explorations").mkdir()
            
            project_type = detect_project_type(tmp_path)
            assert project_type == "Course Materials"
    
    def test_detect_software_project(self):
        """Test detection of software project."""
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            
            # Create package.json
            (tmp_path / "package.json").write_text("{}")
            
            project_type = detect_project_type(tmp_path)
            assert project_type == "Software Project"


class TestMarkdownProcessing(unittest.TestCase):
    """Test markdown link and heading processing."""
    
    def test_extract_markdown_links(self):
        """Test markdown link extraction."""
        content = """
        # Title
        [Link 1](./file.md)
        [Link 2](https://example.com)
        [Link 3](#anchor)
        """
        
        links = extract_markdown_links(content)
        assert len(links) == 3
        assert ("Link 1", "./file.md") in links
        assert ("Link 2", "https://example.com") in links
        assert ("Link 3", "#anchor") in links
    
    def test_extract_headings(self):
        """Test markdown heading extraction."""
        content = """# Heading 1
## Heading 2
### Heading 3
Regular text"""
        
        headings = extract_headings(content)
        assert len(headings) == 3
        assert "Heading 1" in headings
        assert "Heading 2" in headings
        assert "Heading 3" in headings
    
    def test_heading_to_anchor(self):
        """Test heading to anchor conversion."""
        assert heading_to_anchor("My Heading") == "my-heading"
        assert heading_to_anchor("Special !@# Characters") == "special-characters"
        assert heading_to_anchor("Multiple   Spaces") == "multiple-spaces"


class TestStructureAnalysis(unittest.TestCase):
    """Test structure analysis functionality."""
    
    def test_analyze_folder_structure(self):
        """Test folder structure analysis."""
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            
            # Create test structure
            (tmp_path / "file1.txt").write_text("content")
            (tmp_path / "file2.md").write_text("# Heading")
            (tmp_path / "subdir").mkdir()
            (tmp_path / "subdir" / "file3.py").write_text("print('hello')")
            
            stats = analyze_folder_structure(tmp_path)
            
            assert stats['total_files'] == 3
            assert stats['total_dirs'] == 1
            assert '.txt' in stats['file_types']
            assert '.md' in stats['file_types']
            assert '.py' in stats['file_types']


if __name__ == "__main__":
    print("Run tests with: python3 -m pytest tests/")
    print("\nTo run manually:")
    print("python3 tests/test_validator.py")
    
    # Simple manual test run
    import unittest
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestFileHashing))
    suite.addTests(loader.loadTestsFromTestCase(TestProjectDetection))
    suite.addTests(loader.loadTestsFromTestCase(TestMarkdownProcessing))
    suite.addTests(loader.loadTestsFromTestCase(TestStructureAnalysis))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Exit with appropriate code
    sys.exit(0 if result.wasSuccessful() else 1)
