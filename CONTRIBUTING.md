# Contributing to Sorter

Thank you for your interest in contributing to Sorter! This document provides guidelines for contributors.

## Getting Started

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Run tests to ensure everything works
5. Commit your changes: `git commit -m 'Add amazing feature'`
6. Push to the branch: `git push origin feature/amazing-feature`
7. Open a merge request

## Development Setup

```bash
# Clone your fork
git clone https://gitlab.com/user4302_Projects/coding/python/sort-into-folders-of-x.git
cd sort-into-folders-of-x/scripts

# Install dependencies (uses uv)
uv --version

# Run tests to verify setup
uv run python run_tests.py
```

## Code Style

- Follow PEP 8 for Python code formatting
- Use meaningful variable and function names
- Add docstrings to public functions and classes
- Keep functions focused and small
- Write tests for new functionality

## Testing

- All tests must pass: `uv run python run_tests.py`
- Add tests for new features
- Ensure test coverage remains high
- Test both success and error scenarios

## Submitting Changes

- Ensure your code follows the existing style
- Update documentation if needed
- Include tests for new functionality
- Keep commits focused and descriptive

## Discussion

For any questions, bug reports, feature requests, or security concerns, please open an issue on GitLab: https://gitlab.com/user4302_Projects/coding/python/sort-into-folders-of-x/-/issues

No email or direct messaging support is available.
