# SauceDemo Test Plan

## Objective
To verify the functionality, usability, and reliability of the SauceDemo e-commerce application.

## Scope

### Login
- Valid login
- Invalid login
- Locked user login
- Empty username/password

### Product Catalog
- Product listing
- Product details
- Product images
- Product sorting

### Cart
- Add item to cart
- Remove item from cart
- Verify cart count

### Checkout
- Complete checkout process
- Validate required fields
- Order confirmation

## Test Environment
- Website: https://www.saucedemo.com
- Browser: Google Chrome
- Automation Tool: Selenium WebDriver
- Framework: Pytest

## Test Data

Username:
- standard_user
- locked_out_user
- problem_user
- performance_glitch_user

Password:
- secret_sauce

## Risks
- Browser compatibility issues
- Slow page loading
- Incorrect product information