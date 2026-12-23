# UniPal — Student Planning and University Companion

## Executive summary

UniPal is a collaborative computer engineering software project by Hasan Yassin and Jawad Srour. It investigates how a student-centered, local-first desktop application can organize academic course selections and tasks, with future AI-assisted planning as a development goal. The most complete inspected version, v0.2.2, uses Python and Tkinter with SQLite persistence. It supports a local account system, shared course catalog, individual course status, academic tasks and a profile page. The versioned development folders and original roadmap establish an actively evolving design. A fresh-source portfolio test verified account, course, task and password operations and launched the actual desktop interface.

## Background and objectives

University students must track concurrent courses and activities across semesters, manage deadlines and organize academic material. UniPal was conceived as a university companion that centralizes this information, with the long-term objective of estimating study workload, planning schedules, capturing tasks and answering questions about course materials using AI.

The implemented prototype focuses on a foundation for those objectives. It provides an identifiable local student profile, a catalog of courses, student-specific course records and simple academic task states. Its user interface prioritizes a dashboard with quick actions, navigation and the ability to inspect student course and task information. The local architecture allows basic functionality without a server or service API.

## Technologies and runtime requirements

The selected v0.2.2 snapshot depends on Python's standard library, including Tkinter and ttk for the desktop presentation, sqlite3 for database interaction, and hashlib and os for password hashing and random salt generation. The assets are local icons and images. The application is run on Windows by executing loginpage.py from the repository folder with a Tkinter-enabled Python interpreter.

The original development roadmap considered a Python FastAPI backend, web interfaces and later React, and included possible future AI, OCR, reminder and cloud functionality. The inspected implementation is a Python desktop application whose backend is local class-based logic and SQLite. There is no API endpoint, remote backend or AI service call in the selected source.

## System architecture

UniPal's frontend consists of loginpage.py and frontend.py. Loginpage creates account-related windows, manages authentication and launches the main application. The main frontend builds a shared Tkinter window with navigation buttons and views for dashboard, courses, tasks, profile and a Pomodoro placeholder.

Student.py models the active student and forwards actions such as registration, dropping, withdrawal and task creation to the Database object. Database.py owns the relational schema, data seeding, account creation and password verification, per-student course records, task operations and elective slot allocation. The user interface obtains rows from the database and refreshes displayed tables after changes.

The architecture is intentionally desktop-local. A single SQLite file is created automatically in the application directory. Account and task data are isolated from other accounts by student identifiers in the relevant queries.

## Data design

The students table stores a unique student identifier, unique email address, name, salted password hash and major. Courses stores a unique code, course name, credits, category and fields for prerequisite/corequisite information. Student_courses relates individual students to courses and stores status, grade and semester. Tasks stores student-specific title, optional course code, due date and a Pending or Done status. Elective_slots provides five technical and one free-science slot for each new student.

Foreign keys are enabled in SQLite. The course catalog is seeded by the database module and contains 53 course records. Parameterized queries pass input values separately from SQL. Unique identifiers and the student-course composite key support basic duplicate-handling rules. Local account data is sensitive and should not be checked into source control.

## Technical implementation

Signup collects account information, including an identifier, name, email, major and password. The database derives a PBKDF2-HMAC-SHA256 password hash with a 32-byte random per-password salt and 100,000 iterations. It stores the salt and derived hash and verifies a later password entry by deriving a matching hash. Uniqueness constraints reject duplicate student identifiers or email addresses. New account creation initializes elective slots.

The dashboard provides course registration, drop, withdrawal and task creation controls. Registration locates the catalog course code, checks whether the student is already registered, and then creates or updates the student's course record. Listing operations select current courses and enrich the full catalog with a student's status and grade. Course registration and withdrawal are local application records intended for planning. They do not transmit data to a university enrollment system.

Task handling associates tasks with the active student. The database supports adding, listing, completing and deleting task entries. The frontend displays a task table and includes actions to mark completion and clear tasks. The profile view refreshes the student's name, identifier, email and major, and offers a password-change dialog.

## Development phases

The v0.01 and v0.1 directories contain early Tkinter and SQLite course/task management experiments, including semester-oriented data models and grade/GPA functions. These established the concept and iterative UI development direction.

Version v0.2.1 expanded the course catalog and explored a stylized navigation interface, student model, prerequisite/corequisite representation and elective slots. Its backend file is empty, and the frontend has fewer integrated features than the next snapshot.

Version v0.2.2 combines a dedicated account UI, expanded Database class, Student abstraction and a full dashboard with course, task and profile functionality. It is the selected snapshot because its integrated source has demonstrably usable workflows. The v0.3 folder contains a much smaller standalone graphical navigation experiment with image-based controls and no database or account integration. A higher version name alone does not establish application completeness.

## Testing and results

A validation exercise ran from copied source using Python 3.12.16 and Tk 8.6.15. It created a fresh disposable database and an invented local test account. It verified that the four source modules compiled, the database initialized with 53 course records, account creation allocated six elective slots, a duplicate student identifier was rejected, an incorrect password was refused and a correct email login succeeded.

The exercise registered a course, confirmed duplicate registration rejection, dropped and re-registered it, withdrew and re-registered it, and validated the resulting state. It created a task, marked it complete, deleted it and created a further demonstration task. It changed the local password and authenticated with the new value. All these checks passed. The main dashboard launched and the Courses and Tasks views rendered. Genuine screenshots were captured from running Tkinter windows using the disposable demonstration account.

The test did not automate interaction with the login and signup windows themselves, though their underlying account and authentication methods passed. AI functionality and the Pomodoro action are outside the implemented scope.

## Engineering challenges and solutions

The project evolved from separate feature experiments toward an integrated data model. The Database class centralizes account, course and task persistence, while Student and the frontend coordinate active-student behavior. Separating registration state from the catalog allows different students to use the same course definitions while maintaining individual planning records.

A local authentication system was added to support multiple student profiles without sending credentials to a backend. Password hashing with per-record random salt is a sensible foundation for demonstrating local credential management. The database constraints and relational keys enforce important consistency rules, although additional transaction and validation refinements would improve robustness.

UI iteration added a common navigation structure and a dashboard with quick academic actions. The v0.3 interface experiment indicates further design exploration, but the integrated v0.2.2 snapshot offered stronger evidence for the current portfolio.

## Security and limitations

UniPal stores student information and password hashes in the local database. The portfolio distributes only source, required application assets and documentation. The application recreates its database from schema and course seed definitions. Test screenshots use a fictitious student.

The current local account system does not constitute a production service security design. Password-verification hardening, transaction handling, input validation and privacy-focused data export/deletion would be relevant for a broader product. Storage encryption, concurrent operation, large datasets and deployment security were not evaluated.

The v0.2.2 schema has grade and prerequisite fields, but the integrated UI does not implement a GPA calculator or prerequisite-based eligibility engine. The roadmap's AI-assisted weekly planner, document manager, reminder system, OCR pipeline and per-course retrieval-assisted AI are future developments. Pomodoro navigation currently displays a coming-soon view.

## Future development

The next engineering opportunities include extending academic planning and task editing, implementing reminder and timer functionality, improving automated test coverage, and designing AI integration around appropriate user data consent and secure credential configuration. OCR-assisted task capture and retrieval-grounded course-material questions would require additional ingestion and retrieval components. An optional web/API architecture would also require deliberate migration and access-control design.

## Conclusion

UniPal's integrated desktop snapshot demonstrates collaborative software development, GUI design, object-oriented Python modeling, relational data persistence and local account workflows. Its practical existing features provide a base for the larger AI-assisted university companion vision. The distinction between the tested current prototype and the documented roadmap is essential to understanding the project's true engineering progress.

## Contributors and references

Hasan Yassin and Jawad Srour jointly developed UniPal. The available files did not provide a reliable per-feature authorship record. This report acknowledges their collaboration without assigning unverified individual contributions.

The technical account is grounded in the original UniPal v0.01, v0.1, v0.2.1, v0.2.2 and v0.3 source snapshots, the original development roadmap, and the fresh-source validation described in the testing record.

