# Contributing to AI Sign Language Translator

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Respect different viewpoints

## How to Contribute

### Reporting Bugs

1. Check if the bug already exists in Issues
2. Use the bug report template
3. Include:
   - Windows version
   - Application version
   - Steps to reproduce
   - Expected vs actual behavior
   - Screenshots/logs

### Suggesting Features

1. Check existing feature requests
2. Describe the feature clearly
3. Explain the use case
4. Consider implementation complexity

### Code Contributions

#### Setup Development Environment

```bash
# Fork and clone the repository
git clone https://github.com/YOUR_USERNAME/ai-sign-language-translator.git
cd ai-sign-language-translator

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Run tests
pytest
```

#### Coding Standards

- Follow PEP 8 style guide
- Use type hints
- Write docstrings (Google style)
- Add unit tests for new features
- Keep functions focused and small
- Use meaningful variable names

#### Example Code Style

```python
def process_gesture(
    landmarks: np.ndarray,
    confidence_threshold: float = 0.7
) -> Optional[Dict[str, Any]]:
    """
    Process hand landmarks to recognize gesture.

    Args:
        landmarks: Hand landmark coordinates (21x3 array)
        confidence_threshold: Minimum confidence for recognition

    Returns:
        Dictionary with gesture info, or None if not recognized

    Raises:
        ValueError: If landmarks have invalid shape
    """
    if landmarks.shape != (21, 3):
        raise ValueError("Invalid landmark shape")

    # Implementation...
    return result
```

#### Pull Request Process

1. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Write code
   - Add tests
   - Update documentation

3. **Test your changes**
   ```bash
   pytest
   python scripts/run_dev.py  # Manual testing
   ```

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add feature: description"
   ```

5. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Open a Pull Request**
   - Use the PR template
   - Link related issues
   - Describe changes clearly
   - Add screenshots if UI changes

#### Commit Message Guidelines

```
<type>: <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting)
- `refactor`: Code refactoring
- `test`: Adding tests
- `chore`: Build/tooling changes

**Example:**
```
feat: Add support for BSL gestures

Implements British Sign Language alphabet recognition
alongside existing ASL support. Users can switch between
languages in settings.

Closes #123
```

### Testing Guidelines

- Write unit tests for all new functions
- Aim for >80% code coverage
- Test edge cases
- Use pytest fixtures
- Mock external dependencies

### Documentation

- Update README.md for new features
- Add docstrings to all functions/classes
- Update USER_GUIDE.md for user-facing changes
- Include code examples

## Project Structure

```
src/ai_sign_translator/
├── core/          # Core AI/ML modules
├── ui/            # User interface
├── utils/         # Utilities
├── resources/     # Assets
└── models/        # ML models
```

## Need Help?

- Check existing issues and discussions
- Ask questions in GitHub Discussions
- Contact maintainers

## Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Credited in release notes
- Acknowledged in documentation

Thank you for contributing! 🙏
