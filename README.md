# DevTrack API

A minimalistic backend API for tracking engineering issues, built with Django. This project bypasses the standard Django ORM and uses an Object-Oriented design with data persisted in simple JSON files.

## Project Setup

1. **Prerequisites**
   Ensure you have Python 3 installed.
   
2. **Environment Setup**
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install django
   ```

4. **Run the Server**
   ```bash
   cd devtrack
   python manage.py runserver
   ```
   The API will be available at `http://127.0.0.1:8000/api/`.

## Endpoints

### Reporters

- **POST /api/reporters/**
  Create a new reporter.
  *Payload:* `{"id": 1, "name": "Jane Doe", "email": "jane@example.com", "team": "backend"}`

- **GET /api/reporters/**
  Get a list of all reporters.

- **GET /api/reporters/?id=1**
  Get a single reporter by their ID.

### Issues

- **POST /api/issues/**
  Create a new issue.
  *Payload:* `{"id": 1, "title": "Bug", "description": "Desc", "status": "open", "priority": "critical", "reporter_id": 1}`

- **GET /api/issues/**
  Get a list of all issues.

- **GET /api/issues/?id=1**
  Get a single issue by its ID.

- **GET /api/issues/?status=open**
  Get all issues filtered by status.

## Design Decision

**Using Abstract Base Classes (ABC)**
We used `abc.ABC` and `@abstractmethod` for the `BaseEntity` class. This enforces that any child entity (like `Reporter` or `Issue`) *must* implement the `validate()` method. This object-oriented approach guarantees our core data entities are always responsible for validating their own state before they are persisted, decoupled entirely from the web layer or standard Django Models. 

## Testing in Postman

*(Add your screenshots here for the final submission)*

### Test 1

**Example Successful Request (201 Created Reporter)**
![Success Screenshot](test1/201_code_screenshot.png)

**Example Successful Request (201 Created Issue)**
![Success Issue Screenshot](test1/201_issuecreated_screenshot.png)

**Example Failed Request (400 Bad Request)**
![Failure Screenshot](test1/400_failedrequest_screenshot.png)

### Test 2

**Example Successful Request (201 Created Reporter)**
![Success Screenshot](test2/201_test2_screenshot.png)

**Example Successful Request (201 Created Issue with priority and status)**
![201 Created issue with priority and status](test2/201_test2_issue_screenshot.png)

**Example Failed Request (400 Bad Request)**
![Failure Screenshot](test2/400_test2_error_screenshot.png)