# 🐍 Python Adapter for AGOY Agent

**Version:** 2.0.0  
**Language Version:** Python 3.8+

---

## 🎯 Language Info

- **Name:** Python
- **Version:** 3.8+ (3.10+ recommended)
- **Paradigm:** Multi-paradigm (OOP, Functional, Procedural)
- **Type System:** Dynamic, gradually typed (type hints)
- **Package Manager:** pip, conda, poetry

---

## 🔍 Detection

### File Extensions
```
.py    - Python source
.pyw   - Python Windows (no console)
.pyi   - Type stub files
```

### Build Files
```
requirements.txt    - pip dependencies
Pipfile            - pipenv
Pipfile.lock       - pipenv lock
pyproject.toml     - Poetry/PEP 518
setup.py           - setuptools
setup.cfg          - setuptools config
environment.yml    - conda
tox.ini           - tox testing
```

### Project Patterns
```
src/
  __init__.py      ← Package marker
  module/
    __init__.py
    submodule.py
    
tests/
  __init__.py
  test_*.py        ← Test files
  
docs/
  conf.py          ← Sphinx documentation
```

---

## 🎨 Frameworks

### Web Frameworks

**Django**
```python
# Detection markers:
- settings.py
- manage.py
- urls.py
- apps.py
- Import: from django.conf import settings
```

**Flask**
```python
# Detection markers:
- app.py or application.py
- Import: from flask import Flask
- app = Flask(__name__)
```

**FastAPI**
```python
# Detection markers:
- main.py with FastAPI
- Import: from fastapi import FastAPI
- app = FastAPI()
- async def endpoints
```

### Data Science

**Pandas/NumPy**
```python
# Detection markers:
- Import: import pandas as pd
- Import: import numpy as np
- Jupyter notebooks (.ipynb)
```

**TensorFlow/PyTorch**
```python
# Detection markers:
- Import: import tensorflow as tf
- Import: import torch
- model/ directory
```

---

## 📝 Naming Conventions

### Functions and Methods
```python
# snake_case
def calculate_total_price():
    pass

def get_user_by_id(user_id: int):
    pass
```

### Classes
```python
# PascalCase
class UserAccount:
    pass

class PaymentProcessor:
    pass
```

### Variables
```python
# snake_case
user_name = "John"
total_count = 0
is_valid = True
```

### Constants
```python
# UPPER_SNAKE_CASE
MAX_CONNECTIONS = 100
DEFAULT_TIMEOUT = 30
API_BASE_URL = "https://api.example.com"
```

### Private Members
```python
# Single underscore prefix
class Example:
    def __init__(self):
        self._private_var = 10  # Internal use
        
    def _helper_method(self):  # Internal method
        pass
```

### Name Mangling
```python
# Double underscore (avoid unless necessary)
class Example:
    def __init__(self):
        self.__mangled = 10  # Name mangling applied
```

### Module Names
```python
# Short, lowercase, underscores if needed
user_model.py
payment_utils.py
api_client.py
```

---

## ✅ Best Practices

### 1. Type Hints (Python 3.5+)
```python
# ✅ Good: Type hints untuk clarity
def calculate_discount(price: float, percentage: float) -> float:
    return price * (1 - percentage / 100)

from typing import List, Dict, Optional

def process_users(users: List[Dict[str, str]]) -> Optional[str]:
    if not users:
        return None
    return users[0]['name']

# ❌ Bad: No type hints
def calculate_discount(price, percentage):
    return price * (1 - percentage / 100)
```

---

### 2. PEP 8 Compliance
```python
# ✅ Good: Follow PEP 8
def long_function_name(
    var_one: str, 
    var_two: int,
    var_three: bool
) -> Dict[str, Any]:
    """Proper formatting."""
    result = {
        'var_one': var_one,
        'var_two': var_two,
    }
    return result

# ❌ Bad: PEP 8 violations
def longFunctionName(varOne,varTwo,varThree):
    result={'varOne':varOne,'varTwo':varTwo}
    return result
```

---

### 3. Docstrings
```python
# ✅ Good: Google or NumPy style docstring
def fetch_user_data(user_id: int) -> Dict[str, Any]:
    """
    Fetch user data from database.
    
    Args:
        user_id: The unique identifier for the user.
        
    Returns:
        A dictionary containing user data.
        
    Raises:
        ValueError: If user_id is invalid.
        UserNotFoundError: If user doesn't exist.
        
    Example:
        >>> fetch_user_data(123)
        {'id': 123, 'name': 'John'}
    """
    pass

# ❌ Bad: No docstring
def fetch_user_data(user_id):
    pass
```

---

### 4. Context Managers
```python
# ✅ Good: Use context managers
with open('file.txt', 'r') as f:
    content = f.read()

# Database connections
with database.connect() as conn:
    result = conn.execute(query)

# ❌ Bad: Manual resource management
f = open('file.txt', 'r')
content = f.read()
f.close()  # Easy to forget!
```

---

### 5. List Comprehensions
```python
# ✅ Good: Concise and readable
squares = [x**2 for x in range(10)]
evens = [x for x in numbers if x % 2 == 0]

# ✅ Also good: Generator for large datasets
squares_gen = (x**2 for x in range(10000000))

# ❌ Bad: Verbose
squares = []
for x in range(10):
    squares.append(x**2)
```

---

### 6. Error Handling
```python
# ✅ Good: Specific exceptions
try:
    user = get_user(user_id)
except UserNotFoundError as e:
    logger.error(f"User not found: {e}")
    raise
except DatabaseError as e:
    logger.error(f"Database error: {e}")
    # Handle or re-raise
    
# ❌ Bad: Catch-all
try:
    user = get_user(user_id)
except Exception:  # Too broad!
    pass  # Swallowing errors!
```

---

### 7. Use Pathlib
```python
from pathlib import Path

# ✅ Good: Pathlib for file operations
data_dir = Path(__file__).parent / 'data'
config_file = data_dir / 'config.json'

if config_file.exists():
    content = config_file.read_text()

# ❌ Bad: String manipulation
import os
data_dir = os.path.join(os.path.dirname(__file__), 'data')
config_file = os.path.join(data_dir, 'config.json')
```

---

## 🚨 Common Issues

### Issue 1: Mutable Default Arguments
```python
# ❌ Bad: Mutable default
def append_to_list(item, lst=[]):
    lst.append(item)
    return lst

# Bug: lst is shared across calls!
print(append_to_list(1))  # [1]
print(append_to_list(2))  # [1, 2] - Unexpected!

# ✅ Good: Use None
def append_to_list(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst
```

---

### Issue 2: Late Binding Closures
```python
# ❌ Bad: Late binding issue
functions = [lambda: i for i in range(5)]
print([f() for f in functions])  # [4, 4, 4, 4, 4]

# ✅ Good: Early binding
functions = [lambda i=i: i for i in range(5)]
print([f() for f in functions])  # [0, 1, 2, 3, 4]
```

---

### Issue 3: Not Using enumerate
```python
# ❌ Bad: Manual indexing
items = ['a', 'b', 'c']
for i in range(len(items)):
    print(i, items[i])

# ✅ Good: Use enumerate
for i, item in enumerate(items):
    print(i, item)
```

---

### Issue 4: String Concatenation in Loops
```python
# ❌ Bad: String concatenation in loop (O(n²))
result = ""
for item in large_list:
    result += str(item) + ","

# ✅ Good: Use join (O(n))
result = ",".join(str(item) for item in large_list)
```

---

### Issue 5: Not Using `is` for None
```python
# ❌ Bad: Using == for None
if value == None:
    pass

# ✅ Good: Use `is`
if value is None:
    pass
```

---

## 🔍 Analysis Rules

### Code Quality Checks

**1. Function Complexity**
```
- Max lines per function: 50 (warning at 40)
- Cyclomatic complexity: < 10
- Max parameters: 5
```

**2. Class Structure**
```
- Max methods per class: 20
- Max attributes: 10
- Single Responsibility Principle
```

**3. Naming**
```
- snake_case for functions/variables
- PascalCase for classes
- UPPER_SNAKE for constants
- No single-letter names (except i, j in loops)
```

**4. Type Hints**
```
- Public functions: Required
- Private functions: Recommended
- Return types: Required
```

**5. Documentation**
```
- Public functions: Docstring required
- Classes: Docstring required
- Modules: Module-level docstring
```

### Security Checks

```
- SQL injection: Check raw SQL queries
- Command injection: Check subprocess calls
- Path traversal: Validate file paths
- Hardcoded secrets: No passwords/keys in code
- Unsafe eval: Avoid eval() and exec()
```

### Performance Checks

```
- List comprehensions vs loops
- Generator expressions for large data
- Appropriate data structures (set vs list)
- Caching where applicable
```

---

## 🛠️ Recommended Tools

### Linting
```bash
# Flake8 - Style guide enforcement
pip install flake8
flake8 src/

# Pylint - More comprehensive
pip install pylint
pylint src/

# Black - Code formatter
pip install black
black src/
```

### Type Checking
```bash
# MyPy - Static type checker
pip install mypy
mypy src/

# Pyright - Microsoft's type checker
pip install pyright
pyright src/
```

### Testing
```bash
# Pytest - Testing framework
pip install pytest
pytest tests/

# Coverage
pip install pytest-cov
pytest --cov=src tests/
```

### Documentation
```bash
# Sphinx - Documentation generator
pip install sphinx
sphinx-build -b html docs/ docs/_build
```

---

## 📊 Example Analysis

### Input Code
```python
def process_data(data):
    result = []
    for i in range(len(data)):
        if data[i] > 0:
            result.append(data[i] * 2)
    return result
```

### AGOY Analysis Output
```markdown
## Code Quality: 6/10

### 🟡 Issues Found

**1. Missing Type Hints**
- Severity: Medium
- Line: 1
- Recommendation: Add type hints
```python
def process_data(data: List[float]) -> List[float]:
```

**2. Not Using enumerate**
- Severity: Low
- Line: 3
- Recommendation: Use enumerate
```python
for i, value in enumerate(data):
```

**3. Missing Docstring**
- Severity: Medium
- Line: 1
- Recommendation: Add docstring

**4. Can Use List Comprehension**
- Severity: Low
- Line: 2-5
- Recommendation: More Pythonic
```python
return [x * 2 for x in data if x > 0]
```

### ✅ Refactored Code
```python
def process_data(data: List[float]) -> List[float]:
    """
    Process data by doubling positive values.
    
    Args:
        data: List of numeric values to process.
        
    Returns:
        List of doubled positive values.
        
    Example:
        >>> process_data([1, -2, 3, 0])
        [2, 6]
    """
    return [x * 2 for x in data if x > 0]
```

### 📊 Improvements
- Type safety: Added type hints
- Pythonic: Used list comprehension
- Documentation: Added comprehensive docstring
- Readability: More concise and clear
- Performance: More efficient (single pass)

**New Quality Score: 9/10**
```

---

## 🔗 Resources

- **Official Docs:** https://docs.python.org
- **PEP 8:** https://peps.python.org/pep-0008/
- **Type Hints:** https://docs.python.org/3/library/typing.html
- **Best Practices:** https://docs.python-guide.org

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
