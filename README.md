# Project Structure Validator

A comprehensive Python tool for validating and analyzing project folder structures. Detects duplicates, validates markdown links, analyzes organization, and generates detailed reports.

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Features

- 🔍 **Duplicate Detection**: Find duplicate files using SHA-256 content hashing
- 🔗 **Link Validation**: Verify all internal markdown links and anchors
- 📊 **Structure Analysis**: Analyze file type distribution, directory depth, and organization patterns
- 📝 **Comprehensive Reports**: Generate detailed markdown reports with actionable insights
- 🎯 **Project Type Detection**: Automatically detect course materials, software projects, or documentation
- 🏷️ **Naming Convention Checks**: Identify files with spaces or non-standard naming
- 📈 **File Size Analysis**: Locate largest files that may need compression or archiving

## Installation

### Quick Start

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/project-structure-validator.git
cd project-structure-validator

# Install dependencies (none required for core functionality!)
# Optional: pip install -r requirements.txt
```

### Direct Script Usage

No installation needed! Just run the scripts directly:

```bash
python3 validator/validate_structure.py /path/to/your/project
python3 validator/check_links.py /path/to/your/project
```

## Usage

### Basic Validation

Validate any directory structure:

```bash
python3 validator/validate_structure.py ~/my-project
```

This generates a comprehensive report including:
- File and directory counts
- File type distribution
- Duplicate file sets
- Naming issues
- Largest files
- Directory depth analysis

### Link Validation

Check all markdown links in your project:

```bash
python3 validator/check_links.py ~/my-project
```

Validates:
- File references: `[text](./file.md)`
- Anchor links: `[text](#heading)`
- Combined links: `[text](./file.md#heading)`
- Skips external URLs automatically

### Example Output

```bash
$ python3 validator/validate_structure.py ~/course-materials

Validating: /home/user/course-materials
Analyzing structure...

✓ Validation complete!
Report saved to: /home/user/course-materials/validation-report-course-materials.md
```

The generated report will look like this:

```markdown
# Project Structure Validation Report

**Directory:** `/home/user/course-materials`
**Project Type:** Course Materials

## Summary
- **Total Files:** 42
- **Total Directories:** 8
- **Duplicate Files Found:** 3
- **Naming Issues:** 5

## File Type Distribution
- `.md`: 15 files
- `.txt`: 12 files
- `.pdf`: 8 files
...
```

## Use Cases

### Course Materials Organization

Perfect for validating educational content:
- Week/Module folder structures
- Lecture notes and transcripts
- Assignment and activity files
- Resource organization

```bash
python3 validator/validate_structure.py ~/CS462-Week4
```

### Software Project Cleanup

Analyze and organize code repositories:
- Find duplicate dependencies or config files
- Check documentation link integrity
- Identify large binary files
- Verify project structure completeness

```bash
python3 validator/validate_structure.py ~/my-app
python3 validator/check_links.py ~/my-app/docs
```

### Documentation Repository Maintenance

Keep documentation clean and navigable:
- Validate all cross-references
- Find broken internal links
- Check anchor validity
- Analyze content organization

```bash
python3 validator/check_links.py ~/project-docs
```

## Project Structure Best Practices

The validator detects and reports on common organizational patterns:

### Course Materials
```
CourseFolder/
├── Week1/
│   ├── Explorations/
│   ├── Lectures/
│   ├── Assignments/
│   └── Resources/
└── Materials/
    └── References/
```

### Software Projects
```
ProjectFolder/
├── src/
├── tests/
├── docs/
├── config/
└── README.md
```

### Documentation
```
DocsFolder/
├── guides/
├── reference/
├── api/
├── assets/
└── README.md
```

See [docs/organization_patterns.md](docs/organization_patterns.md) for comprehensive guidelines.

## Advanced Features

### Custom Validation Rules

The validator can be extended with custom rules by modifying the detection logic:

```python
# In validator/validate_structure.py
def detect_project_type(directory: Path) -> str:
    # Add custom detection logic here
    pass
```

### Integration with CI/CD

Use in automated pipelines:

```yaml
# .github/workflows/validate.yml
name: Structure Validation
on: [push]
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Validate structure
        run: python3 validator/validate_structure.py .
```

### Batch Processing

Validate multiple projects:

```bash
for dir in ~/projects/*/; do
    python3 validator/validate_structure.py "$dir"
done
```

## Utilities

### touch_fake.py

Create fake files of specific sizes for testing:

```bash
python3 scripts/touch_fake.py test-file.bin 100M
python3 scripts/touch_fake.py dataset.zip 2G
```

Supports: B (bytes), K (kilobytes), M (megabytes), G (gigabytes)

## Report Interpretation

### Duplicate Files

When duplicates are found, review and decide which to keep:
- Keep files in their most logical location
- Remove backup copies that aren't needed
- Update references to removed files

### Broken Links

Fix broken links by:
1. Locating the referenced file if it was moved
2. Updating the link path
3. Creating missing files or removing invalid references
4. Correcting anchor text or heading names

### Naming Issues

Files with spaces should be renamed:
- `My File.txt` → `my-file.txt`
- Use hyphens or underscores
- Prefer lowercase for consistency

### Large Files

Consider for large files:
- Compress media files
- Use Git LFS for version control
- Archive old datasets
- Move to external storage

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup

```bash
git clone https://github.com/YOUR_USERNAME/project-structure-validator.git
cd project-structure-validator

# Run tests
python3 -m pytest tests/

# Run on sample data
python3 validator/validate_structure.py examples/
```

### Areas for Contribution

- Additional project type detection
- More validation rules
- Performance optimizations
- Additional output formats (JSON, HTML)
- Interactive fix mode
- GUI interface

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Author

Created by Cameron Brooks

Built with experience from managing course materials, audio processing projects, and documentation repositories.

## Acknowledgments

- Inspired by the need for better organization in educational materials
- Built to support AI/ML project workflows
- Designed for reproducibility and clear documentation

## Related Projects

- [touch-fake](https://github.com/NalbertLeal/touch-fake) - Original inspiration for the fake file utility
- [markdownlint](https://github.com/markdownlint/markdownlint) - Complementary markdown style checking

## Changelog

### v1.0.0 (2025)
- Initial release
- SHA-256 based duplicate detection
- Markdown link validation with anchor support
- Project type auto-detection
- Comprehensive reporting
- Zero external dependencies

---

**Questions or issues?** Open an issue on GitHub or reach out!
