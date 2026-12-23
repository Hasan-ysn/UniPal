# Validation

The portfolio audit ran Python 3.12.16 with Tk 8.6.15. It used copies of v0.2.2 source and a new dedicated SQLite database with an invented demonstration account.

| Check | Outcome |
| --- | --- |
| Compile all four modules | Pass |
| Initialize relational schema and catalog | Pass, 53 course records |
| Create account and six elective slots | Pass |
| Duplicate student identifier rejection | Pass |
| Incorrect password rejection and email login | Pass |
| Course registration and duplicate rejection | Pass |
| Drop, re-register, withdraw, re-register | Pass |
| Create, complete and delete a task | Pass |
| Change password and authenticate with replacement | Pass |
| Main dashboard launch and render | Pass |
| Navigate to Courses and Tasks and capture actual windows | Pass |
| Login/signup UI end-to-end interaction | Not executed; database login and account flows tested directly |
| AI-assisted scheduling and Pomodoro | Planned features; no runtime functionality to exercise |

The screenshots in this repository were captured directly from the running Tkinter windows. The visible demonstration identity, course record and task were constructed in the fresh test database. The original database files were not used.


