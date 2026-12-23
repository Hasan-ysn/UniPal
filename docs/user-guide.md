# User guide

## Installation

Use Python 3.12 with Tkinter. Verify Tkinter with:

```powershell
python -m tkinter
```

From the directory containing `loginpage.py`:

```powershell
python loginpage.py
```

Python creates the database and seeds the course catalog automatically. File paths for the interface assets are relative to the application working directory.

## Use the application

1. Register a local profile with a unique identifier, email, name, password and major. Use fictional data when exploring the repository.
2. Sign in using the student identifier or email.
3. On Dashboard, enter a course code from the catalog to register, drop or withdraw a local course selection.
4. Open Courses to view the catalog and current status and grades. Registration here records a planning state in the local database.
5. Add tasks through the dashboard and use Tasks to mark a task as done or clear the list.
6. Open Profile to inspect account details or change the password.

The Pomodoro page is a placeholder.

## Local data

`unipal.db` contains account details, password hashes and student activity. It is generated automatically and excluded from version control. Store it securely, avoid sharing it, and consider keeping a local backup when needed.


