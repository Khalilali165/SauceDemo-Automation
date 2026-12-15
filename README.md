# SauceDemo — UI Automation Testing

A Python-based UI automation testing project for the SauceDemo web application using **Playwright** and **Pytest**.

## Project Overview

This project automates important SauceDemo application workflows, including:

- Login and authentication
- Logout
- Visual user login
- Product display and sorting
- Shopping cart operations
- Checkout process
- Navigation and menu
- Dynamic Catalog and Lazy Loading
- Spinner and application state reset

The project combines manual test case design with automated browser testing. Tests are organized by module and can be executed individually or across multiple browser engines.

**Target application:** https://www.saucedemo.com/

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14.5 | Programming language |
| Playwright | Browser automation |
| Pytest 9.2.0 | Test execution framework |
| pytest-playwright 0.10.0 | Playwright integration |
| pytest-html 4.2.0 | HTML test reports |
| python-dotenv | Environment configuration |
| Chromium | Browser engine |
| Firefox | Browser engine |
| WebKit | Browser engine |
| Git and GitHub | Version control and source hosting |

Versions reflect the environment recorded during recent test runs and may change.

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
├── reports/                 # Generated HTML test reports
├── screenshots/             # Automatically captured failure screenshots
│
├── conftest.py              # Shared fixtures and failure screenshot hook
├── pytest.ini               # Pytest configuration
├── .env                     # Local environment variables (not committed)
├── .env.example             # Example environment configuration
├── .gitignore
└── README.md
```

Generated report and screenshot files may be excluded from Git by `.gitignore`. Keep the `reports/` and `screenshots/` folders locally when you need to retain execution evidence.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Khalilali165/SauceDemo-Automation.git
cd SauceDemo-Automation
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

If PowerShell blocks script execution, use this process-scoped command for the current terminal session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install pytest==9.2.0 playwright pytest-playwright==0.10.0 pytest-html==4.2.0 python-dotenv
```

If a `requirements.txt` is added to the repository, install dependencies with:

```bash
python -m pip install -r requirements.txt
```

### 5. Install Playwright Browsers

Install all three supported browser engines:

```bash
python -m playwright install chromium firefox webkit
```

### 6. Configure Environment Variables

Create `.env` in the project root:

```env
BASE_URL=https://www.saucedemo.com/
```

Do not commit private credentials, tokens, or sensitive environment variables. Keep `.env` excluded through `.gitignore`.

## Running Tests

### Run All Tests

Run using the default browser configured for the project:

```bash
python -m pytest tests/ -v
```

### Run Individual Modules

Login:

```bash
python -m pytest tests/test_login.py -v
```

Logout:

```bash
python -m pytest tests/test_logout.py -v
```

Visual User:

```bash
python -m pytest tests/test_visual_user.py -v
```

Products:

```bash
python -m pytest tests/test_products.py -v
```

Sorting:

```bash
python -m pytest tests/test_sorting.py -v
```

Cart:

```bash
python -m pytest tests/test_cart.py -v
```

Checkout:

```bash
python -m pytest tests/test_checkout.py -v
```

Navigation:

```bash
python -m pytest tests/test_navigation.py -v
```

Dynamic Catalog:

```bash
python -m pytest tests/test_dynamic_catalog.py -v
```

App State:

```bash
python -m pytest tests/test_app_state.py -v
```

### Run a Specific Test Case

Example — TC-007 on Firefox:

```powershell
python -m pytest tests/test_login.py -v -k TC007 --browser firefox
```

## Cross-Browser Testing

The framework supports Chromium, Firefox, and WebKit.

### Run all tests in Chromium

```powershell
python -m pytest tests/ -v --browser chromium
```

### Run all tests in Firefox

```powershell
python -m pytest tests/ -v --browser firefox
```

### Run all tests in WebKit

```powershell
python -m pytest tests/ -v --browser webkit
```

### Run tests across all three browsers

```powershell
python -m pytest tests/ -v --browser chromium --browser firefox --browser webkit
```

### Run an individual module in a specific browser

Example:

```powershell
python -m pytest tests/test_login.py -v --browser firefox
python -m pytest tests/test_products.py -v --browser firefox
python -m pytest tests/test_sorting.py -v --browser firefox
python -m pytest tests/test_cart.py -v --browser firefox
```

## Generate HTML Reports

### Generate a module report

Example — Login:

```powershell
python -m pytest tests/test_login.py -v --html=reports/login-report.html --self-contained-html
```

### Generate a cross-browser report

```powershell
python -m pytest tests/ -v --browser chromium --browser firefox --browser webkit --html=reports/cross-browser-report.html --self-contained-html
```

### Open a report

```powershell
Invoke-Item ".\reports\login-report.html"
```

Replace the report filename with the report you want to open.

## Failure Screenshots

The shared failure hook in `conftest.py` automatically captures a screenshot when a test fails during its call phase and a usable Playwright page fixture (`page` or `app_page`) is available.

Screenshots are saved in:

```text
screenshots/
```

Example screenshot filename:

```text
test_TC002_password_visibility_firefox__failure.png
```

Password input fields are masked during screenshot capture. The screenshot can also be attached to the pytest HTML report.

**Important:** `pytest-html` may warn that a self-contained report still references an external screenshot resource. Keep the corresponding `screenshots/` folder alongside the HTML report when sharing the report so screenshot links can resolve.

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

**Total designed manual test cases: 28**

The manual test-case workbook remains the detailed source of truth for test steps, test data, expected results, actual results, and recorded manual status.

## QA Execution Summary

### Latest recorded full cross-browser execution

The recorded full run executed 87 test instances across Chromium, Firefox, and WebKit.

| Browser | Passed | Failed | Errors |
|---|---:|---:|---:|
| Chromium | 28 | 1 | 0 |
| Firefox | 20 | 1 | 8 |
| WebKit | 26 | 3 | 0 |
| **Total** | **74** | **5** | **8** |

### Subsequent isolated Firefox execution

After the full cross-browser run, these Firefox module runs were completed:

| Module | Passed | Failed | Errors |
|---|---:|---:|---:|
| Login | 6 | 1 | 0 |
| Products | 1 | 0 | 0 |
| Sorting | 3 | 0 | 0 |
| **Total verified so far** | **10** | **1** | **0** |

The Login failure is TC-002, described below. These isolated runs show that Firefox can execute these modules individually; they do not yet confirm that the complete Firefox suite is stable. Other modules still require isolated verification.

## Bug Tracking and Investigation

| Test Case | Browser(s) / Module | Observation | Current assessment |
|---|---|---|---|
| TC-002 | Chromium, Firefox, WebKit — Login | Expected `Show password` button is not present on the login page. | Reproduced consistently across all three browsers; confirm expected requirement against the test-case specification. |
| TC-021 | WebKit — Checkout | Test expected two `.cart_item` elements after the Continue action but found zero. | Investigate locator and page/state transition before classifying as an application defect. |
| TC-026 | WebKit — Dynamic Catalog | Initial product image locator returned zero images before the lazy-load assertion. | Investigate selector, DOM/alt text, and image-loading timing. |
| Firefox setup errors | Firefox — Full-suite run | Eight tests reported `BrowserContext.new_page: Target crashed`. | Browser/automation setup errors; not confirmed application defects. |

### TC-002 — Password Visibility

The automated test looks for a visible button named `Show password`. The control was not found in the page's accessibility snapshot in Chromium, Firefox, or WebKit. The test therefore fails consistently across the three browsers.

### Firefox Full-Suite Errors

The eight `Target crashed` errors occurred while creating browser pages during the full cross-browser run. Subsequent isolated Firefox login, products, and sorting executions ran without setup errors. Continue testing the remaining modules individually and investigate full-suite browser/process stability.

**QA classification note:** Do not report browser setup errors or automation locator problems as confirmed application bugs without further reproduction and investigation.

## Testing Approach

The project uses structured test cases and automated assertions to verify application behavior.

Key activities include:

- Functional testing
- Positive and negative testing
- UI validation
- Navigation testing
- Cart and checkout workflow testing
- Dynamic content and loading behavior
- Cross-browser testing
- Regression-oriented test execution
- Failure screenshot and HTML report evidence

## GitHub Repository

**Repository:** https://github.com/Khalilali165/SauceDemo-Automation

**Branch:** `main`

Check repository status:

```powershell
git status
```

Stage and commit the README update:

```powershell
git add README.md
git commit -m "Update README with cross-browser testing and screenshot documentation"
```

Push to GitHub:

```powershell
git push origin main
```

Review `git status` before committing. Do not commit `.env`, `.venv/`, or generated reports/screenshots unless you intentionally want to publish those artifacts.

## Author

**Khalil Ali**

QA Engineer | Software Testing | Playwright Automation | Python | Pytest

## Disclaimer

This project is intended for learning, practice, and demonstration of software testing and browser automation skills. Testing was performed against the SauceDemo demonstration application.
