class Student:

    def __init__(
        self,
        student_id,
        name,
        email,
        major,
        database
    ):

        self.student_id = student_id
        self.name = name
        self.email = email
        self.major = major
        self.database = database

    # ---------------------------------------------------------
    # PROFILE
    # ---------------------------------------------------------

    def refresh(self):

        student = self.database.get_student(
            self.student_id
        )

        if student:

            self.name = student["name"]
            self.email = student["email"]
            self.major = student["major"]

    def update_profile(
        self,
        name,
        email,
        major
    ):

        success, message = self.database.update_student(
            self.student_id,
            name,
            email,
            major
        )

        if success:
            self.refresh()

        return success, message

    def change_password(
        self,
        old_password,
        new_password
    ):

        return self.database.change_password(
            self.student_id,
            old_password,
            new_password
        )

    # ---------------------------------------------------------
    # COURSES
    # ---------------------------------------------------------

    def register_course(self, course_code):

        return self.database.register_course(
            self.student_id,
            course_code
        )

    def drop_course(self, course_code):

        return self.database.drop_course(
            self.student_id,
            course_code
        )

    def withdraw_course(self, course_code):

        return self.database.withdraw_course(
            self.student_id,
            course_code
        )

    # ---------------------------------------------------------
    # TASKS
    # ---------------------------------------------------------

    def add_task(
        self,
        title,
        course_code=None,
        due_date=None
    ):

        return self.database.add_task(
            self.student_id,
            title,
            course_code,
            due_date
        )