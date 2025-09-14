# Markdown Note-Taking API Service
 
A backend service that allows users to create, manage, audit, summarize, and backup Markdown notes. Built with **FastAPI** and **PostgreSQL**, the service integrates third-party tools like **LanguageTool** for grammar checks, **Dropbox** for backups, **Groq** for summarization, and **Mailtrap** for email testing.
 
---
 
## Project Structure
 
The project follows a modular, layered architecture to separate concerns and ensure maintainability:

```
src/
├── common/             # Shared utilities and helper modules used across the app
│  ├── db/              # Database connection and session management (SQLAlchemy)
│  ├── exceptions/      # Custom exception classes (e.g., ServiceCustomException)
│  └── utils/           # General utilities
│     ├── email.py      # Email sending utility using SMTP (EmailSender)
│     └── logger.py     # JSON-formatted logger setup with structured logging
├── services/           # Core business logic (e.g., note creation, Dropbox upload, grammar audit)
├── repositories/       # Data access layer interacting with the database
├── models/             # SQLAlchemy ORM models (User, Note, Folder, etc.)
├── schemas/            # Pydantic schemas for request/response validation
├── middleware/         # Custom error handling middleware
├── config/             # Centralized configuration for the app:
│  ├── definitions.py   # Static project constants (paths, service name, schema)
│  └── settings.py      # Environment-dependent settings loaded from .env (e.g., server, database, auth)
├── routers/            # FastAPI route modules organized by feature
├── enums/              # Enum definitions (e.g., user roles)
├── main.py             # Entrypoint for dev/prod server
├── endpoints.py        # FastAPI app initialization and router registration
└── .env                # Environment variables (DB URL, tokens, external api keys)
```
 
### Directory Breakdown
- **`services/`**: Coordinates actions like storing notes, grammar checks, and sending backups.
- **`models/`**: Define DB schema via SQLAlchemy. Includes `Note`, `NoteRevision`, `User`, `GrammarIssue`, `Summary`, etc.
- **`schemas/`**: Pydantic validation models for API I/O.
- **`routers/`**: FastAPI route modules. Each router maps to one domain area.
- **`middleware/`**: Implements request logging and exception handling.
- **`config/`**: Handles database setup and app settings using `pydantic-settings`.
- **`enums/`**: Defines `UserRole` enum.
 
---
 
## Key Components

- **FastAPI** – Web framework for API endpoints.  
- **SQLAlchemy** – ORM for modeling and database interactions.  
- **Alembic** – Database migrations.  
- **Pydantic** – Request/response validation and data serialization.  
- **LanguageTool API** – External grammar and spelling checks.  
- **Dropbox API** – Backup user notes.  
- **Groq API** – Summarization using LLaMA 3.3.  
- **Mailtrap** – Captures outgoing emails in development for testing account reactivation.  
- **Markdown** – Converts notes to plain text.  
- **JWT Authentication** – Secures endpoints using access and refresh tokens.

---
 
## Features

1. **User Authentication & Account Management**
   - JWT login with role support (admin, manager, user).  
   - Account registration, password change, deactivate/reactivate.
   - **Account Reactivation**: Users can request reactivation via email; background tasks send reactivation links using Mailtrap for testing.

2. **Notes**
   - CRUD operations (create, read, update, soft-delete).  
   - Revision history per note, with restore support.  
   - Organize notes by folders and tags.  

3. **Grammar Check**
   - Manual grammar audit for notes.  
   - Stores detected issues and suggested corrections.  

4. **Summarization**
   - Generate summaries for notes via Groq API.  

5. **Backups**
   - Dropbox integration for saving user notes.  

6. **Plain Text Delivery**
   - Fetch notes or folder contents as plain text.  

---

## How It Works

1. **User Authentication**: JWT-based login system with access and refresh tokens, supporting roles (`admin`, `user`) and account reactivation via email links.

2. **Create Note**:
   - Stores note in the database and creates a new version.

3. **Fetch Notes**:
   - Retrieve a list of all notes owned by the user.
   - Retrieve a list of all notes owned by the user organized by folder.
   - Retrieve a single note as **plain text**: `GET /plain/notes/{note_id}`.
   - Retrieve all notes in a folder as **plain text**: `GET /plain/folder/{folder_id}`.

4. **Summarization**:
   - Sends note content to Groq API (LLaMA) to generate a concise summary.

5. **Revisions**:
   - Each note version is tracked; users can fetch and review past revisions.

6. **Tags and Folders**:
   - Notes can be organized into folders and tagged for easier categorization.
 
---
 
## Setup and Running
 
### Prerequisites
- Python 3.10+
- PostgreSQL
 
### Steps
1. **Clone the Repository**
   ```bash
   git clone <repo-url>
   ```
 
2. **Set Up Environment**
   - Create `.env` file:
     ```env
     SERVER_HOST=127.0.0.1
     SERVER_PORT=8000
     DATABASE_URL=postgresql+psycopg2://<user>:<password>@localhost:5432/<db>
     ```
 
3. **Run PostgreSQL (Example)**
   ```bash
   docker run -d -p 5432:5432 -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=password -e POSTGRES_DB=Markdown_Note postgres:13
   ```
 
4. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```
 
5. **Apply Alembic Migrations**
   ```bash
   alembic upgrade head
   ```
 
6. **Run the Server**
   ```bash
   python -m src.main
   ```
 
7. **Swagger UI**
   ```
   http://localhost:8000/app/docs
   ```
 
---
 
## Alembic Usage
 
Initialize migrations:
```bash
alembic init alembic
```
 
Generate migration:
```bash
alembic revision --autogenerate -m "Initial"
```
 
Apply migration:
```bash
alembic upgrade head
```
 
Rollback:
```bash
alembic downgrade -1
```
 
---
 
## Design Patterns Used
- **Layered Architecture**: Separation between routes, services, and models.
- **Dependency Injection**: FastAPI `Depends()` for services, auth, DB session.
- **Exception Middleware**: Unified error handling with custom exceptions.
 
---
 
## Code Quality
 
**Black Formatter**:
```bash
black .
```
 
**Pylint**:
```bash
pylint src/
```
 
---
 
 