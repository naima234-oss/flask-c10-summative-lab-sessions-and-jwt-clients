# Flask Sessions and JWT Clients

A Flask authentication project demonstrating session-based authentication, JSON Web Tokens (JWT), and communication between backend APIs and client applications.

## Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Backend API](#backend-api)
- [Authentication](#authentication)
- [Running the Clients](#running-the-clients)
- [Testing](#testing)
- [Security Considerations](#security-considerations)
- [Author](#author)

## Project Overview

This project explores authentication and authorization in a Flask application. It contains a backend server, a client demonstrating session-based authentication, and a client demonstrating JWT-based authentication.

The backend provides user registration and login, session management, and protected note-management endpoints. Authenticated users can create, retrieve, update, and delete notes while access to individual notes is restricted to their owners.

The project demonstrates how authentication, authorization, request handling, database persistence, and API responses work together in a web application.

## Features

- User registration and login.
- Password hashing for secure credential storage.
- Session-based authentication using Flask sessions.
- Session status verification and logout.
- Protected API endpoints.
- Create, read, update, and delete operations for notes.
- User-specific note ownership and access control.
- JSON request and response handling.
- Pagination support for listing notes.
- Data validation and structured API responses.
- Separate client directories for session-based and JWT-based authentication demonstrations.
- Database management and automated testing support.

## Technology Stack

- **Python** — application programming language.
- **Flask** — web application framework.
- **Flask-SQLAlchemy** — database ORM.
- **SQLAlchemy** — relational database interaction.
- **Flask-Migrate** — database migration management.
- **Marshmallow** — data serialization and validation.
- **Flask-Bcrypt** — password hashing.
- **Flask-RESTful** — REST API development.
- **pytest** — automated testing.
- **SQLite** — suitable for local development when configured by the application.
- **JSON** — API request and response format.

## Project Structure

```text
flask-c10-summative-lab-sessions-and-jwt-clients/
├── README.md
├── server/
│   ├── README.md
│   ├── app.py
│   ├── config.py
│   ├── extensions.py
│   ├── seed.py
│   ├── models/
│   │   ├── user.py
│   │   └── note.py
│   ├── routes/
│   │   ├── auth_routes.py
│   │   └── note_routes.py
│   ├── schemas/
│   │   └── note_schema.py
│   ├── migrations/
│   └── tests/
├── client-with-sessions/
└── client-with-jwt/
```

The structure above highlights the known backend components. Existing dependency files, migration files, tests, and client files should be retained as they exist in the repository.

## Getting Started

### Prerequisites

Install the following before running the application:

- Python 3.
- pip.
- Git.
- A terminal or command-line interface.
- Node.js and npm if the client applications require them.

### 1. Clone the repository

```bash
git clone https://github.com/naima234-oss/flask-c10-summative-lab-sessions-and-jwt-clients.git
cd flask-c10-summative-lab-sessions-and-jwt-clients
```

### 2. Set up the backend

```bash
cd server
python3 -m venv venv
source venv/bin/activate
```

Install dependencies using the dependency file included in the server directory, if available:

```bash
pip install -r requirements.txt
```

If the project uses Pipenv instead, activate its environment and install dependencies according to the existing `Pipfile` and `Pipfile.lock`.

### 3. Configure the application

Review `config.py` and the application's environment-variable requirements before starting the server.

Configure the database connection and Flask secret key as required. Keep secret values outside version control.

### 4. Initialize the database

Use the existing migrations and database initialization instructions for the project. If Flask-Migrate is configured, database migrations can be applied with the project's configured Flask application:

```bash
flask db upgrade
```

Run this command only after setting the correct Flask application entry point and confirming that migrations are configured.

### 5. Start the backend

The backend is intended to run on port `5555` for the session-based client.

From the server directory, activate the appropriate environment and start the application using its configured entry point. For example, if `app.py` supports direct execution:

```bash
python app.py
```

Otherwise, use the Flask CLI command configured by the project.

## Backend API

The backend exposes authentication endpoints and protected note-management endpoints.

Base URL for local development:

```text
http://127.0.0.1:5555
```

### Authentication endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/signup` | Register a user |
| POST | `/login` | Authenticate a user |
| GET | `/check_session` | Check the current session |
| DELETE | `/logout` | End the current session |

### Notes endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/notes` | List notes, with pagination support |
| POST | `/notes` | Create a note |
| GET | `/notes/<note_id>` | Retrieve a specific note |
| PATCH | `/notes/<note_id>` | Update a note |
| DELETE | `/notes/<note_id>` | Delete a note |

The notes endpoints require authentication. Users should only be able to access or modify notes they own.

### Example requests

Register a user:

```bash
curl -i -X POST http://127.0.0.1:5555/signup \
  -H "Content-Type: application/json" \
  -d '{"username":"demo_user","password":"change-this-password"}'
```

Log in and save the session cookie:

```bash
curl -i -c cookies.txt \
  -X POST http://127.0.0.1:5555/login \
  -H "Content-Type: application/json" \
  -d '{"username":"demo_user","password":"change-this-password"}'
```

Check the current session:

```bash
curl -i -b cookies.txt \
  http://127.0.0.1:5555/check_session
```

Retrieve notes using the authenticated session:

```bash
curl -i -b cookies.txt \
  "http://127.0.0.1:5555/notes"
```

Create a note:

```bash
curl -i -b cookies.txt \
  -X POST http://127.0.0.1:5555/notes \
  -H "Content-Type: application/json" \
  -d '{"title":"My first note","content":"Learning Flask authentication."}'
```

Log out:

```bash
curl -i -b cookies.txt \
  -X DELETE http://127.0.0.1:5555/logout
```

These examples assume the server accepts the illustrated JSON field names. Check the route implementations for any additional required fields or differences in response formats.

## Authentication

### Session-based authentication

The session-based flow uses the Flask session to maintain a user's authenticated state across requests.

1. A user registers an account.
2. The user submits credentials to the login endpoint.
3. After successful authentication, the server establishes an authenticated session.
4. The client sends the session cookie with subsequent requests.
5. Protected routes verify the session before allowing access to resources.
6. Logging out clears the authenticated session.

The backend associates authenticated requests with the user's ID stored in the session.

### JWT authentication

JSON Web Tokens provide a token-based approach to authentication. A client typically sends a valid token with requests to protected resources, and the server verifies the token before granting access.

The `client-with-jwt/` directory provides a separate JWT client demonstration. Its exact token format, endpoints, and compatibility with the backend depend on the implementation in the client and server directories.

## Running the Clients

The repository includes two client directories:

- **Session client:** `client-with-sessions/` demonstrates session-based authentication and cookie handling.
- **JWT client:** `client-with-jwt/` demonstrates a JWT-oriented client workflow.

Consult each directory's existing setup files to identify its framework, install its dependencies, configure the API base URL, and start the client. Run the backend before making client requests.

## Testing

The server includes a test directory for verifying application behavior.

Activate the appropriate Python environment, install the test dependencies, and run:

```bash
pytest
```

Run the command from the directory containing the configured test suite. If the project requires a specific test configuration, use the instructions in `server/README.md`.

Important behaviors to test include:

- Successful user registration and login.
- Rejection of invalid credentials.
- Session persistence and logout.
- Rejection of unauthenticated requests to protected endpoints.
- Creating, listing, retrieving, updating, and deleting notes.
- Preventing one user from accessing another user's notes.
- Validation of invalid request data.
- Pagination of note listings.

## Security Considerations

- Store password hashes rather than plaintext passwords.
- Keep Flask secret keys and other credentials out of source control.
- Validate and serialize incoming request data.
- Enforce authorization checks on every protected resource.
- Use HTTPS in production.
- Configure session cookies with appropriate `HttpOnly`, `Secure`, and `SameSite` settings for the deployment environment.
- Do not expose sensitive authentication information in API responses.
- Do not commit local cookie files, database files containing sensitive information, or environment files with secrets.

## Author

Naima Mohamed


