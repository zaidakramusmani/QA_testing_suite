# Test Plan - Mini QA Testing Suite

## Scope
Testing login, product search, API functionality, and DB operations for demo applications.

## Test Cases

### Login Page (SauceDemo)
1. **Valid login** → Expect redirect to inventory page.
2. **Invalid login** → Expect error message "Epic sadface".
3. **Empty fields** → Expect validation error.

### API (FakeStore API)
1. **GET products** → Expect status 200, list of products.
2. **POST new product** → Expect status 200/201, product returned.

### Database (SQLite)
1. Insert new user and retrieve → Data must match.
2. Fetch existing user (Alice) → Email must be correct.
