# API Documentation

This document describes the available API endpoints, authentication requirements, request formats, response formats, and error responses.

## 1. Accounts

The `accounts` app handles user authentication, JWT token management, customer profiles, and saved addresses.

### 1.1. Authentication

- **Endpoint:** `/api/auth/`
- **HTTP Method:** `POST`
- **Authentication:** Public (`AllowAny`)

Include your existing sections:

- Request Data Format
- Request Fields
- Response
- Response Fields
- Error Responses
- Testing Instructions (`test` Mock Provider)
- How to delete and unregister the `test` provider cleanly

### 1.2. Refresh Token

- **Endpoint:** `/api/auth/refresh/`
- **HTTP Method:** `POST`
- **Authentication:** Public (`AllowAny`)

Include your existing request, response, field, and error documentation.

### 1.3. Logout All

- **Endpoint:** `/api/auth/logout-all/`
- **HTTP Method:** `POST`
- **Authentication:** Required (`IsAuthenticated`)

Include your existing request and response documentation.

### 1.4. Profile

#### 1.4.1. Get Profile

- **Endpoint:** `/api/account/profile/`
- **HTTP Method:** `GET`
- **Authentication:** Required (`IsAuthenticated`)

Include your existing request, response, and response-field documentation.

#### 1.4.2. Update Profile

- **Endpoint:** `/api/account/profile/`
- **HTTP Method:** `PATCH`
- **Authentication:** Required (`IsAuthenticated`)

Include your existing request fields, supported content types, response, and validation documentation.

### 1.5. Addresses

#### 1.5.1. List Addresses

Keep your existing list-address endpoint documentation.

#### 1.5.2. Create Address

Keep your existing create-address endpoint documentation.

#### 1.5.3. Retrieve Address

Keep your existing retrieve-address endpoint documentation.

#### 1.5.4. Update Address

Keep your existing update-address endpoint documentation.

#### 1.5.5. Delete Address

Keep your existing delete-address endpoint documentation.