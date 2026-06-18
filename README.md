# VeriCore Web Application Automation Testing Framework

A professional, production-ready UI & API test automation framework built using **Python 3.9+**, **PyTest**, **Selenium WebDriver**, and **Playwright**.

---

## Key Features

- **Unified Driver Adapter Pattern**: Write Page Objects once; switch between Selenium and Playwright interchangeably.
- **Cross-Browser Verification**: Direct support for Chrome, Firefox, and Microsoft Edge.
- **Environment-Specific Configuration**: YAML configs for `dev`, `staging`, and `production` with system environment overrides.
- **Parallel execution**: Leveraging `pytest-xdist` to speed up CI/CD runs.
- **Structured Reporting**: Integrates `pytest-html` reports, logs via `loguru`, and dynamic `Allure` report generation.
- **Automatic Failure Recovery**: Re-run flaky tests automatically and capture failure screenshots embedded directly into reports.
- **Mock App Sandbox**: An autouse build-in mock server running locally on port `8085` to test scenarios immediately with zero external dependencies.

---

## Directory Structure

```text
project_root/
├── config/                     # Configuration files
│   ├── config.yaml             # Global framework settings
│   ├── environments/           # Environment profiles (URL, API endpoints)
│   │   ├── dev.yaml
│   │   ├── staging.yaml
│   │   └── production.yaml
│   └── browsers/               # Browser capabilities (resolution, arguments)
│       ├── chrome.yaml
│       ├── firefox.yaml
│       └── edge.yaml
├── core/                       # Framework core layer
│   ├── base/
│   │   ├── base_page.py        # Base POM interactions wrapper
│   │   ├── base_test.py        # Base Test class exposing fixtures
│   │   └── driver_factory.py   # Driver Factory & Adapter implementations
│   ├── elements/               # Custom element components wrapper
│   │   ├── button.py           # Button element interactions
│   │   ├── input.py            # Text fields interactions
│   │   ├── dropdown.py         # Select options wrapper
│   │   └── wait_helpers.py     # Fluent wait utilities
│   └── utils/
│       ├── logger.py           # Loguru custom console/file handler
│       ├── data_loader.py      # JSON, CSV, YAML loader + Faker factory
│       ├── excel_handler.py    # Openpyxl Excel sheet parser
│       ├── api_helper.py       # Requests API wrapper
│       └── email_utils.py      # SMTP alerts and verification checks
├── pages/                      # Page Object Classes
│   ├── login_page.py
│   ├── dashboard_page.py
│   ├── search_page.py
│   ├── profile_page.py
│   └── components/             # Reusable UI layout elements
│       ├── header.py
│       ├── sidebar.py
│       └── footer.py
├── tests/                      # Pytest Test Suites
│   ├── test_login/
│   ├── test_search/
│   ├── test_profile/
│   └── test_dashboard/
├── data/                       # Dynamic fixtures and static test data
│   ├── test_data/
│   └── fixtures/
├── reports/                    # Test report directories (ignored in git)
│   ├── html-reports/
│   ├── allure-results/
│   └── logs/
├── docker/                     # Container files
│   ├── Dockerfile
│   └── docker-compose.yml
├── ci/                         # CI pipeline scripts
│   ├── jenkins/
│   └── github-actions/
├── requirements/               # Project dependencies lists
│   ├── base.txt
│   ├── dev.txt
│   └── prod.txt
├── conftest.py                 # Pytest setup hooks and report builders
├── pytest.ini                  # Pytest runner custom configurations
├── setup.py                    # Setup executable script
└── .env.example                # Local environment template file
```

---

## Local Installation

1. **Clone the Repository**:
   ```bash
   git clone <repo-url>
   cd VeriCore
   ```

2. **Set up a Virtual Environment**:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements/dev.txt
   pip install -e .
   ```

4. **Install Browser Engines (if utilizing Playwright)**:
   ```bash
   playwright install
   ```

5. **Configure Environment Variables**:
   Copy `.env.example` to `.env` and adjust the variables as required.

---

## Running Tests

Tests run against a built-in mock server running on `http://localhost:8085` automatically when invoking `pytest`.

### 1. Simple Run (Default config: Selenium Chrome)
```bash
pytest
```

### 2. Run with Playwright Engine (Chrome)
```bash
pytest --driver-type=playwright --browser=chrome
```

### 3. Run with Specific Environment & Headless mode
```bash
pytest --driver-type=playwright --browser=firefox --env=staging --headless=true
```

### 4. Run tests in parallel (pytest-xdist auto detects CPU cores)
```bash
pytest -n auto
```

### 5. Run specific test suites using Markers
```bash
# Run only Smoke tests
pytest -m smoke

# Run only Login scenarios
pytest -m login
```

---

## Test Reports & Logging

1. **HTML Report**:
   A self-contained HTML report is automatically created after execution at:
   `reports/html-reports/report.html`

2. **Framework Logs**:
   Execution logs are generated in real-time in both console stdout and written to:
   `reports/logs/automation.log`

3. **Allure Reports**:
   To generate and view interactive Allure reports, download and install the Allure command-line tool, then run:
   ```bash
   # Build & Open Allure Report
   allure serve reports/allure-results
   ```

---

## Docker Container Execution

You can run the tests inside an isolated container containing all required browsers.

1. **Build and Run via Docker Compose**:
   ```bash
   docker-compose -f docker/docker-compose.yml up --build
   ```

2. **Check results**:
   HTML reports, screenshots, and logs are automatically mapped and saved to your host `reports/` folder.
