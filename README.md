# SQA_ASSESSMENT-1

This is my Software Quality Assurance (SQA) assessment. The task was to write **10 manual test cases** for a website and automate some of them using **Python, Pytest, and Playwright**. Currently, I have automated **2 test cases**. The remaining will be automated gradually.

The project folder is `SQA_ASSESSMENT_1` and contains:

- `conftest.py` – Setup file for Playwright and Pytest. It defines a fixture called `page` that opens the browser and navigates to the website `https://www.saucedemo.com/`.
- `test_automation.py` – Contains automated test cases. Currently, 2 manual test cases are automated. It uses the page fixture from conftest.py and the login function from login_page.py. The remaining test cases will be automated gradually.

- `Test/login_page.py` – Contains a reusable login function:

```python
def login(page, username, password):
    page.locator("#user-name").fill(username)
    page.locator("#password").fill(password)
    page.locator("#login-button").click()



