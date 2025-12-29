# Django CRUD Project

A simple RESTful CRUD (Create, Read, Update, Delete) application built with Python, Django, and Pytest. This project
provides a complete Book management API with comprehensive test coverage and Docker support.

## Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
    - [Quick Start with Docker](#quick-start-with-docker)
    - [Local Development Setup](#local-development-setup)
- [API Endpoints](#api-endpoints)
- [Running Tests](#running-tests)
- [Code Coverage](#code-coverage)
- [Build and Run](#build-and-run)
- [Configuration](#configuration)
- [Technologies Used](#technologies-used)
- [Example API Usage](#example-api-usage)
- [Validation Rules](#validation-rules)
- [Error Handling](#error-handling)
- [License](#license)
- [Contributing](#contributing)
- [Support](#support)

## Features

- ✅ Full CRUD operations for Book management
- ✅ RESTful API with JSON responses
- ✅ Input validation and error handling
- ✅ Comprehensive unit and integration tests
- ✅ Code coverage reporting (SonarQube compatible)
- ✅ Docker and Docker Compose support
- ✅ SQLite database (easily configurable for PostgreSQL/MySQL)
- ✅ Django ORM with automatic migrations

## Prerequisites

Before you begin, ensure you have the following installed:

### For Docker Setup

- **Docker** 20.10+ or higher
- **Docker Compose** 2.0+ or higher

### For Local Development

- **Python 3.12** or higher
- **pip** (Python package manager)
- **Make** (optional, for using Makefile commands)

Verify your installation:

```bash
# Docker
docker --version
docker-compose --version

# Python
python --version
pip --version
```

## Project Structure

```
django-crud-project/
├── books/
│   ├── __init__.py
│   ├── admin.py              # Django admin configuration
│   ├── apps.py               # App configuration
│   ├── models.py             # Book model
│   ├── views.py              # API views (CRUD operations)
│   ├── urls.py               # URL routing
│   ├── migrations/           # Database migrations
│   │   └── 0001_initial.py
│   └── tests/
│       ├── __init__.py
│       └── test_books.py     # Test suite
├── project/
│   ├── __init__.py
│   ├── settings.py           # Django settings
│   ├── urls.py               # Main URL configuration
│   └── wsgi.py               # WSGI configuration
├── conftest.py               # Pytest configuration
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── pytest.ini               # Pytest settings
├── docker-compose.yml        # Docker Compose configuration
├── Dockerfile                # Docker image definition
├── Makefile                  # Build automation
├── sonar-project.properties  # SonarQube configuration
└── README.md                 # This file
```

## Getting Started

### Quick Start with Docker

The easiest way to get started is using Docker Compose:

#### 1. Build and Run

```bash
docker-compose up --build
```

This will:

- Build the Docker image
- Install dependencies
- Run database migrations
- Start the development server

#### 2. Access the API

The application will be available at: `http://localhost:8000/api/books/`

#### 3. Run Tests

In a separate terminal:

```bash
docker-compose run web pytest
```

#### 4. Generate Coverage Report

```bash
docker-compose run web pytest --cov=. --cov-report=html
```

View the coverage report at `htmlcov/index.html`

### Local Development Setup

#### 1. Clone the Repository

```bash
git clone <repository-url>
cd django-crud-project
```

#### 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv

# On Linux/Mac
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

#### 3. Install Dependencies

Using Makefile:

```bash
make build
```

Or using pip directly:

```bash
pip install -r requirements.txt
```

#### 4. Run Database Migrations

```bash
make migrate
```

Or:

```bash
python manage.py migrate
```

#### 5. Run the Application

Using Makefile:

```bash
make run
```

Or using Django directly:

```bash
python manage.py runserver
```

The application will start on `http://localhost:8000`

## API Endpoints

All endpoints are prefixed with `/api/books`

### List All Books

**GET** `/api/books/`

**Response:**

```json
{
  "books": [
    {
      "id": 1,
      "title": "The Great Gatsby",
      "author": "F. Scott Fitzgerald",
      "isbn": "9780743273565",
      "published_date": "1925-04-10",
      "pages": 180
    }
  ]
}
```

### Get Book by ID

**GET** `/api/books/{id}/`

**Response (200 OK):**

```json
{
  "id": 1,
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "isbn": "9780743273565",
  "published_date": "1925-04-10",
  "pages": 180
}
```

**Response (404 Not Found):**

```json
{
  "error": "Book not found"
}
```

### Create a Book

**POST** `/api/books/`

**Request Body:**

```json
{
  "title": "1984",
  "author": "George Orwell",
  "isbn": "9780451524935",
  "published_date": "1949-06-08",
  "pages": 328
}
```

**Response (201 Created):**

```json
{
  "id": 2,
  "title": "1984",
  "author": "George Orwell",
  "isbn": "9780451524935",
  "published_date": "1949-06-08",
  "pages": 328
}
```

**Response (400 Bad Request):**

```json
{
  "error": "Book with ISBN 9780451524935 already exists"
}
```

### Update a Book

**PUT** `/api/books/{id}/`

**Request Body:**

```json
{
  "title": "1984 (Updated)",
  "author": "George Orwell",
  "isbn": "9780451524935",
  "published_date": "1949-06-08",
  "pages": 350
}
```

**Response (200 OK):**

```json
{
  "id": 2,
  "title": "1984 (Updated)",
  "author": "George Orwell",
  "isbn": "9780451524935",
  "published_date": "1949-06-08",
  "pages": 350
}
```

**Response (404 Not Found):**

```json
{
  "error": "Book not found"
}
```

### Delete a Book

**DELETE** `/api/books/{id}/`

**Response (204 No Content):**

```json
{
  "message": "Book deleted successfully"
}
```

## Running Tests

### Run All Tests

**Using Docker:**

```bash
docker-compose run web pytest
```

**Using Makefile (Local):**

```bash
make test
```

**Using Pytest directly:**

```bash
pytest
```

### Run Specific Test File

```bash
pytest books/tests/test_books.py
```

### Run Tests with Verbose Output

```bash
pytest -v
```

### Run Tests with Coverage

```bash
pytest --cov=books --cov-report=term-missing
```

## Code Coverage

### Generate Coverage Report

**Using Docker:**

```bash
docker-compose run web pytest --cov=. --cov-report=html --cov-report=xml
```

**Using Makefile (Local):**

```bash
make coverage
```

**Using Pytest directly:**

```bash
pytest --cov=. --cov-report=term-missing --cov-report=xml --cov-report=html
```

This will generate:

- **XML Report** (SonarQube format): `coverage.xml`
- **HTML Report**: `htmlcov/index.html`
- **Terminal Report**: Coverage summary in terminal

### View Coverage Report

Open the HTML report in your browser:

```bash
# On Linux/Mac
open htmlcov/index.html

# On Windows
start htmlcov/index.html

# Or navigate to the file manually
```

The coverage report includes:

- Line coverage
- Branch coverage
- Function coverage
- Module coverage

## Build and Run

### Available Makefile Commands

```bash
make help           # Show all available commands
make build          # Install dependencies
make test           # Run test suite
make coverage       # Generate coverage reports (XML + HTML)
make run            # Run Django development server
make migrate        # Apply database migrations
make makemigrations # Create new database migrations
make shell          # Open Django shell
make superuser      # Create Django superuser
make collectstatic  # Collect static files
make lint           # Run linting (flake8, if installed)
make fmt            # Format code (black, if installed)
make clean          # Remove cache and build artifacts
```

### Docker Commands

```bash
# Build and start
docker-compose up --build

# Start in background
docker-compose up -d

# Stop containers
docker-compose down

# View logs
docker-compose logs -f

# Run tests
docker-compose run web pytest

# Generate coverage
docker-compose run web pytest --cov=. --cov-report=html

# Access Django shell
docker-compose run web python manage.py shell

# Create superuser
docker-compose run web python manage.py createsuperuser
```

### Django Management Commands

```bash
# Run server
python manage.py runserver

# Run migrations
python manage.py migrate

# Create migrations
python manage.py makemigrations

# Django shell
python manage.py shell

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic
```

## Configuration

### Django Settings

The main Django settings are located in `project/settings.py`. Key configurations:

- **Database**: SQLite (default, can be changed to PostgreSQL/MySQL)
- **Installed Apps**: `books` app is registered
- **Time Zone**: UTC (configurable)
- **Language Code**: `en-us` (configurable)

### Database Configuration

By default, the project uses SQLite (`db.sqlite3`). To use PostgreSQL or MySQL:

1. Update `requirements.txt` to include the database adapter:
   ```txt
   psycopg2-binary  # For PostgreSQL
   # or
   mysqlclient      # For MySQL
   ```

2. Update `project/settings.py`:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',  # or mysql
           'NAME': 'your_database',
           'USER': 'your_user',
           'PASSWORD': 'your_password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

### Pytest Configuration

Pytest settings are in `pytest.ini` and `conftest.py`:

- Django test settings
- Test database configuration
- Coverage settings

## Technologies Used

- **Python 3.12** - Programming language
- **Django 5.0.1** - Web framework
- **Django ORM** - Object-relational mapping
- **SQLite** - Database (default, easily replaceable)
- **Pytest 7.4.3** - Testing framework
- **pytest-django 4.7.0** - Django plugin for Pytest
- **pytest-cov 4.1.0** - Coverage plugin for Pytest
- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration

## Example API Usage

### Using cURL

```bash
# Create a book
curl -X POST http://localhost:8000/api/books/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "The Catcher in the Rye",
    "author": "J.D. Salinger",
    "isbn": "9780316769488",
    "published_date": "1951-07-16",
    "pages": 234
  }'

# Get all books
curl http://localhost:8000/api/books/

# Get book by ID
curl http://localhost:8000/api/books/1/

# Update a book
curl -X PUT http://localhost:8000/api/books/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "The Catcher in the Rye (Updated)",
    "author": "J.D. Salinger",
    "isbn": "9780316769488",
    "published_date": "1951-07-16",
    "pages": 250
  }'

# Delete a book
curl -X DELETE http://localhost:8000/api/books/1/
```

### Using Python requests

```python
import requests

BASE_URL = "http://localhost:8000/api/books"

# Create a book
response = requests.post(f"{BASE_URL}/", json={
    "title": "The Catcher in the Rye",
    "author": "J.D. Salinger",
    "isbn": "9780316769488",
    "published_date": "1951-07-16",
    "pages": 234
})
print(response.json())

# Get all books
response = requests.get(f"{BASE_URL}/")
print(response.json())

# Get book by ID
response = requests.get(f"{BASE_URL}/1/")
print(response.json())

# Update a book
response = requests.put(f"{BASE_URL}/1/", json={
    "title": "The Catcher in the Rye (Updated)",
    "author": "J.D. Salinger",
    "isbn": "9780316769488",
    "published_date": "1951-07-16",
    "pages": 250
})
print(response.json())

# Delete a book
response = requests.delete(f"{BASE_URL}/1/")
print(response.status_code)
```

## Validation Rules

The Book model enforces the following validation rules:

- **title**: Required, max 200 characters
- **author**: Required, max 100 characters
- **isbn**: Required, max 13 characters, must be unique
- **published_date**: Required, valid date format (YYYY-MM-DD)
- **pages**: Required, integer value

## Error Handling

The API returns appropriate HTTP status codes:

- `200 OK` - Successful GET/PUT request
- `201 Created` - Successful POST request
- `204 No Content` - Successful DELETE request
- `400 Bad Request` - Validation error, missing fields, or invalid JSON
- `404 Not Found` - Resource not found
- `405 Method Not Allowed` - HTTP method not supported for endpoint

### Error Response Format

```json
{
  "error": "Error message description"
}
```

## License

This project is part of the BrainStation23 QMS project.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass and coverage is maintained
6. Commit your changes (`git commit -m 'Add some amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

### Development Guidelines

- Follow PEP 8 style guide
- Write tests for all new features
- Maintain test coverage above 80%
- Update documentation as needed
- Use meaningful commit messages

## Support

For issues and questions, please contact the development team.

## Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Docker Documentation](https://docs.docker.com/)
- [Django REST Framework](https://www.django-rest-framework.org/) (for future enhancements)
