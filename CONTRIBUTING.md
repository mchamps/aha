# Contributing to Aha.io API Helper

Thank you for your interest in contributing to this project! This document provides guidelines and information for contributors.

## Code of Conduct

Please be respectful and constructive in all interactions. We welcome contributors of all experience levels.

## How to Contribute

### Reporting Issues

If you find a bug or have a suggestion:

1. Check if the issue already exists in the [Issues](https://github.com/your-repo/aha/issues) section
2. If not, create a new issue with:
   - A clear, descriptive title
   - Detailed description of the problem or suggestion
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Your environment (OS, Python version, etc.)

### Submitting Changes

1. **Fork the repository** and create a new branch for your changes
2. **Make your changes** following the guidelines below
3. **Test your changes** to ensure they work correctly
4. **Submit a pull request** with a clear description of your changes

### Branch Naming

Use descriptive branch names:
- `feature/add-new-endpoint` - For new features
- `fix/pagination-bug` - For bug fixes
- `docs/update-readme` - For documentation updates

## Guidelines

### Code Style

For Python code:
- Follow [PEP 8](https://pep8.org/) style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and concise

### Documentation

- Update the README if adding new features or endpoints
- Add comments to explain complex logic
- Include usage examples for new functionality

### Postman Collection

When updating the Postman collection:
- Use variables (`{{aha_subdomain}}`, `{{aha_api_key}}`) instead of hardcoded values
- Add descriptions to new requests
- Organize requests into appropriate folders
- Test endpoints before submitting

### Security

**Important:** Never commit sensitive information!

- Do not include API keys, passwords, or personal data
- Use environment variables for credentials
- Review your changes for accidental credential exposure before committing

## What We're Looking For

Contributions in these areas are especially welcome:

- **New API endpoint examples** - Add coverage for additional Aha.io API endpoints
- **Documentation improvements** - Clarify existing docs or add new guides
- **Bug fixes** - Fix issues in example scripts or documentation
- **Code examples** - Add examples in other languages (JavaScript, Ruby, etc.)
- **Error handling** - Improve error handling in example scripts

## Testing

Before submitting:

1. Ensure all example scripts run without errors (with valid credentials)
2. Verify Postman requests work correctly
3. Check that documentation is accurate and up-to-date

## Questions?

If you have questions about contributing, feel free to open an issue for discussion.

## License

By contributing to this project, you agree that your contributions will be licensed under the same license as the project.

---

Thank you for helping improve this project!
