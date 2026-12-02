# SauceDemo Automation Testing

## Overview

This project contains automated test scripts for the SauceDemo website using Selenium WebDriver with Python and Pytest.

Website: https://www.saucedemo.com/

## Test Scenarios

1. Login with valid credentials
2. Add item to cart and complete checkout
3. Verify locked-out user error message

## Tools Used

- Python
- Selenium WebDriver
- Pytest
- Chrome Browser

## Installation

Install dependencies:

pip install -r requirements.txt

## Execute Tests

Run all tests:

pytest -v

## Expected Output

3 passed

## Project Structure

- conftest.py
- test_login.py
- test_checkout.py
- test_locked_user.py
- requirements.txt
- README.md

