# UniPal

**A collaborative, local-first university companion desktop application**

UniPal organizes student course selections and academic tasks in a Python desktop application. The project is a joint development effort by Hasan Yassin and Jawad Srour. Its longer-term vision is to integrate AI-assisted planning and course-material organization.

**Status:** Active development. The portfolio snapshot is based on v0.2.2, the most complete inspected local version. The v0.3 folder is an early interface experiment. AI integration is part of the roadmap.

## Implemented features

- Local student registration, login by student ID or email, and password changes.
- SQLite catalog seeded with 53 course records and student-specific course data.
- Course registration, drop and withdrawal with per-student status.
- Dashboard for registered courses, task creation, completion and task-list clearing.
- Profile display, six per-student elective slots and their database representation.
- Desktop navigation across Dashboard, Courses, Tasks, Profile and a planned Pomodoro view.

## Application preview

The genuine v0.2.2 screenshots below were captured from the running application using a fresh, isolated database and a fictional demonstration student.

![UniPal dashboard](assets/screenshots/dashboard.png)

[Courses screen](assets/screenshots/courses.png) · [Tasks screen](assets/screenshots/tasks.png)

## Implementation

```mermaid
flowchart LR
    U["Student"] --> L["Tkinter login and signup"]
    L --> D["Database class"]
    L --> F["Tkinter companion dashboard"]
    F --> S["Student model"]
    S --> D
    F --> D
    D <--> DB[("SQLite<br/>local unipal.db")]
```

- **Frontend:** Tkinter and ttk desktop widgets, images and event callbacks.
- **Application model:** Python Student class, course-registration and task-management operations.
- **Storage:** SQLite relational tables and parameterized SQL.
- **Account passwords:** PBKDF2-HMAC-SHA256, a per-password random 32-byte salt and 100,000 iterations.

See [architecture](docs/architecture.md) and the [technical report](docs/technical-report.md).

## Run locally

Requires Python 3.12 with Tkinter (bundled with typical Windows Python installs). Runtime modules are Python standard-library packages. No external API key or third-party runtime package is necessary.

From the repository folder:

```powershell
python loginpage.py
```

The program initializes `unipal.db` with the schema and course catalog. Create a local test account using fictional details. The generated database is ignored by Git and may contain personal data.

## Source structure

| File | Purpose |
| --- | --- |
| `loginpage.py` | Signup and login windows, dashboard launch |
| `frontend.py` | Dashboard and course/task/profile interface |
| `student.py` | Student operations and profile model |
| `database.py` | SQLite schema, catalog, credentials, course and task operations |
| `docs/` | Architecture, use, testing and development report |
| `assets/screenshots/` | Actual application screenshots with demo data |

## Testing

Fresh v0.2.2 source passed syntax compilation, account creation and authentication, duplicate rejection, catalog seeding, elective slot creation, course registration/drop/withdrawal, task creation/completion/deletion and password-change checks in Python 3.12. The main GUI opened successfully and the course and task pages rendered. See [validation](docs/testing.md).

## Roadmap and limitations

- Pomodoro navigation currently displays a coming-soon view.
- The AI-assisted study planner, reminders, document organization, OCR and course-material question answering are planned.
- The roadmap considered a FastAPI/web frontend architecture. The current working prototype is a local Tkinter application without an HTTP backend.
- Grade storage exists, but the v0.2.2 application does not expose an implemented GPA calculator or prerequisite-based recommendation engine.
- Course registration is a local planning record. It is not connected to an official university registration platform.
- Local authentication demonstrates password hashing, but this prototype is not designed for multi-user internet deployment.

## Contributors

Hasan Yassin and Jawad Srour — collaborative project development.

Individual attribution for particular source files and features has not been independently documented.

## Technical report (PDF)

[Download the technical report](docs/technical-report.pdf).

## License

Project-owned source code is available under the [MIT License](LICENSE). Third-party components and dependencies retain their respective licenses.
