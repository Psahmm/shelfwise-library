# ShelfWise: Library Management System

ShelfWise is a web-based Library Management System developed using **Flask (Python)** and **PostgreSQL**. It helps manage library books, registered members, and borrowing transactions through a centralized web application.

The system runs as a multi-container application using **Docker and Docker Compose**. It also implements the **Repository Pattern** with a Service Layer to organize database operations and business logic.

## Project Overview

| Component | Description |
|---|---|
| Application | ShelfWise Library Management System |
| Backend | Python and Flask |
| Database | PostgreSQL 16 |
| Frontend | HTML, CSS, and Jinja2 |
| Design Pattern | Repository Pattern |
| Architecture | Controller, Service, and Repository layers |
| Containerization | Docker and Docker Compose |
| Web Server | Gunicorn |
| Services | `web` and `db` |
| Application URL | [http://localhost:8000](http://localhost:8000) |

**Group Members:**

- Psahmm Gabriel Jonio
- James Roland Salar
- Jesriel T. Valeroso

---

## 1. Features

### Dashboard

The Dashboard provides an overview of library records and activities.

- **Total Books** – Displays the total number of registered books.
- **Total Members** – Displays the number of registered library members.
- **Active Loans** – Shows the number of books currently borrowed and not yet returned.
- **Overdue Books** – Displays loans that have passed their due dates.
- **Recently Added Books** – Shows the latest books added to the system.
- **Low Stock Books** – Displays books with one to five available copies.
- **Out of Stock Books** – Displays books with zero available copies.
- **Most Borrowed Books** – Shows books with the highest borrowing activity.
- **Most Active Members** – Ranks members according to their total borrowing activity.
- **Recent Transactions** – Displays the latest borrowing transactions.

### Books Management

- Add new book records.
- View the list of registered books.
- Search for books.
- Edit existing book information.
- Delete book records with a confirmation dialog.
- Monitor available and total copies.
- Identify books that are low in stock or out of stock.
- Proceed directly to borrowing an available book.

### Members Management

- Register new library members.
- View registered member information.
- Search for members.
- Edit existing member details.
- Delete member records with a confirmation dialog.
- Manage student and faculty member information.

### Loans Management

- Borrow available books.
- Select registered members for borrowing transactions.
- Set borrowing and due dates.
- Record book returns.
- Automatically update available book copies after borrowing and returning.
- Monitor loan records and their current statuses.

The Loans page includes the following filters:

| Filter | Description |
|---|---|
| All | Displays all loan records. |
| Not Yet Due | Displays active loans with due dates more than three days away. |
| Due Soon | Displays active loans due within the next one to three days. |
| Due Today | Displays active loans that must be returned on the current date. |
| Overdue | Displays active loans that have passed their due dates. |
| Completed | Displays loans that have already been returned. |

---

## 2. Prerequisites

Before running the application, make sure the following tools are installed:

| Tool | Version | Verification Command |
|---|---|---|
| Docker Desktop or Docker Engine | 24 or newer | `docker --version` |
| Docker Compose | 2.20 or newer | `docker compose version` |
| Git | Any recent version | `git --version` |

**For Windows users:** Open Docker Desktop and wait until the Docker Engine is running before executing the commands below.

---

## 3. Quick Start

### Step 1. Open the Project Folder

Open PowerShell or a terminal and navigate to the project directory.

For example, on Windows:

```powershell
cd C:\Users\Laline\Downloads\shelfwise-library
```

If the project is stored in another location, navigate to that folder instead.

### Step 2. Configure Environment Variables

Create an environment file from the provided template.

**Windows PowerShell:**

```powershell
copy .env.example .env
```

**Linux/macOS:**

```bash
cp .env.example .env
```

Open the `.env` file and configure the required database credentials and application settings.

### Step 3. Build and Start the Application

```bash
docker compose up --build -d
```

This command builds the web application image and starts the web and database services in the background.

### Step 4. Check Container Status

```bash
docker compose ps
```

Make sure both services are running. The database service should report a healthy status.

### Step 5. Access the Application

Open the following address in your browser:

[**http://localhost:8000**](http://localhost:8000)

To check the application's health endpoint, visit:

[**http://localhost:8000/health**](http://localhost:8000/health)

---

## 4. Project Structure

```text
shelfwise-library/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── db.py
│   │
│   ├── models/
│   │   └── __init__.py
│   │
│   ├── repositories/
│   │   ├── base_repository.py
│   │   ├── postgres_repositories.py
│   │   └── memory_repositories.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── library_service.py
│   │
│   ├── controllers/
│   │
│   ├── templates/
│   │
│   └── static/
│       └── style.css
│
├── db/
│   └── init.sql
│
├── tests/
│   └── test_library_service.py
│
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .env.example
├── .dockerignore
├── .gitignore
├── README.md
└── wsgi.py
```

### Important Directories and Files

| File/Directory | Purpose |
|---|---|
| `app/__init__.py` | Initializes the Flask application and registers controllers. |
| `app/config.py` | Handles application configuration and environment variables. |
| `app/db.py` | Provides database connection functionality. |
| `app/models/` | Contains the application's data models. |
| `app/repositories/` | Contains the repository implementations for data access. |
| `app/repositories/base_repository.py` | Defines the common repository operations. |
| `app/repositories/postgres_repositories.py` | Handles PostgreSQL database operations. |
| `app/repositories/memory_repositories.py` | Provides in-memory repository implementations for testing. |
| `app/services/` | Contains the service layer and business logic. |
| `app/controllers/` | Handles application routes and user requests. |
| `app/templates/` | Contains the HTML templates rendered by Flask. |
| `app/static/style.css` | Contains the application's styling and layout. |
| `db/init.sql` | Defines the database schema and initial sample records. |
| `tests/` | Contains unit tests for the library service. |
| `Dockerfile` | Defines how the web application image is built. |
| `compose.yaml` | Defines and manages the application containers and services. |
| `wsgi.py` | Provides the entry point for Gunicorn. |

---

## 5. Repository Pattern Implementation

ShelfWise implements the Repository Pattern to separate database operations from the application's business logic.

The application follows this general flow:

```text
       User
        |
        v
    Controller
        |
        v
     Service
        |
        v
    Repository
        |
        v
     Database
```

### A. Base Repository

**File:** `app/repositories/base_repository.py`

Defines the common operations that repository implementations can use.

Examples include:

- `get_all()` – retrieves all records.
- `get_by_id()` – retrieves a specific record.
- `add()` – adds a new record.
- `update()` – updates an existing record.
- `delete()` – deletes a record.

### B. PostgreSQL Repositories

**File:** `app/repositories/postgres_repositories.py`

Contains the repository implementations responsible for interacting with the PostgreSQL database.

It handles database operations for books, members, and loans.

### C. In-Memory Repositories

**File:** `app/repositories/memory_repositories.py`

Provides in-memory implementations of repository operations.

These are useful for testing the service layer without requiring an actual PostgreSQL database.

### D. Service Layer

**File:** `app/services/library_service.py`

Contains the business logic of ShelfWise.

It manages operations such as:

- Book management.
- Member registration and management.
- Borrowing and returning books.
- Loan status monitoring.
- Dashboard statistics and information.

### E. Dependency Injection

**File:** `app/services/__init__.py`

Connects the service layer with the appropriate repository implementations.

This helps keep the service independent of the specific database implementation.

---

## 6. Docker Architecture

ShelfWise uses Docker Compose to run the web application and PostgreSQL database in separate containers.

```text
                   WEB BROWSER
                        |
                        |
                 localhost:8000
                        |
                        v
              +-------------------+
              |   WEB CONTAINER   |
              |                   |
              | Flask Application |
              |      Gunicorn     |
              |                   |
              |   Internal Port   |
              |       5000        |
              +-------------------+
                        |
                        |
                 Docker Network
                    library_net
                        |
                        v
              +-------------------+
              | DATABASE CONTAINER|
              |                   |
              |    PostgreSQL 16  |
              |                   |
              |   Internal Port   |
              |       5432        |
              +-------------------+
                        |
                        |
                   pgdata
                Named Volume
                        |
                        v
                Persistent Data
```

### Docker Configuration

| Requirement | Implementation |
|---|---|
| Dockerfile | Uses a Python base image, installs dependencies, copies application files, and runs Gunicorn. |
| Web Service | Runs the Flask application inside a container. |
| Database Service | Runs PostgreSQL 16 inside a separate container. |
| Port Mapping | Maps host port `8000` to container port `5000`. |
| Environment Variables | Stores application and database configuration in `.env`. |
| Named Volume | Stores PostgreSQL data persistently. |
| Network | Allows the web and database containers to communicate using the service hostname `db`. |
| Health Check | Uses PostgreSQL readiness checks to monitor database availability. |
| Initialization Script | Uses `db/init.sql` to create the initial database structure and sample records. |

**Important:** The database initialization script runs only when PostgreSQL initializes an empty data directory. Restarting the containers does not automatically rerun `db/init.sql`.

---

## 7. Docker Command Reference

### Check Versions

```bash
docker --version
docker compose version
```

### Build and Start the Application

```bash
docker compose up --build -d
```

### Check Running Containers

```bash
docker compose ps
```

### View Logs

```bash
docker compose logs
```

View only the web application logs:

```bash
docker compose logs web
```

Follow the web logs continuously:

```bash
docker compose logs -f web
```

Press `Ctrl + C` to stop following the logs.

### Restart the Services

```bash
docker compose restart
```

### Stop and Remove Containers

```bash
docker compose down
```

This stops and removes the containers and network but keeps the named database volume.

### Rebuild After Source Code Changes

```bash
docker compose up --build -d
```

Use this command after modifying application files that are included in the Docker image, such as Python files, templates, or CSS.

### Access the Database Container

```bash
docker compose exec db sh
```

To execute a PostgreSQL query directly:

```bash
docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -c "SELECT title, available_copies FROM books;"'
```

### List Docker Volumes

```bash
docker volume ls
```

### Inspect the Database Volume

```bash
docker volume inspect shelfwise_pgdata
```

The actual volume name may include the Docker Compose project name.

---

## 8. Database Persistence

ShelfWise uses a Docker named volume to preserve PostgreSQL data.

This means that book records, member information, and loan transactions remain stored even when containers are stopped, restarted, or recreated.

### Testing Database Persistence

1. Start the application:

   ```bash
   docker compose up -d
   ```

2. Open ShelfWise in the browser:

   `http://localhost:8000`

3. Check the existing book, member, and loan records.

4. Restart the containers:

   ```bash
   docker compose restart
   ```

5. Wait for the services to become available.

6. Refresh the browser.

7. Verify that the previously saved records are still available.

This demonstrates that PostgreSQL data is stored in a persistent Docker volume rather than only inside the database container.

**Important:** Avoid running `docker compose down -v` unless you intentionally want to delete the database volume and its stored records.

---

## 9. Running Unit Tests

ShelfWise includes unit tests that use in-memory repositories.

These tests allow the service layer to be tested without depending on the PostgreSQL database.

To run the tests inside the web container:

```bash
docker compose exec web python -m pytest -v
```

The command executes the test suite and displays the results.

---

## 10. Troubleshooting

| Problem | Possible Solution |
|---|---|
| Docker command is not recognized. | Make sure Docker Desktop is installed and running. |
| Cannot connect to the Docker daemon. | Open Docker Desktop and wait until the engine is running. |
| Port 8000 is already in use. | Check for another application using the port or change the host port configuration in `.env` and `compose.yaml` as required. |
| Database is not healthy. | Run `docker compose ps` and check the database logs using `docker compose logs db`. |
| Application cannot connect to PostgreSQL. | Check the database service status and verify the environment variables used by the web service. |
| Changes to Python, HTML, or CSS files are not appearing. | Rebuild the application using `docker compose up --build -d`. |
| Initial sample records are missing. | Check the database initialization script and whether the database volume was already initialized. |
| Database records disappear after a fresh setup. | Check whether the named volume was removed or recreated. |

**Database note:** Changes to PostgreSQL initialization environment variables generally do not recreate an existing database user or database when the data directory already contains an initialized database. Avoid deleting the database volume just to troubleshoot configuration changes.

---

## 11. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| Flask 3.1 | Web application framework |
| Gunicorn | WSGI application server |
| PostgreSQL 16 | Relational database management system |
| psycopg2 | PostgreSQL database adapter for Python |
| HTML | Web page structure |
| CSS | Application styling |
| Jinja2 | HTML templating |
| pytest | Unit testing |
| Docker | Application containerization |
| Docker Compose | Multi-container application management |

---

## 12. Project Conclusion

ShelfWise demonstrates the development of a web-based Library Management System using Flask and PostgreSQL.

By implementing the Repository Pattern and Service Layer, the application separates database operations from business logic, making the code more organized and maintainable.

Docker and Docker Compose provide a consistent environment for running the web application and database in separate containers, while Docker volumes help preserve stored records.

Overall, ShelfWise provides a centralized way to manage library books, members, inventory, and borrowing transactions.