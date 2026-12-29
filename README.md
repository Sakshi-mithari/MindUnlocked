# MindUnlocked

**A Multi-Author Blogging Platform Built with Django**

MindUnlocked is a web-based blogging platform where readers can discover ideas, explore articles, interact with authors, and share their own stories.

The platform provides separate experiences for readers, authors, and administrators, making content creation and management simple and organized.

## Features

### User Authentication
- User registration, login, and logout.
- Role-based access for readers, authors, and administrators.

### Reader Features
- Browse and search published articles.
- Filter articles by category.
- Like and bookmark articles.
- Comment on articles.
- Follow and unfollow authors.

### Author Features
- Request author access with administrator approval.
- Create, edit, and delete articles.
- Save drafts and publish articles.
- Manage author profiles.
- View article and follower information.

### Admin Features
- Manage users and articles.
- Review author requests.
- Approve or reject author applications.
- Manage platform content through Django Admin.

## Technology Stack

- **Backend:** Python, Django
- **Frontend:** HTML, CSS
- **Database:** SQLite
- **Image Handling:** Pillow
- **Tools:** Visual Studio Code, Git, GitHub

## Project Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd MindUnlocked
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment (Windows PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

## Project Notes

- SQLite is configured for local development.
- Uploaded images are stored in the `media/` directory.
- The local database and uploaded media are excluded from Git.
- Production deployment requires environment-based settings, HTTPS, secure cookies, production database configuration, and appropriate static and media file hosting.

## Project Status

Developed as a full-stack Django project to demonstrate web development, authentication, role-based access, content management, and database operations.