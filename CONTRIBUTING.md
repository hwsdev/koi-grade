# Contributing to Koi Fish Grade Classifier

First off, thank you for considering contributing to Koi Fish Grade Classifier! 🐟

## How Can I Contribute?

### 🐛 Reporting Bugs

Before creating bug reports, please check existing issues. When you create a bug report, include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce the problem**
- **Provide specific examples**
- **Describe the behavior you observed** and **what you expected**
- **Include screenshots** if possible
- **Include your environment details** (OS, Python version, etc.)

### 💡 Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Use a clear and descriptive title**
- **Provide a detailed description** of the suggested enhancement
- **Explain why this enhancement would be useful**
- **List examples** of how it would work

### 🔧 Pull Requests

1. **Fork the repo** and create your branch from `main`
2. **Make your changes** following the code style
3. **Test your changes** thoroughly
4. **Update documentation** if needed
5. **Write clear commit messages**
6. **Submit a pull request**

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/koi-grade.git
cd koi-grade

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Run tests (when available)
pytest

# Run application
streamlit run app.py
```

## Code Style Guidelines

- Follow **PEP 8** style guide
- Use **meaningful variable names**
- Add **docstrings** to functions
- Keep functions **small and focused**
- Write **comments** for complex logic
- Use **type hints** where appropriate

### Example:

```python
def process_image(image: np.ndarray, target_size: tuple) -> np.ndarray:
    """
    Process image for model input.
    
    Args:
        image: Input image as numpy array
        target_size: Tuple of (width, height)
    
    Returns:
        Processed image array
    """
    # Implementation
    pass
```

## Project Structure

```
koi-grade/
├── app.py              # Main Streamlit app
├── config/             # Configuration files
├── utils/              # Utility functions
├── models/             # ML models
├── data/               # Datasets
├── scripts/            # Deployment scripts
└── tests/              # Test files (TBD)
```

## Commit Message Guidelines

Use clear and meaningful commit messages:

- `feat: Add new koi type classification`
- `fix: Correct color detection algorithm`
- `docs: Update deployment guide`
- `style: Format code according to PEP 8`
- `refactor: Restructure image processing module`
- `test: Add unit tests for grading function`
- `chore: Update dependencies`

## Testing

Currently, the project uses manual testing. We're working on:
- Unit tests with pytest
- Integration tests
- End-to-end tests

If you add tests, please:
- Write clear test names
- Test edge cases
- Ensure tests pass before submitting PR

## Documentation

When adding new features:
- Update README.md
- Add docstrings to new functions
- Update relevant .md files
- Add examples if applicable

## Areas Needing Contribution

### High Priority
- [ ] Deep learning model training
- [ ] Dataset collection and annotation
- [ ] Unit tests
- [ ] Performance optimization

### Medium Priority
- [ ] Additional koi types support
- [ ] Improved UI/UX
- [ ] Multi-language support
- [ ] API documentation

### Low Priority
- [ ] Mobile app
- [ ] Advanced analytics
- [ ] Social features

## Questions?

Feel free to open an issue with the `question` label.

## Code of Conduct

### Our Pledge

We pledge to make participation in our project a harassment-free experience for everyone.

### Our Standards

✅ **Positive behavior:**
- Using welcoming language
- Being respectful of differing viewpoints
- Gracefully accepting constructive criticism
- Focusing on what is best for the community

❌ **Unacceptable behavior:**
- Trolling, insulting, or derogatory comments
- Public or private harassment
- Publishing others' private information
- Other conduct which could reasonably be considered inappropriate

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing!** 🎉
