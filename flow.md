# API Test Automation Framework - Flow Documentation

## 1. Architecture Flow

```mermaid
flowchart TD
    A[Test Suite] --> B[Pytest Framework]
    B --> C[Conftest Setup]
    C --> D[Helper Modules]
    D --> E[API Client]
    E --> F[API Endpoints]
    F --> G[Response Handler]
    G --> H[Verification & Assertions]
    H --> I[Test Reports]
    I --> J[HTML Reports]
```

**Overview:** The framework uses Pytest as the test engine with fixtures configured in `conftest.py`. Tests leverage helper modules to construct requests, manage payloads, and verify responses from the target API.

---

## 2. Module Flow

```mermaid
flowchart LR
    A[Test Files] --> B[src/helpers]
    B --> B1[common_verifications.py]
    B --> B2[payload_manager.py]
    A --> C[src/utils]
    C --> C1[utils.py]
    A --> D[src/resources]
    D --> D1[sample_test_data.py]
    A --> E[src/constants]
    E --> E1[api_constants.py]
    B1 --> F[Assertions]
    B2 --> G[Request Payloads]
    C1 --> H[Utility Functions]
    D1 --> I[Test Data]
    E1 --> J[API Configuration]
```

**Module Responsibilities:**
- **helpers**: Common verification methods and payload management
- **utils**: Reusable utility functions and helpers
- **resources**: Test data and fixtures
- **constants**: API endpoints, headers, and configuration values

---

## 3. API Request Flow

```mermaid
flowchart TD
    A[Test Case] --> B{Request Type?}
    B -->|GET| C[Construct GET Request]
    B -->|POST| D[Construct POST Request]
    B -->|PUT| E[Construct PUT Request]
    B -->|DELETE| F[Construct DELETE Request]
    C --> G[Set Headers & Auth]
    D --> G
    E --> G
    F --> G
    G --> H[Send Request]
    H --> I{Response Received?}
    I -->|Yes| J[Parse Response]
    I -->|No| K[Handle Timeout]
    J --> L[Verify Status Code]
    L --> M[Verify Response Body]
    M --> N[Return Result]
```

**Flow:** Tests construct HTTP requests through the API client, set necessary headers and authentication, send the request, and verify the response.

---

## 4. Authentication Flow

```mermaid
flowchart TD
    A[Test Initialization] --> B[Read env.txt]
    B --> C{Auth Required?}
    C -->|Yes| D[Fetch Credentials]
    D --> E[Generate Auth Token/Headers]
    E --> F[Set Authorization Header]
    C -->|No| G[Public Endpoint]
    F --> H[Include in Request]
    G --> H
    H --> I[Send Authenticated Request]
    I --> J{Auth Valid?}
    J -->|Yes| K[Process Request]
    J -->|No| L[Return 401/403 Error]
```

**Details:** Authentication credentials are stored in `env.txt`. The framework reads these during test initialization and includes them in request headers for authenticated endpoints.

---

## 5. Test Data & Database Flow

```mermaid
flowchart TD
    A[Test Execution] --> B[Load Test Data]
    B --> C[sample_test_data.py]
    C --> D{Data Type?}
    D -->|User Data| E[Create Test User]
    D -->|Product Data| F[Create Test Product]
    D -->|Order Data| G[Create Test Order]
    E --> H[API Setup Call]
    F --> H
    G --> H
    H --> I[Execute Test]
    I --> J[Verify Database State]
    J --> K{Data Valid?}
    K -->|Yes| L[Test Passes]
    K -->|No| M[Test Fails]
    L --> N[Cleanup Data]
    M --> N
```

**Data Management:** Test data is defined in `sample_test_data.py` and loaded during test execution. Cleanup occurs after each test to maintain a clean state.

---

## 6. Error Handling Flow

```mermaid
flowchart TD
    A[Request Execution] --> B{Exception Occurs?}
    B -->|No| C[Response Received]
    B -->|Yes| D{Error Type?}
    D -->|Network Error| E[Log Connection Issue]
    D -->|Timeout| F[Log Timeout]
    D -->|Invalid Response| G[Log Parse Error]
    D -->|Assertion Failure| H[Log Assertion Error]
    E --> I[Capture Error Details]
    F --> I
    G --> I
    H --> I
    I --> J[Add to Report]
    J --> K[Mark Test as Failed]
    C --> L[Validate Response]
    L --> M{Validation Passed?}
    M -->|Yes| N[Test Passes]
    M -->|No| O[Log Validation Error]
    O --> J
```

**Error Handling:** The framework captures all exceptions, logs detailed error information, and includes them in test reports for troubleshooting.

---

## 7. Verification & Assertion Flow

```mermaid
flowchart TD
    A[Response Received] --> B[common_verifications.py]
    B --> C{Verification Type?}
    C -->|Status Code| D[Verify HTTP Status]
    C -->|Response Body| E[Verify JSON Structure]
    C -->|Data Values| F[Verify Expected Data]
    C -->|Headers| G[Verify Response Headers]
    D --> H{Verification Passed?}
    E --> H
    F --> H
    G --> H
    H -->|Yes| I[Add Pass to Report]
    H -->|No| J[Add Failure to Report]
    I --> K[Continue Test]
    J --> K
```

**Verification:** The `common_verifications.py` module provides standardized assertion methods to validate status codes, response bodies, data values, and headers.

---

## 8. Test Execution & Reporting Flow

```mermaid
flowchart TD
    A[pytest invoked] --> B[Load conftest.py]
    B --> C[Setup Fixtures]
    C --> D[Discover Tests]
    D --> E[Run Test Suite]
    E --> F{All Tests Complete?}
    F -->|Yes| G[Collect Results]
    G --> H[Generate Report]
    H --> I{Report Format?}
    I -->|HTML| J[Create HTML Report]
    I -->|JSON| K[Create JSON Report]
    I -->|Console| L[Display Console Output]
    J --> M[Save to reports/]
    K --> M
    L --> N[Display in Terminal]
    M --> O[Execution Complete]
```

**Execution:** Pytest discovers and runs all tests, collects results, and generates comprehensive HTML reports in the `reports/` directory.

---

## 9. Deployment & CI/CD Flow

```mermaid
flowchart TD
    A[Code Commit] --> B[CI/CD Pipeline Triggered]
    B --> C[Checkout Code]
    C --> D[Install Dependencies]
    D --> E[Setup Python Environment]
    E --> F[Run pytest]
    F --> G{Tests Pass?}
    G -->|Yes| H[Generate Report]
    G -->|No| I[Notify Developer]
    H --> J[Archive Artifacts]
    J --> K[Mark Build as Success]
    I --> L[Mark Build as Failed]
    K --> M[Deploy Ready]
    L --> N[Block Deployment]
```

**CI/CD:** The framework integrates with continuous integration pipelines to run automated tests on each commit and generate reports for deployment decisions.

---

## Project Structure Summary

```
simple-grocery-store-api/
├── conftest.py              # Pytest configuration & fixtures
├── pytest.ini               # Pytest settings
├── env.txt                  # Environment variables & credentials
├── flow.md                  # This documentation
├── tests/                   # Test files
│   ├── 00_Grocery_test.py
│   ├── 01_Endtoend.py
│   ├── 02_cart_test.py
│   ├── 03_API_client_test.py
│   ├── 04_gr0_test.py
│   └── test_endtoend.py
├── src/
│   ├── constants/           # API endpoints & configuration
│   ├── helpers/             # Common verification & payload logic
│   ├── resources/           # Test data and fixtures
│   └── utils/               # Utility functions
└── reports/                 # Generated HTML reports
```

---

## Quick Start

1. **Setup Environment:**
   ```bash
   python -m venv venv
   source venv/Scripts/activate
   pip install -r requirements.txt
   ```

2. **Configure Credentials:**
   - Update `env.txt` with API endpoint and credentials

3. **Run Tests:**
   ```bash
   pytest tests/ -v --html=reports/report.html
   ```

4. **View Results:**
   - Open generated HTML report in `reports/` directory

---

*Last Updated: May 20, 2026*
