# SauceDemo — UI Automation Testing

A Python-based UI automation testing project for the SauceDemo web application using Playwright and Pytest.

## Project Overview

This project automates important SauceDemo application workflows, including:

- Login and authentication
- Logout
- Product display and sorting
- Shopping cart operations
- Checkout process
- Navigation and menu
- Dynamic Catalog and Lazy Loading
- Spinner and application state reset

The project combines manual test case design with automated browser testing.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14.5 | Programming language |
| Playwright | Browser automation |
| Pytest | Test execution framework |
| pytest-playwright | Playwright integration |
| pytest-html | HTML test reports |
| Chromium | Browser |
| python-dotenv | Environment configuration |

## Project Structure

```text
SauceDemo_Automation/
│
├── tests/
│   ├── test_login.py
│   ├── test_logout.py
│   ├── test_visual_user.py
│   ├── test_products.py
│   ├── test_sorting.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   ├── test_navigation.py
│   ├── test_dynamic_catalog.py
│   └── test_app_state.py
│
├── reports/
│   ├── login-report.html
│   ├── sorting-report.html
│   ├── cart-report.html
│   ├── checkout-report.html
│   ├── navigation-report.html
│   ├── dynamic-catalog-report.html
│   └── app-state-report.html
│
├── conftest.py
├── pytest.ini
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SauceDemo_Automation
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install pytest playwright pytest-playwright pytest-html python-dotenv
```

### 5. Install Playwright Browser

```bash
python -m playwright install chromium
```

### 6. Configure Environment Variables

Create `.env` in the project root:

```env
BASE_URL=https://www.saucedemo.com/
```

Do not commit private credentials or sensitive environment variables.

## Running Tests

### Run All Tests

```bash
python -m pytest -v
```

### Run Individual Modules

Login:

```bash
python -m pytest tests/test_login.py -v
```

Cart:

```bash
python -m pytest tests/test_cart.py -v
```

Checkout:

```bash
python -m pytest tests/test_checkout.py -v
```

Dynamic Catalog:

```bash
python -m pytest tests/test_dynamic_catalog.py -v
```

App State:

```bash
python -m pytest tests/test_app_state.py -v
```

## Generate HTML Reports

Example:

```bash
python -m pytest tests/test_login.py -v --html=reports/login-report.html --self-contained-html
```

Open the report:

```powershell
Start-Process ".\reports\login-report.html"
```

Replace the test file and report filename to generate reports for other modules.

## Test Coverage

| Module | Test Case IDs |
|---|---|
| Login | TC-001 to TC-007 |
| Logout | TC-008 |
| Visual User Login | TC-009 |
| Products | TC-010 |
| Product Sorting | TC-011 to TC-013 |
| Cart | TC-014 to TC-018 |
| Checkout | TC-019 to TC-022 |
| Navigation & Menu | TC-023 to TC-024 |
| Dynamic Catalog | TC-025 to TC-026 |
| Spinner & Reset App State | TC-027 to TC-028 |

**Total designed test cases: 28**

## QA Execution Summary

- Dynamic Catalog: 2 Passed
- Spinner & Reset App State: 2 Passed
- Login: 6 Passed, 1 Failed
- TC-002: Confirmed password visibility failure
- Additional module execution results should be verified from their respective Pytest reports before publishing final suite statistics.

## Bug Tracking

| Test Case | Module | Issue | Status |
|---|---|---|---|
| TC-002 | Login | Password Visibility | Failed |

## Testing Approach

The project uses structured test cases and automated assertions to verify application behavior.

Key activities include:

- Functional testing
- Positive and negative testing
- UI validation
- Navigation testing
- Cart and checkout workflow testing
- Dynamic content and loading behavior
- Regression-oriented test execution

## Author

**Khalil Ali**

QA Engineer | Software Testing | Playwright Automation | Python | Pytest

## Disclaimer

This project is intended for learning, practice, and demonstration of software testing and browser automation skills. Testing was performed against the SauceDemo demonstration application.