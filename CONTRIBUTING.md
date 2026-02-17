# Contributing to Observe.AI SDK

Thank you for your interest in contributing to the Observe.AI SDK! This document provides guidelines and information for contributors.

## 🚀 Quick Start

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/observe-ai-sdk.git`
3. Create a virtual environment: `python -m venv venv`
4. Activate it: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
5. Install dependencies: `pip install -r requirements.txt`
6. Make your changes
7. Test your changes: `python -c "import observe_ai_sdk; print('Works!')"`
8. Submit a pull request

## 🧪 Testing

Before submitting a PR, please test your changes:

```bash
# Test basic functionality
python -c "
import observe_ai_sdk as observe_ai
client = observe_ai.initialize(api_key='test')
client.track_llm_call('test-model', [{'role': 'user', 'content': 'test'}], 'response')
print('✅ Tests pass')
"
```

## 📝 Code Style

- Follow PEP 8 Python style guidelines
- Use meaningful variable and function names
- Add docstrings to new functions and classes
- Keep lines under 100 characters when possible

## 🐛 Bug Reports

When reporting bugs, please include:

- Python version
- Operating system
- Steps to reproduce the issue
- Expected vs actual behavior
- Any error messages

## 💡 Feature Requests

We welcome feature requests! Please include:

- Clear description of the feature
- Use case and rationale
- Example of how it would work
- Any relevant implementation details

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## 🙏 Thank You

Every contribution helps make the Observe.AI SDK better for the entire community!
