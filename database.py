import sqlite3
import os
import hashlib


class Database:

    def __init__(self, db_name="unipal.db"):
        self.db_name = db_name
        self.conn = None

    # =========================================================
    # CONNECTION
    # =========================================================

    def connect(self):
        self.conn = sqlite3.connect(self.db_name)
        self.conn.row_factory = sqlite3.Row

        # Enable foreign keys
        self.conn.execute("PRAGMA foreign_keys = ON")

    def close(self):
        if self.conn:
            self.conn.close()
            self.conn = None

    # =========================================================
    # CREATE TABLES
    # =========================================================

    def create_tables(self):

        cursor = self.conn.cursor()

        # -----------------------------------------------------
        # STUDENTS
        # -----------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id TEXT PRIMARY KEY,
                email TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                major TEXT NOT NULL
            )
        """)

        # -----------------------------------------------------
        # COURSES
        # -----------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS courses (
                course_id INTEGER PRIMARY KEY AUTOINCREMENT,
                course_code TEXT UNIQUE NOT NULL,
                course_name TEXT NOT NULL,
                credits REAL NOT NULL,
                category TEXT,
                prerequisite TEXT,
                corequisite TEXT
            )
        """)

        # -----------------------------------------------------
        # STUDENT COURSES
        # -----------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS student_courses (
                student_id TEXT NOT NULL,
                course_id INTEGER NOT NULL,
                status TEXT,
                grade TEXT,
                semester TEXT,

                PRIMARY KEY (student_id, course_id),

                FOREIGN KEY (student_id)
                    REFERENCES students(student_id)
                    ON DELETE CASCADE,

                FOREIGN KEY (course_id)
                    REFERENCES courses(course_id)
                    ON DELETE CASCADE
            )
        """)

        # -----------------------------------------------------
        # TASKS
        # -----------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                task_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL,
                title TEXT NOT NULL,
                course_code TEXT,
                due_date TEXT,
                status TEXT NOT NULL DEFAULT 'Pending',

                FOREIGN KEY (student_id)
                    REFERENCES students(student_id)
                    ON DELETE CASCADE
            )
        """)

        # -----------------------------------------------------
        # ELECTIVE SLOTS
        # -----------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS elective_slots (
                slot_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL,
                slot_type TEXT NOT NULL,
                slot_number INTEGER NOT NULL,
                course_code TEXT,

                FOREIGN KEY (student_id)
                    REFERENCES students(student_id)
                    ON DELETE CASCADE
            )
        """)

        self.conn.commit()

        # Add the UniPal course catalog
        self.seed_courses()

    # =========================================================
    # COURSE CATALOG
    # =========================================================

    def seed_courses(self):

        courses = [

            # -------------------------------------------------
            # GENERAL EDUCATION
            # -------------------------------------------------

            (
                "ARB201",
                "Arabic Communication Skills I",
                3,
                "GER",
                None,
                None
            ),

            (
                "CST200",
                "Cultural Studies",
                3,
                "GER",
                None,
                None
            ),

            (
                "ENG201",
                "English Communication Skills I",
                3,
                "GER",
                None,
                None
            ),

            (
                "ENG202",
                "English Communication Skills II",
                3,
                "GER",
                None,
                None
            ),

            (
                "ENG204",
                "Public Speaking",
                3,
                "GER",
                None,
                None
            ),

            (
                "ENG215",
                "Technical English",
                3,
                "GER",
                None,
                None
            ),

            (
                "FOE202",
                "Engineering Ethics & Law",
                3,
                "GER",
                None,
                None
            ),

            # -------------------------------------------------
            # FACULTY COURSES
            # -------------------------------------------------

            (
                "CHE205",
                "General Chemistry",
                3,
                "Faculty",
                None,
                None
            ),

            (
                "CHE205L",
                "General Chemistry Lab",
                1,
                "Faculty",
                None,
                None
            ),

            (
                "MAT213",
                "Calculus III",
                3,
                "Faculty",
                None,
                None
            ),

            (
                "MAT225",
                "Probability and Statistics for Science",
                3,
                "Faculty",
                None,
                None
            ),

            (
                "MAT320",
                "Linear Algebra",
                3,
                "Faculty",
                None,
                None
            ),

            (
                "MAT340",
                "Differential Equations",
                3,
                "Faculty",
                None,
                None
            ),

            (
                "MAT345",
                "Calculus IV",
                3,
                "Faculty",
                None,
                None
            ),

            (
                "MAT350",
                "Numerical Analysis",
                3,
                "Faculty",
                None,
                None
            ),

            # -------------------------------------------------
            # MAJOR COURSES
            # -------------------------------------------------

            (
                "COE325",
                "Microprocessors",
                3,
                "Major",
                None,
                None
            ),

            (
                "COE325LL",
                "Microprocessor Lab",
                1,
                "Major",
                None,
                None
            ),

            (
                "COE340",
                "Digital Communication Systems",
                3,
                "Major",
                None,
                None
            ),

            (
                "COE360",
                "Computer Networks",
                3,
                "Major",
                None,
                None
            ),

            (
                "COE360L",
                "Computer Networks Lab",
                1,
                "Major",
                None,
                None
            ),

            (
                "COE380",
                "Computer Organization",
                3,
                "Major",
                None,
                None
            ),

            (
                "COE430",
                "Integrated Circuits",
                3,
                "Major",
                None,
                None
            ),

            (
                "COE480",
                "Computer Architecture",
                3,
                "Major",
                None,
                None
            ),

            (
                "COE497",
                "Practical Training",
                3,
                "Major",
                None,
                None
            ),

            (
                "COE498",
                "Capstone Project Proposal",
                1,
                "Major",
                None,
                None
            ),

            (
                "COE499",
                "Capstone Project",
                3,
                "Major",
                None,
                None
            ),

            (
                "CSC310",
                "Object Oriented Programming",
                3,
                "Major",
                None,
                None
            ),

            (
                "CSC310L",
                "Object Oriented Programming Lab",
                0,
                "Major",
                None,
                None
            ),

            (
                "CSC320",
                "Data Structures",
                3,
                "Major",
                None,
                None
            ),

            (
                "CSC320LL",
                "Data Structures Lab",
                1,
                "Major",
                None,
                None
            ),

            (
                "CSC330",
                "Database Systems",
                3,
                "Major",
                None,
                None
            ),

            (
                "CSC330L",
                "Database Systems Lab",
                1,
                "Major",
                None,
                None
            ),

            (
                "CSC400",
                "Web Programming",
                3,
                "Major",
                None,
                None
            ),

            (
                "EEE210",
                "Circuits I",
                3,
                "Major",
                None,
                None
            ),

            (
                "EEE210L",
                "Circuits I Laboratory",
                1,
                "Major",
                None,
                None
            ),

            (
                "EEE225",
                "Digital Logic Design",
                3,
                "Major",
                None,
                None
            ),

            (
                "EEE225L",
                "Digital Logic Design Laboratory",
                1,
                "Major",
                None,
                None
            ),

            (
                "EEE240",
                "Linear Systems and Signals",
                3,
                "Major",
                None,
                None
            ),

            (
                "EEE310",
                "Electronics I",
                3,
                "Major",
                None,
                None
            ),

            (
                "EEE310L",
                "Electronics I Lab",
                1,
                "Major",
                None,
                None
            ),

            (
                "EEE330",
                "Electromagnetic Fields",
                3,
                "Major",
                None,
                None
            ),

            (
                "EEE460",
                "Linear Control Systems",
                3,
                "Major",
                None,
                None
            ),

            (
                "EEE460L",
                "Linear Control Systems Lab",
                1,
                "Major",
                None,
                None
            ),

            (
                "FOE200",
                "Intro to Engineering",
                3,
                "Major",
                None,
                None
            ),

            (
                "FOE430",
                "Engineering Economics",
                3,
                "Major",
                None,
                None
            ),

            # -------------------------------------------------
            # CORE COURSES
            # -------------------------------------------------

            (
                "CSC210",
                "C++ Programming",
                3,
                "Core",
                None,
                None
            ),

            (
                "CSC210L",
                "C++ Programming Lab",
                1,
                "Core",
                None,
                None
            ),

            (
                "MAT250",
                "Discrete Mathematics",
                3,
                "Core",
                None,
                None
            ),

            (
                "PHY220",
                "Electricity and Magnetism",
                3,
                "Core",
                None,
                None
            ),

            (
                "PHY220L",
                "Electricity and Magnetism Lab",
                1,
                "Core",
                None,
                None
            ),

            # -------------------------------------------------
            # LIBERAL ARTS
            # -------------------------------------------------

            (
                "CST201",
                "Introduction to Cultural Studies II: Community Culture",
                3,
                "Liberal Arts",
                None,
                None
            ),

            (
                "CST202",
                "Introduction to Cultural Studies III: Contemporary Issues",
                3,
                "Liberal Arts",
                None,
                None
            ),

            (
                "PRS200",
                "Persian Language",
                3,
                "Liberal Arts",
                None,
                None
            )
        ]

        cursor = self.conn.cursor()

        for course in courses:

            cursor.execute("""
                INSERT OR IGNORE INTO courses (
                    course_code,
                    course_name,
                    credits,
                    category,
                    prerequisite,
                    corequisite
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, course)

        self.conn.commit()

    # =========================================================
    # PASSWORD HASHING
    # =========================================================

    def hash_password(self, password):

        salt = os.urandom(32)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            100000
        )

        return salt.hex() + ":" + password_hash.hex()

    def verify_password(self, password, stored_hash):

        try:

            salt_hex, hash_hex = stored_hash.split(":")

            salt = bytes.fromhex(salt_hex)

            new_hash = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode("utf-8"),
                salt,
                100000
            )

            return new_hash.hex() == hash_hex

        except Exception:

            return False

    # =========================================================
    # STUDENTS
    # =========================================================

    def create_student(
        self,
        student_id,
        email,
        name,
        password,
        major
    ):

        try:

            cursor = self.conn.cursor()

            password_hash = self.hash_password(password)

            cursor.execute("""
                INSERT INTO students (
                    student_id,
                    email,
                    name,
                    password_hash,
                    major
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                student_id,
                email,
                name,
                password_hash,
                major
            ))

            self.conn.commit()

            # Give every new student their elective slots
            self.create_elective_slots(student_id)

            return True, "Account created successfully."

        except sqlite3.IntegrityError as e:

            error = str(e)

            if "student_id" in error:
                return False, "Student ID already exists."

            if "email" in error:
                return False, "Email already exists."

            return False, "Could not create account."

        except Exception as e:

            return False, str(e)

    # =========================================================
    # LOGIN
    # =========================================================

    def login(self, identifier, password):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT *
            FROM students
            WHERE student_id = ?
               OR email = ?
        """, (
            identifier,
            identifier
        ))

        row = cursor.fetchone()

        if not row:
            return None

        if not self.verify_password(
            password,
            row["password_hash"]
        ):
            return None

        return dict(row)

    # =========================================================
    # GET STUDENT
    # =========================================================

    def get_student(self, student_id):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT
                student_id,
                email,
                name,
                major
            FROM students
            WHERE student_id = ?
        """, (student_id,))

        row = cursor.fetchone()

        if row:
            return dict(row)

        return None

    # =========================================================
    # UPDATE STUDENT
    # =========================================================

    def update_student(
        self,
        student_id,
        name,
        email,
        major
    ):

        try:

            cursor = self.conn.cursor()

            cursor.execute("""
                UPDATE students
                SET
                    name = ?,
                    email = ?,
                    major = ?
                WHERE student_id = ?
            """, (
                name,
                email,
                major,
                student_id
            ))

            self.conn.commit()

            return True, "Profile updated successfully."

        except sqlite3.IntegrityError:

            return False, "This email is already in use."

        except Exception as e:

            return False, str(e)

    # =========================================================
    # CHANGE PASSWORD
    # =========================================================

    def change_password(
        self,
        student_id,
        old_password,
        new_password
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT password_hash
            FROM students
            WHERE student_id = ?
        """, (student_id,))

        row = cursor.fetchone()

        if not row:
            return False, "Student not found."

        if not self.verify_password(
            old_password,
            row["password_hash"]
        ):
            return False, "Old password is incorrect."

        new_hash = self.hash_password(new_password)

        cursor.execute("""
            UPDATE students
            SET password_hash = ?
            WHERE student_id = ?
        """, (
            new_hash,
            student_id
        ))

        self.conn.commit()

        return True, "Password changed successfully."

    # =========================================================
    # REGISTER COURSE
    # =========================================================

    def register_course(
        self,
        student_id,
        course_code
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT course_id
            FROM courses
            WHERE course_code = ?
        """, (course_code,))

        course = cursor.fetchone()

        if not course:
            return False, "Course not found."

        course_id = course["course_id"]

        cursor.execute("""
            SELECT *
            FROM student_courses
            WHERE student_id = ?
              AND course_id = ?
        """, (
            student_id,
            course_id
        ))

        existing = cursor.fetchone()

        if existing:

            if existing["status"] == "Registered":
                return False, "Course is already registered."

            cursor.execute("""
                UPDATE student_courses
                SET
                    status = 'Registered',
                    semester = 'Current Semester'
                WHERE student_id = ?
                  AND course_id = ?
            """, (
                student_id,
                course_id
            ))

        else:

            cursor.execute("""
                INSERT INTO student_courses (
                    student_id,
                    course_id,
                    status,
                    grade,
                    semester
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                student_id,
                course_id,
                "Registered",
                None,
                "Current Semester"
            ))

        self.conn.commit()

        return True, "Course registered successfully."

    # =========================================================
    # DROP COURSE
    # =========================================================

    def drop_course(
        self,
        student_id,
        course_code
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT course_id
            FROM courses
            WHERE course_code = ?
        """, (course_code,))

        course = cursor.fetchone()

        if not course:
            return False, "Course not found."

        course_id = course["course_id"]

        cursor.execute("""
            SELECT *
            FROM student_courses
            WHERE student_id = ?
              AND course_id = ?
              AND status = 'Registered'
              AND semester = 'Current Semester'
        """, (
            student_id,
            course_id
        ))

        existing = cursor.fetchone()

        if not existing:
            return False, "Course is not currently registered."

        cursor.execute("""
            DELETE FROM student_courses
            WHERE student_id = ?
              AND course_id = ?
        """, (
            student_id,
            course_id
        ))

        self.conn.commit()

        return True, "Course dropped successfully."

    # =========================================================
    # WITHDRAW COURSE
    # =========================================================

    def withdraw_course(
        self,
        student_id,
        course_code
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT course_id
            FROM courses
            WHERE course_code = ?
        """, (course_code,))

        course = cursor.fetchone()

        if not course:
            return False, "Course not found."

        course_id = course["course_id"]

        cursor.execute("""
            SELECT *
            FROM student_courses
            WHERE student_id = ?
              AND course_id = ?
              AND status = 'Registered'
              AND semester = 'Current Semester'
        """, (
            student_id,
            course_id
        ))

        existing = cursor.fetchone()

        if not existing:
            return False, "Course is not currently registered."

        cursor.execute("""
            UPDATE student_courses
            SET status = 'Withdrawn'
            WHERE student_id = ?
              AND course_id = ?
        """, (
            student_id,
            course_id
        ))

        self.conn.commit()

        return True, "Course withdrawn successfully."

    # =========================================================
    # GET ALL COURSES
    # =========================================================

    def get_all_courses_with_student_info(
        self,
        student_id
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT
                c.course_id,
                c.course_code,
                c.course_name,
                c.credits,
                c.category,
                c.prerequisite,
                c.corequisite,
                sc.status,
                sc.grade,
                sc.semester

            FROM courses c

            LEFT JOIN student_courses sc
                ON c.course_id = sc.course_id
                AND sc.student_id = ?

            ORDER BY c.course_code
        """, (student_id,))

        rows = cursor.fetchall()

        return [
            dict(row)
            for row in rows
        ]

    # =========================================================
    # GET REGISTERED COURSES
    # =========================================================

    def get_registered_courses(
        self,
        student_id
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT
                c.course_code,
                c.course_name,
                c.credits,
                c.category,
                sc.grade,
                sc.status,
                sc.semester

            FROM student_courses sc

            JOIN courses c
                ON sc.course_id = c.course_id

            WHERE sc.student_id = ?
              AND sc.status = 'Registered'
              AND sc.semester = 'Current Semester'

            ORDER BY c.course_code
        """, (student_id,))

        rows = cursor.fetchall()

        return [
            dict(row)
            for row in rows
        ]

    # =========================================================
    # ADD TASK
    # =========================================================

    def add_task(
        self,
        student_id,
        title,
        course_code=None,
        due_date=None
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            INSERT INTO tasks (
                student_id,
                title,
                course_code,
                due_date,
                status
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            student_id,
            title,
            course_code,
            due_date,
            "Pending"
        ))

        self.conn.commit()

        return True, "Task added successfully."

    # =========================================================
    # GET ALL TASKS
    # =========================================================

    def get_all_tasks(
        self,
        student_id
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT
                task_id,
                title,
                course_code,
                due_date,
                status

            FROM tasks

            WHERE student_id = ?

            ORDER BY task_id DESC
        """, (student_id,))

        rows = cursor.fetchall()

        return [
            dict(row)
            for row in rows
        ]

    # =========================================================
    # MARK TASK AS DONE
    # =========================================================

    def mark_task_done(
        self,
        student_id,
        task_id
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            UPDATE tasks
            SET status = 'Done'
            WHERE task_id = ?
              AND student_id = ?
        """, (
            task_id,
            student_id
        ))

        self.conn.commit()

        if cursor.rowcount == 0:
            return False, "Task not found."

        return True, "Task marked as done."

    # =========================================================
    # DELETE ONE TASK
    # =========================================================

    def delete_task(
        self,
        student_id,
        task_id
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            DELETE FROM tasks
            WHERE task_id = ?
              AND student_id = ?
        """, (
            task_id,
            student_id
        ))

        self.conn.commit()

        if cursor.rowcount == 0:
            return False, "Task not found."

        return True, "Task deleted successfully."

    # =========================================================
    # DELETE ALL TASKS
    # =========================================================

    def delete_all_tasks(
        self,
        student_id
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            DELETE FROM tasks
            WHERE student_id = ?
        """, (student_id,))

        self.conn.commit()

        return True, "All tasks deleted."

    # =========================================================
    # ELECTIVE SLOTS
    # =========================================================

    def create_elective_slots(
        self,
        student_id
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM elective_slots
            WHERE student_id = ?
        """, (student_id,))

        count = cursor.fetchone()[0]

        if count > 0:
            return

        # Five Technical Elective slots
        for i in range(1, 6):

            cursor.execute("""
                INSERT INTO elective_slots (
                    student_id,
                    slot_type,
                    slot_number,
                    course_code
                )
                VALUES (?, ?, ?, ?)
            """, (
                student_id,
                "Technical Elective",
                i,
                None
            ))

        # One Free Science Elective slot
        cursor.execute("""
            INSERT INTO elective_slots (
                student_id,
                slot_type,
                slot_number,
                course_code
            )
            VALUES (?, ?, ?, ?)
        """, (
            student_id,
            "Free Science Elective",
            1,
            None
        ))

        self.conn.commit()

    # =========================================================
    # GET ELECTIVE SLOTS
    # =========================================================

    def get_elective_slots(
        self,
        student_id
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT
                slot_id,
                slot_type,
                slot_number,
                course_code

            FROM elective_slots

            WHERE student_id = ?

            ORDER BY
                slot_type,
                slot_number
        """, (student_id,))

        rows = cursor.fetchall()

        return [
            dict(row)
            for row in rows
        ]