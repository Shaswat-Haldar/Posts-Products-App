# Django Multi-Database Architecture Project

A professional Django application showcasing an advanced multi-database configuration, application-level relations (without database-level foreign keys), custom authentication, and modular app design.

---

## 🚀 Key Features & Architectural Highlights

### 1. Multi-Database Routing
The system separates data storage into two isolated SQLite databases based on application boundaries:
*   **`users_posts.db`**: Stores all authentication, user, and post data (App: `users_posts`).
*   **`products.db`**: Stores all product inventory data (App: `products`).

A custom database router (`core_project/routers.py`) manages the routing logic automatically:
*   Directs queries for each app to its corresponding database.
*   Handles app-specific migrations.
*   Enforces schema safety using `allow_relation` and `allow_migrate`.

### 2. Application-Level Foreign Keys
As per strict assignment requirements, the relation between `User` and `Post` exists solely at the Django ORM layer:
*   The relationship is defined using `models.ForeignKey(User, ..., db_constraint=False)`.
*   This keeps the convenience of Django’s ORM (`post.user` operations, select_related, and cascading deletes) while explicitly preventing the database engine from creating a physical `FOREIGN KEY` constraint.

### 3. Custom Authentication
*   Uses a custom user model extending `AbstractUser` to support flexible field expansion.
*   Implemented registration, login, logout, and route-protection templates using styled Bootstrap components.

---

## 📁 Repository Structure

```text
Tradexa/
│
├── core_project/           # Django Main Settings & Routing Configuration
│   ├── settings.py         # Includes custom DATABASES and DATABASE_ROUTERS configuration
│   ├── routers.py          # AppRouter directing traffic to users_posts & products databases
│   └── urls.py             # Root URL patterns
│
├── users_posts/            # Application 1: User authentication, profiles, and post creation
│   ├── models.py           # Custom User, Post (db_constraint=False)
│   ├── views.py            # User Auth logic and post handling
│   └── forms.py            # Custom User registration and Post creation forms
│
├── products/               # Application 2: Products inventory management
│   └── models.py           # Product model (name, weight, price)
│
├── templates/              # Aggregated templates (Bootstrap 5 styling)
│   ├── base.html           # Main layout and navbar
│   ├── home.html           # Aggregates both Posts & Products databases
│   ├── create_post.html    # Protected user post submission form
│   └── registration/       # Register and Login forms
│
├── requirements.txt        # Project package dependencies
└── manage.py
```

---

## 🛠️ Local Setup & Run Guide

### 1. Prerequisites
Ensure you have **Python 3.8+** installed on your system.

### 2. Set Up Virtual Environment
Initialize and activate a Python virtual environment:
```powershell
# Create virtual environment
python -m venv venv

# Activate on Windows
.\venv\Scripts\activate

# Activate on macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
Install the required packages from `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
Apply migrations to both configured databases:
```powershell
# Apply migrations for the default (users_posts) database
python manage.py migrate --database=default

# Apply migrations for the products database
python manage.py migrate --database=products_db
```

### 5. Create Admin Superuser
To access the Django Admin panel and populate database values:
```powershell
python manage.py createsuperuser
```
Follow the terminal prompts to set a username, email, and password.

### 6. Start the Development Server
Run the local server:
```powershell
python manage.py runserver
```
Visit the application in your browser at: `http://127.0.0.1:8000/`

---

## 🧪 Verification & Testing

1.  **Register a User**: Navigate to `/register/` to create a new user account.
2.  **Add Products**: Log in to the Admin Panel (`/admin/`) with your superuser credentials and insert a few products.
3.  **Create a Post**: Log in as a normal user and navigate to `/create-post/` to publish a post.
4.  **Observe Unified Home View**: Visit the root page (`/`) to see posts and products retrieved dynamically from their separate databases.
