# Contributing to Project Structure Validator

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/project-structure-validator.git`
3. Create a branch: `git checkout -b feature/your-feature-name`

## Development Setup

```bash
cd project-structure-validator

# No dependencies needed for core functionality!
# Run the scripts directly:
python3 validator/validate_structure.py examples/
python3 validator/check_links.py examples/
```

## Code Style

- Follow PEP 8 guidelines
- Use type hints for function parameters and return values
- Write docstrings for all functions and classes
- Keep functions focused and single-purpose
- Use meaningful variable names

## Testing

Before submitting a PR:

1. Test your changes on various directory structures
2. Ensure existing functionality still works
3. Add examples demonstrating new features
4. Update documentation as needed

### Manual Testing

```bash
# Create a test directory
mkdir test-structure
python3 scripts/touch_fake.py test-structure/large-file.bin 100M

# Run validators
python3 validator/validate_structure.py test-structure/
python3 validator/check_links.py test-structure/
```

## Submitting Changes

1. Commit your changes with clear, descriptive messages
2. Push to your fork
3. Open a Pull Request with:
   - Clear description of changes
   - Why the changes are needed
   - Examples of usage (if applicable)
   - Any breaking changes highlighted

## Areas for Contribution

### High Priority
- Unit tests with pytest
- Additional project type detection (Django, Flask, React, etc.)
- JSON output format option
- Interactive fix mode (prompt before changes)

### Features
- HTML report generation
- Git integration (commit before fixes)
- Configuration file support (.validator.yaml)
- Exclude patterns (like .gitignore)
- Custom validation rules

### Documentation
- Video tutorial or demo
- More organization pattern examples
- Best practices guide
- FAQ section

### Tools
- VS Code extension
- GitHub Action
- Pre-commit hook
- CI/CD integration examples

## Code Review Process

1. Maintainer will review within 1 week
2. Feedback will be provided if changes needed
3. Once approved, changes will be merged
4. You'll be added to contributors list!

## Questions?

Open an issue with the `question` label or reach out directly.

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the code, not the person
- Help others learn and grow

Thank you for contributing! 🎉
