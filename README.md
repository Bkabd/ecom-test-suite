        # Automated E-Commerce Testing Suite

        Resume-ready automated testing project demonstrating UI + API tests.

        ## What this project contains
        - UI tests for login, product details, add/remove cart (Selenium + pytest)
        - API tests for product endpoints (requests + pytest)
        - Simple `conftest.py` providing a shared Chrome `webdriver` fixture
        - Optional GitHub Actions CI for running tests

        ## Tech
        - Python 3.8+
- pytest
- Selenium
- requests
- webdriver-manager (auto-downloads chromedriver)

## Setup (local)
1. Clone the repo
```bash
git clone <your-repo-url>
cd ecom-test-suite
```
2. Create a venv (recommended)
```bash
python -m venv venv
source venv/bin/activate   # linux/mac
venv\\Scripts\\activate     # windows
```
3. Install dependencies
```bash
pip install -r requirements.txt
```
4. Run tests
```bash
pytest -v
```

## Notes
- The UI tests use `webdriver-manager` which automatically downloads the correct ChromeDriver.
- If running headless (CI), add `opts.add_argument('--headless')` in `conftest.py` and ensure a virtual framebuffer is available.

## Typical test cases included
- Valid & invalid login
- Add & remove from cart
- Product detail navigation
- API: fetch all products, fetch single product

## How to extend
- Add data-driven tests with `pytest.mark.parametrize`
- Add reporting with `pytest-html` or `Allure`
- Add page object model (POM) to improve maintainability
