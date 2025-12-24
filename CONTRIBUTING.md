# 🤝 Contributing to SmartShrink AI

First off, thank you for considering contributing to SmartShrink AI! 🎉

It's people like you that make SmartShrink AI such a great tool.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Pull Request Process](#pull-request-process)
- [Coding Standards](#coding-standards)
- [Commit Messages](#commit-messages)
- [Testing](#testing)

## 📜 Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

### Our Standards

- ✅ Be respectful and inclusive
- ✅ Welcome newcomers and help them learn
- ✅ Focus on what is best for the community
- ✅ Show empathy towards other community members
- ❌ No harassment, trolling, or discriminatory behavior
- ❌ No spam or self-promotion

## 🎯 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce**
- **Expected behavior**
- **Actual behavior**
- **Screenshots** (if applicable)
- **Environment details** (OS, Python version, Node version)

**Bug Report Template:**
```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce:
1. Go to '...'
2. Click on '...'
3. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
- OS: [e.g. Windows 11]
- Python: [e.g. 3.10]
- Node: [e.g. 18.0]
- Browser: [e.g. Chrome 120]
```

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Clear title and description**
- **Use case** - Why is this enhancement useful?
- **Proposed solution**
- **Alternative solutions** considered
- **Additional context**

### Your First Code Contribution

Unsure where to begin? Look for issues labeled:
- `good first issue` - Good for newcomers
- `help wanted` - Extra attention needed
- `documentation` - Documentation improvements

### Pull Requests

1. Fork the repo and create your branch from `main`
2. Make your changes
3. Add tests if applicable
4. Update documentation
5. Ensure tests pass
6. Submit pull request

## 🛠️ Development Setup

### Prerequisites

- Python 3.8+
- Node.js 18+
- Git
- FFmpeg (optional, for video)
- Ghostscript (optional, for PDF)

### Setup Steps

1. **Fork and Clone**
   ```bash
git clone https://github.com/ustadzCoding-dev/smartShrinkAI.git
cd smartShrinkAI
   ```

2. **Backend Setup**
   ```bash
   cd backend
   python -m venv env
   # Windows:
   env\Scripts\activate
   # Linux/Mac:
   source env/bin/activate
   
   pip install -r requirements.txt
   pip install -r requirements-dev.txt  # Dev dependencies
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   ```

4. **Run Development Servers**
   ```bash
   # Terminal 1 - Backend
   cd backend
   python -m uvicorn main:app --reload
   
   # Terminal 2 - Frontend
   cd frontend
   npm run dev
   ```

## 🔄 Pull Request Process

### Before Submitting

- [ ] Code follows project style guidelines
- [ ] Self-review of your own code
- [ ] Comments added for complex code
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] All tests pass
- [ ] No new warnings
- [ ] Commit messages follow conventions

### PR Template

```markdown
## Description
Brief description of changes.

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe tests performed.

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-reviewed code
- [ ] Commented complex code
- [ ] Updated documentation
- [ ] Added tests
- [ ] Tests pass
- [ ] No new warnings

## Screenshots (if applicable)
Add screenshots here.
```

### Review Process

1. At least one maintainer review required
2. All CI checks must pass
3. No merge conflicts
4. Documentation updated
5. Changelog updated (for significant changes)

## 📝 Coding Standards

### Python (Backend)

**Style Guide:** PEP 8

```python
# Good
def compress_file(file_path: str, method: str) -> dict:
    """
    Compress file using specified method.
    
    Args:
        file_path: Path to file
        method: Compression method
        
    Returns:
        dict: Compression result
    """
    result = perform_compression(file_path, method)
    return result

# Bad
def compressFile(filePath,method):
    result=perform_compression(filePath,method)
    return result
```

**Tools:**
```bash
# Format code
black backend/

# Lint code
flake8 backend/

# Type check
mypy backend/
```

### JavaScript (Frontend)

**Style Guide:** Airbnb JavaScript Style Guide

```javascript
// Good
const handleUpload = async (file) => {
  try {
    const result = await uploadFile(file);
    return result;
  } catch (error) {
    console.error('Upload failed:', error);
    throw error;
  }
};

// Bad
function handleUpload(file){
  uploadFile(file).then(result=>{return result}).catch(error=>{console.log(error)})
}
```

**Tools:**
```bash
# Lint code
npm run lint

# Format code
npm run format
```

### General Guidelines

- **Naming Conventions**
  - Variables: `snake_case` (Python), `camelCase` (JS)
  - Functions: `snake_case` (Python), `camelCase` (JS)
  - Classes: `PascalCase`
  - Constants: `UPPER_SNAKE_CASE`

- **Comments**
  - Write self-documenting code
  - Comment complex logic
  - Use docstrings (Python) / JSDoc (JS)

- **File Organization**
  - One class per file (when applicable)
  - Group related functions
  - Keep files under 500 lines

## 💬 Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting
- `refactor`: Code restructuring
- `test`: Tests
- `chore`: Maintenance

**Examples:**
```bash
feat(api): add batch compression endpoint

Add new endpoint /batch_compress for compressing multiple files
at once. Includes rate limiting and error handling.

Closes #123

---

fix(frontend): resolve upload progress bar issue

Progress bar was not updating correctly during file upload.
Fixed by adding proper state management.

Fixes #456

---

docs(readme): update installation instructions

Add Windows-specific installation steps and troubleshooting
section for common issues.
```

## 🧪 Testing

### Backend Tests

```bash
cd backend

# Run all tests
pytest

# Run specific test
pytest tests/test_compression.py

# Run with coverage
pytest --cov=backend tests/
```

### Frontend Tests

```bash
cd frontend

# Run all tests
npm test

# Run specific test
npm test -- FileUpload.test.js

# Run with coverage
npm test -- --coverage
```

### Test Guidelines

- Write tests for new features
- Maintain test coverage >80%
- Test edge cases
- Mock external dependencies
- Use descriptive test names

**Example:**
```python
def test_compress_pdf_with_ai_method():
    """Test PDF compression using AI method."""
    file_id = upload_test_file("test.pdf")
    result = compress_file(file_id, method="ai")
    
    assert result["status"] == "ok"
    assert result["size_after"] < result["size_before"]
    assert result["compression_method"] in ["gs", "gzip"]
```

## 📚 Documentation

### Code Documentation

- Add docstrings to all functions/classes
- Document parameters and return values
- Include usage examples

### User Documentation

Update relevant docs in `docs/`:
- API changes → `docs/03-api-documentation/`
- New features → `docs/04-features/`
- Setup changes → `docs/01-getting-started/`

### Changelog

Update `CHANGELOG.md` for significant changes:
- Add entry under `[Unreleased]`
- Use appropriate category (Added/Changed/Fixed/etc.)
- Link to issue/PR

## 🏷️ Issue Labels

| Label | Description |
|-------|-------------|
| `bug` | Something isn't working |
| `enhancement` | New feature or request |
| `documentation` | Documentation improvements |
| `good first issue` | Good for newcomers |
| `help wanted` | Extra attention needed |
| `question` | Further information requested |
| `wontfix` | This will not be worked on |
| `duplicate` | Duplicate issue |

## 🎓 Resources

- [Python Style Guide (PEP 8)](https://pep8.org/)
- [Airbnb JavaScript Style Guide](https://github.com/airbnb/javascript)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [How to Write a Git Commit Message](https://chris.beams.io/posts/git-commit/)

## 📞 Questions?

- 💬 [GitHub Discussions](https://github.com/ustadzCoding-dev/smartShrinkAI/discussions)
- 📧 Email: dev@smartshrink.ai
- 🐛 [GitHub Issues](https://github.com/ustadzCoding-dev/smartShrinkAI/issues)

## 🙏 Thank You!

Your contributions make SmartShrink AI better for everyone. We appreciate your time and effort! ❤️

---

**Happy Contributing! 🚀**
