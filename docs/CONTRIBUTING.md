# Contributing to Django CRM

Thank you for your interest in contributing! This guide will help you get started.

## 🎯 Before You Start

1. Read this contributing guide
2. Review the [README.md](README.md) and [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
3. Understand the project architecture
4. Set up your development environment

## 🚀 Development Setup

### 1. Fork and Clone

```bash
# Fork on GitHub, then clone your fork
git clone https://github.com/YOUR_USERNAME/django-crm.git
cd django-crm
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt  # If exists
```

### 4. Setup Database

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## 📋 Development Workflow

### Creating a Feature Branch

```bash
# Update main branch
git checkout main
git pull origin main

# Create feature branch
git checkout -b feature/your-feature-name
```

Branch naming conventions:
- `feature/` - New features
- `bugfix/` - Bug fixes
- `docs/` - Documentation updates
- `refactor/` - Code refactoring

### Making Changes

1. **Write tests first** (TDD approach)
2. **Implement feature**
3. **Update documentation**
4. **Run tests**: `python manage.py test`
5. **Check code style**: `flake8 crm_app/`

### Code Style

- Follow PEP 8
- Use descriptive variable names
- Add docstrings to functions and classes
- Keep functions focused and small

### Commit Guidelines

```bash
# Make meaningful commits
git add .
git commit -m "feat: Add new feature description

- Detailed explanation of changes
- Mention related issues
- Keep commits atomic"
```

Commit message format:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation
- `refactor:` - Code refactoring
- `test:` - Adding tests
- `chore:` - Maintenance

### Push and Pull Request

```bash
# Push your branch
git push origin feature/your-feature-name

# Create Pull Request on GitHub
```

## 🧪 Testing Requirements

### Running Tests

```bash
# Run all tests
python manage.py test

# Run specific test
python manage.py test crm_app.tests.CompanyModelTestCase

# With coverage
pip install coverage
coverage run --source='crm_app' manage.py test
coverage report
```

### Writing Tests

```python
# Example test in crm_app/tests.py
from django.test import TestCase
from crm_app.models import Company

class CompanyTestCase(TestCase):
    def setUp(self):
        """Set up test data"""
        pass
    
    def test_feature(self):
        """Test specific feature"""
        pass
```

**Test Requirements:**
- All new features must have tests
- Maintain minimum 80% code coverage
- Test both happy path and edge cases

## 📝 Documentation

### Update Docs When:
- Adding new models or fields
- Creating new API endpoints
- Changing configuration
- Modifying deployment process

### Files to Update:
- `README.md` - Main features
- `PROJECT_STRUCTURE.md` - Architecture changes
- `DEPLOYMENT.md` - Deployment changes
- Model docstrings - Database schema changes
- View docstrings - API documentation

### Documentation Style

```python
def create_deal(title, amount, probability):
    """
    Create a new sales deal.
    
    Args:
        title (str): Deal title
        amount (Decimal): Deal value
        probability (int): Win probability (0-100)
    
    Returns:
        Deal: Created deal instance
    
    Raises:
        ValueError: If amount is negative
    """
```

## 🔍 Code Review Process

All PRs require:

1. **Tests Passing**: All tests must pass
2. **Code Review**: At least one reviewer approval
3. **Documentation**: Updated docs if needed
4. **Coverage**: No decrease in coverage

## 🐛 Reporting Bugs

### Before Reporting:
1. Check existing issues
2. Try to reproduce with latest code
3. Gather debug information

### Bug Report Template:
```markdown
## Description
Brief description of the bug

## Steps to Reproduce
1. Step 1
2. Step 2
3. ...

## Expected Behavior
What should happen

## Actual Behavior
What actually happens

## Environment
- Django version:
- Python version:
- Database:
```

## 💡 Feature Requests

### Before Requesting:
1. Check existing issues/discussions
2. Ensure it aligns with project goals

### Feature Request Template:
```markdown
## Title
Clear, descriptive title

## Description
Detailed explanation of feature

## Use Case
Why this feature is needed

## Proposed Solution
How should it work

## Examples
Code examples or mockups
```

## 🏗️ Architecture Guidelines

### Adding New Models

1. **Create in `models.py`**:
   - Include docstrings
   - Use meaningful field names
   - Add Meta ordering/constraints

2. **Create Serializer** in `serializers.py`
3. **Create ViewSet** in `views.py`
4. **Register in admin** in `admin.py`
5. **Add URLs** in `urls.py`
6. **Create templates** if needed
7. **Write tests** in `tests.py`
8. **Update documentation**

### API Endpoint Pattern

```python
# In views.py
class CompanyViewSet(viewsets.ModelViewSet):
    """API ViewSet for Company model."""
    serializer_class = CompanySerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # Filter by user
        return Company.objects.filter(owner=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

# In urls.py
router.register(r'companies', views.CompanyViewSet, basename='company')
```

### View/Template Pattern

```python
# In views.py
class CompanyListView(LoginRequiredMixin, ListView):
    model = Company
    template_name = 'crm_app/company_list.html'
    
    def get_queryset(self):
        return Company.objects.filter(owner=self.request.user)

# In urls.py
path('companies/', views.CompanyListView.as_view(), name='company-list'),
```

## 📦 Dependency Management

### Adding Dependencies

1. Test the library
2. Add to `requirements.txt`
3. Document the reason
4. Update `README.md` if needed
5. Commit with explanation

### Version Pinning

```bash
# Check for vulnerabilities
pip-audit

# Update safely
pip install --upgrade -r requirements.txt
```

## 🔐 Security Considerations

When contributing:
- Never commit secrets or credentials
- Validate user input
- Use Django's built-in security features
- Follow OWASP guidelines
- Check for SQL injection vulnerabilities
- Use parameterized queries

## 📚 Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Bootstrap 5 Docs](https://getbootstrap.com/docs/)
- [PEP 8 Style Guide](https://www.python.org/dev/peps/pep-0008/)

## ✅ PR Checklist

Before submitting your PR:

- [ ] Feature branch created from `main`
- [ ] Changes are focused and minimal
- [ ] All tests pass
- [ ] New tests added
- [ ] Code follows style guide
- [ ] Docstrings updated
- [ ] Documentation updated
- [ ] No merge conflicts
- [ ] Commit messages are clear
- [ ] No sensitive data committed

## 🤝 Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Ask questions before assuming
- Acknowledge and appreciate contributions
- Report issues appropriately

## 📞 Getting Help

- **Discussions**: GitHub discussions for questions
- **Issues**: GitHub issues for bugs/features
- **Documentation**: Check README and guides first
- **Community**: Be part of the project community

## 🎉 Thank You!

Your contributions make this project better. We appreciate:
- Bug reports
- Feature requests
- Code improvements
- Documentation updates
- Community support

---

**Happy contributing! 🚀**
