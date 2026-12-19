# Django To-Do Lists

A simple web application built with Django for creating to-do lists and managing tasks with due dates. It uses Django's built-in class-based generic views, templates with minimal inline CSS, and SQLite.

## Features

- View all to-do lists
- Create new to-do lists (each list requires a unique title)
- View a list and its tasks, ordered by due date
- Add tasks to a list with a title, optional description, and due date (defaults to 7 days from creation)
- Edit existing tasks
- Delete tasks with a confirmation step
- Manage lists and tasks through the Django admin panel (`/admin/`)

## Tech Stack

- **Python** (developed with Python 3.14)
- **Django** 6.1
- **SQLite** (default database backend)
- **HTML / CSS** (Django templates with inline styles in `base.html`)

## Project Structure

```text
ToDoList/
├── db.sqlite3
├── manage.py
├── README.md
├── todo_app/
│   ├── migrations/
│   │   └── 0001_initial.py
│   ├── templates/todo_app/
│   │   ├── base.html
│   │   ├── item_confirm_delete.html
│   │   ├── item_form.html
│   │   ├── item_list.html
│   │   ├── list.html
│   │   └── list_form.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
└── todo_list/
    ├── asgi.py
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

## Data Models

- **`ToDoList`**
  - `title` (`CharField`, max length 100, unique)
- **`ToDoItem`**
  - `title` (`CharField`, max length 100)
  - `description` (`TextField`, optional)
  - `created_date` (`DateTimeField`, set automatically on creation)
  - `due_date` (`DateTimeField`, defaults to one week from now)
  - `todo_list` (`ForeignKey` to `ToDoList`, `on_delete=models.CASCADE`)
  - Ordered by `due_date` ascending

## URL Routes

| Path | View | Name | Description |
| --- | --- | --- | --- |
| `/` | `ToDoListListView` | `lists` | Display all to-do lists |
| `/list/add/` | `ToDoListCreateView` | `list-create` | Create a new list |
| `/list/<int:pk>/` | `ToDoListDetailView` | `list` | View a list and its items |
| `/list/<int:list_id>/item/add/` | `ToDoItemCreateView` | `item-create` | Add a new task to a list |
| `/list/<int:list_id>/item/<int:item_id>/update/` | `ToDoItemUpdateView` | `item-update` | Update an existing task |
| `/list/<int:list_id>/item/<int:item_id>/delete/` | `ToDoItemDeleteView` | `item-delete` | Confirm and delete a task |
| `/admin/` | Django Admin | — | Admin interface for `ToDoList` and `ToDoItem` |

## Getting Started

1. **Clone the repository**

   ```bash
   git clone https://github.com/sulaimansoft5/ToDoList.git
   cd ToDoList
   ```

2. **Create and activate a virtual environment**

   On Windows (PowerShell):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   On macOS / Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install Django**

   There is no `requirements.txt` in this repository yet, so install Django directly:

   ```bash
   pip install django==6.1
   ```

4. **Apply migrations**

   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (optional, for `/admin/`)**

   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**

   ```bash
   python manage.py runserver
   ```

   Open `http://127.0.0.1:8000/` in your browser (or `http://127.0.0.1:8000/admin/` for the admin panel).

## Current Limitations

This project is currently a basic local/learning app. A few things are not implemented yet:

- No edit or delete pages for `ToDoList` in the main UI (currently only manageable in `/admin/`)
- No completion status (e.g. a "completed" flag/checkbox) for tasks
- No user accounts or authentication; all lists are shared
- No automated tests yet (`todo_app/tests.py` is still the default placeholder)
- No `requirements.txt` or `.gitignore` file yet
- Development settings are active in `todo_list/settings.py` (`DEBUG = True`, default development `SECRET_KEY`, empty `ALLOWED_HOSTS`), so it is not configured for production deployment

## Planned Improvements

- Add a `.gitignore`, remove `db.sqlite3` and `__pycache__` from version control, and add `requirements.txt`
- Add list update and delete views in the main UI
- Add a completion toggle for tasks
- Add user authentication so each user manages their own lists
- Write unit and view tests in `todo_app/tests.py`
