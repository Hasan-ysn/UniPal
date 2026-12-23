# Architecture

UniPal v0.2.2 is a standalone desktop application with a Tkinter interface, Python application logic and a local SQLite database.

## Components

```mermaid
flowchart TB
    Login["loginpage.py<br/>Signup and authentication"] --> DB["database.py<br/>SQLite operations"]
    Login --> Dashboard["frontend.py<br/>Dashboard and navigation"]
    Dashboard --> Student["student.py<br/>Student model"]
    Dashboard --> DB
    Student --> DB
    DB --> SQLite[("unipal.db")]
```

The login module initializes the database and renders the sign-in and signup windows. When login succeeds, it launches the dashboard and passes the loaded account record. The frontend builds views for courses, tasks, profile, dashboard and the Pomodoro placeholder. Student methods delegate business operations to the Database class, which centralizes schema creation, seeding and SQL updates.

## Relational schema

```mermaid
erDiagram
    STUDENTS ||--o{ STUDENT_COURSES : selects
    COURSES ||--o{ STUDENT_COURSES : describes
    STUDENTS ||--o{ TASKS : creates
    STUDENTS ||--o{ ELECTIVE_SLOTS : has
    STUDENTS {
        text student_id PK
        text email UK
        text name
        text password_hash
        text major
    }
    COURSES {
        integer course_id PK
        text course_code UK
        text course_name
        real credits
        text category
        text prerequisite
        text corequisite
    }
    STUDENT_COURSES {
        text student_id PK, FK
        integer course_id PK, FK
        text status
        text grade
        text semester
    }
    TASKS {
        integer task_id PK
        text student_id FK
        text title
        text course_code
        text due_date
        text status
    }
    ELECTIVE_SLOTS {
        integer slot_id PK
        text student_id FK
        text slot_type
        integer slot_number
        text course_code
    }
```

Foreign keys are enabled. Each student has a separate set of selected courses, task records and elective slots. The catalog is seeded from application source with unique course codes. Existing course rows are retained using INSERT OR IGNORE.

## Account lifecycle

1. Signup collects a student identifier, email, name, password and major.
2. The database generates a 32-byte random salt and derives a PBKDF2-HMAC-SHA256 password hash using 100,000 iterations.
3. Account creation writes the profile, rejects duplicate identifiers/email addresses through database constraints and creates six elective slots.
4. Login looks up the identifier or email and verifies the supplied password against the stored salted hash.
5. The dashboard receives the local account record and uses its student ID to scope course and task activity.

## Student course and task operations

Course registration creates or updates the student-course relationship with Registered status and a current-semester label. Drop and withdrawal update or remove the respective state according to the database methods. The dashboard refreshes registered courses and the full catalog with student-specific status and grade columns.

Tasks are stored with an owner, title, optional course code, optional due date and Pending/Done status. UI actions add tasks, mark them complete and clear the task list. The database also supports individual deletion.

## Future AI architecture

The project roadmap envisions AI-assisted time estimates, study scheduling, OCR-based task capture and per-course retrieval-augmented question answering. These features would require separate API or local model integration, an appropriate consent and data-handling design, and testing. The inspected v0.2.2 application runs entirely locally.


