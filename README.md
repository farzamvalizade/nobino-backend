# Nobino Backend

Backend API for the Nobino project, built with **Django** and **Django REST Framework**.

## Requirements

Make sure you have:

* Python 3.12+
* Git
* `uv`

---

## 1. Clone the project

```bash
git clone <repository-url>
cd <project-directory>
```

## 2. Install uv

If you don't already have `uv`:

```bash
pip install uv
```

## 3. Install project dependencies

The project uses `uv` for dependency management.

```bash
uv sync
```

That's it. `uv` will create the virtual environment and install all required dependencies.

---

# Database

For development, the project uses **SQLite**.

You don't need to install or configure a database server.

The SQLite database will be created automatically when you run the migrations.

---

# 4. Run migrations

```bash
uv run python manage.py migrate
```

---

# 5. Create a Superuser

Create a Django superuser:

```bash
uv run python manage.py createsuperuser
```

When prompted, use a **phone number** as the username.

For example:

```text
Phone number: 09123456789
Password: ********
Password (again): ********
```

**Email is not required.**

The phone number created here is also used to log in to the API.

---

# 6. Run the development server

```bash
uv run python manage.py runserver
```

The backend will be available at:

```text
http://localhost:8000/
```

---

# Admin Panel

The Django admin panel is available at:

**http://localhost:8000/admin**

Log in using the superuser phone number and password.

---

# API Authentication

Before using authenticated API endpoints, you need to log in.

### Login

**POST**

`http://localhost:8000/api/auth/login/`

Use the **phone number**, not a username.

Example request:

```json
{
    "phone_number": "09123456789",
    "password": "your_password"
}
```

After a successful login, authentication is handled using **cookies**.

The frontend must send cookies with API requests.

### Axios

```js
const api = axios.create({
    baseURL: "http://localhost:8000/api/",
    withCredentials: true,
});
```

### Fetch

```js
fetch("http://localhost:8000/api/...", {
    credentials: "include",
});
```

---

# API Documentation

The main API schema is available at:

**http://localhost:8000/api/docs/**

> Log in first before testing authenticated endpoints.

The documentation contains the available endpoints, request parameters, request bodies, and responses.

---

# API Base URL

For local development:

```text
http://localhost:8000/api/
```

---

# Frontend Integration

When running the frontend separately from Django, make sure API requests include credentials so authentication cookies are sent.

### Axios

```js
const api = axios.create({
    baseURL: "http://localhost:8000/api/",
    withCredentials: true,
});
```

### Fetch

```js
fetch("http://localhost:8000/api/...", {
    credentials: "include",
});
```

---

# Typical Setup Flow

For a fresh installation:

```bash
# Clone the project
git clone <repository-url>
cd <project-directory>

# Install uv (if not already installed)
pip install uv

# Install dependencies
uv sync

# Create/update the SQLite database
uv run python manage.py migrate

# Create superuser
uv run python manage.py createsuperuser

# Start the server
uv run python manage.py runserver
```

Then:

1. Open **http://localhost:8000/admin**
2. Log in with the superuser phone number and password.
3. Log in through **http://localhost:8000/api/auth/login/**
4. Open **http://localhost:8000/api/docs/**
5. Start integrating the API with the frontend.

---

# Useful Commands

### Start development server

```bash
uv run python manage.py runserver
```

### Create migrations

```bash
uv run python manage.py makemigrations
```

### Apply migrations

```bash
uv run python manage.py migrate
```

### Create superuser

```bash
uv run python manage.py createsuperuser
```

### Django shell

```bash
uv run python manage.py shell
```

---

# Important Notes

* The project uses **uv** for dependency management.
* Run `uv sync` after cloning the project.
* Development uses **SQLite**, so no database server setup is required.
* Authentication uses **cookies**.
* The frontend must send credentials with API requests.
* Use the **phone number** for authentication instead of username.
* Email is optional when creating a superuser.
* Run migrations after pulling backend changes that modify the database.

---

# URLs

| Purpose           | URL                                   |
| ----------------- | ------------------------------------- |
| Backend           | http://localhost:8000/                |
| Admin Panel       | http://localhost:8000/admin           |
| Login             | http://localhost:8000/api/auth/login/ |
| API Documentation | http://localhost:8000/api/docs/       |
| API Base URL      | http://localhost:8000/api/            |
