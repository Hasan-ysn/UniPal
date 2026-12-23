import tkinter as tk
from tkinter import ttk, messagebox

from database import Database
from student import Student


# ---------------------------------------------------------
# COLORS
# ---------------------------------------------------------

deepBlue = "#0d1b2a"
navyBlue = "#1b263b"
royalBlue = "#274c77"
warmYellow = "#ffc107"
softYellow = "#ffd966"
lightWhite = "#f8fafc"


# ---------------------------------------------------------
# APPLICATION
# ---------------------------------------------------------

def start_app(student_data):

    db = Database()
    db.connect()
    db.create_tables()

    student = Student(
        student_data["student_id"],
        student_data["name"],
        student_data["email"],
        student_data["major"],
        db
    )

    window = tk.Tk()

    window.title("UniPal")
    window.geometry("1300x700")
    window.resizable(False, False)
    window.configure(bg=lightWhite)

    try:
        window.iconbitmap("minimal_icon.ico")
    except Exception:
        pass

    # -----------------------------------------------------
    # HEADER
    # -----------------------------------------------------

    header = tk.Frame(
        window,
        bg=deepBlue,
        height=150
    )

    header.pack(
        fill="x"
    )

    header.pack_propagate(False)

    # -----------------------------------------------------
    # SPLASH SCREEN / LOGO
    # -----------------------------------------------------

    try:

        logo_image = tk.PhotoImage(
            file="splash screen.png"
        )

        original_width = logo_image.width()
        original_height = logo_image.height()

        # Make logo larger while keeping aspect ratio
        target_width = 300
        target_height = 300

        scale_x = max(1, original_width // target_width)
        scale_y = max(1, original_height // target_height)

        scale = max(scale_x, scale_y)

        if scale > 1:
            logo_image = logo_image.subsample(
                scale,
                scale
            )

        logo_label = tk.Label(
            header,
            image=logo_image,
            bg=deepBlue
        )

        logo_label.image = logo_image

        # Center logo in header
        logo_label.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

    except Exception:

        tk.Label(
            header,
            text="UniPal",
            font=("Segoe UI", 27, "bold"),
            fg="white",
            bg=deepBlue
        ).place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

    # -----------------------------------------------------
    # MAIN AREA
    # -----------------------------------------------------

    main_area = tk.Frame(
        window,
        bg=lightWhite
    )

    main_area.pack(
        fill="both",
        expand=True
    )

    # -----------------------------------------------------
    # SIDEBAR
    # -----------------------------------------------------

    sidebar = tk.Frame(
        main_area,
        bg=lightWhite,
        width=190
    )

    sidebar.pack(
        side="left",
        fill="y"
    )

    sidebar.pack_propagate(False)

    # -----------------------------------------------------
    # YELLOW DIVIDER
    # -----------------------------------------------------

    tk.Frame(
        main_area,
        bg=warmYellow,
        width=5
    ).pack(
        side="left",
        fill="y"
    )

    # -----------------------------------------------------
    # CONTENT
    # -----------------------------------------------------

    content = tk.Frame(
        main_area,
        bg=lightWhite
    )

    content.pack(
        side="left",
        fill="both",
        expand=True
    )

    # -----------------------------------------------------
    # PAGE SYSTEM
    # -----------------------------------------------------

    pages = {}

    def create_page():

        page = tk.Frame(
            content,
            bg=lightWhite
        )

        page.place(
            x=0,
            y=0,
            relwidth=1,
            relheight=1
        )

        pages[len(pages)] = page

        return page

    dashboard_page = create_page()
    courses_page = create_page()
    tasks_page = create_page()
    pomodoro_page = create_page()
    profile_page = create_page()

    # -----------------------------------------------------
    # SIDEBAR BUTTONS
    # -----------------------------------------------------

    sidebar_buttons = []

    def select_tab(selected_button):

        for button in sidebar_buttons:

            if button == selected_button:

                button.config(
                    bg=warmYellow,
                    fg=deepBlue
                )

            else:

                button.config(
                    bg=lightWhite,
                    fg=deepBlue
                )

    def on_button_enter(button):

        # Don't change selected button
        if button in sidebar_buttons:

            current_color = button.cget("bg")

            if current_color != warmYellow:

                button.config(
                    bg=royalBlue,
                    fg="white"
                )

    def on_button_leave(button):

        # Selected button stays yellow
        if button.cget("bg") != warmYellow:

            button.config(
                bg=lightWhite,
                fg=deepBlue
            )

    def sidebar_button(text, command):

        button = tk.Button(
            sidebar,
            text=text,
            font=("Segoe UI", 11, "bold"),
            bg=lightWhite,
            fg=deepBlue,
            activebackground=royalBlue,
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            anchor="w",
            padx=25,
            pady=13
        )

        button.pack(
            fill="x",
            pady=2
        )

        # Normal click command
        button.config(
            command=lambda: command(button)
        )

        # Hover system
        button.bind(
            "<Enter>",
            lambda event: on_button_enter(button)
        )

        button.bind(
            "<Leave>",
            lambda event: on_button_leave(button)
        )

        sidebar_buttons.append(button)

        return button

    # -----------------------------------------------------
    # DASHBOARD
    # -----------------------------------------------------

    tk.Label(
        dashboard_page,
        text="Dashboard",
        font=("Segoe UI", 25, "bold"),
        fg=deepBlue,
        bg=lightWhite
    ).pack(
        anchor="w",
        padx=35,
        pady=(30, 5)
    )

    welcome_label = tk.Label(
        dashboard_page,
        text=f"Welcome back, {student.name}",
        font=("Segoe UI", 12),
        fg="#667085",
        bg=lightWhite
    )

    welcome_label.pack(
        anchor="w",
        padx=35
    )

    # -----------------------------------------------------
    # DASHBOARD CONTROLS
    # -----------------------------------------------------

    controls = tk.Frame(
        dashboard_page,
        bg=lightWhite
    )

    controls.pack(
        anchor="w",
        padx=35,
        pady=25
    )

    # -----------------------------------------------------
    # REGISTER
    # -----------------------------------------------------

    register_frame = tk.Frame(
        controls,
        bg=lightWhite
    )

    register_frame.pack(
        side="left",
        padx=(0, 12)
    )

    tk.Label(
        register_frame,
        text="Register Course",
        font=("Segoe UI", 9, "bold"),
        bg=lightWhite,
        fg=deepBlue
    ).pack()

    register_entry = tk.Entry(
        register_frame,
        width=14,
        font=("Segoe UI", 10)
    )

    register_entry.pack(
        pady=5
    )

    # -----------------------------------------------------
    # DROP
    # -----------------------------------------------------

    drop_frame = tk.Frame(
        controls,
        bg=lightWhite
    )

    drop_frame.pack(
        side="left",
        padx=12
    )

    tk.Label(
        drop_frame,
        text="Drop Course",
        font=("Segoe UI", 9, "bold"),
        bg=lightWhite,
        fg=deepBlue
    ).pack()

    drop_entry = tk.Entry(
        drop_frame,
        width=14,
        font=("Segoe UI", 10)
    )

    drop_entry.pack(
        pady=5
    )

    # -----------------------------------------------------
    # WITHDRAW
    # -----------------------------------------------------

    withdraw_frame = tk.Frame(
        controls,
        bg=lightWhite
    )

    withdraw_frame.pack(
        side="left",
        padx=12
    )

    tk.Label(
        withdraw_frame,
        text="Withdraw Course",
        font=("Segoe UI", 9, "bold"),
        bg=lightWhite,
        fg=deepBlue
    ).pack()

    withdraw_entry = tk.Entry(
        withdraw_frame,
        width=14,
        font=("Segoe UI", 10)
    )

    withdraw_entry.pack(
        pady=5
    )

    # -----------------------------------------------------
    # ADD TASK
    # -----------------------------------------------------

    task_frame = tk.Frame(
        controls,
        bg=lightWhite
    )

    task_frame.pack(
        side="left",
        padx=12
    )

    tk.Label(
        task_frame,
        text="Add Task",
        font=("Segoe UI", 9, "bold"),
        bg=lightWhite,
        fg=deepBlue
    ).pack()

    task_entry = tk.Entry(
        task_frame,
        width=18,
        font=("Segoe UI", 10)
    )

    task_entry.pack(
        pady=5
    )

    # -----------------------------------------------------
    # REFRESH FUNCTIONS
    # -----------------------------------------------------

    def refresh_dashboard():

        try:

            for item in dashboard_tree.get_children():
                dashboard_tree.delete(item)

            rows = db.get_registered_courses(
                student.student_id
            )

            for row in rows:

                dashboard_tree.insert(
                    "",
                    "end",
                    values=(
                        row["course_code"],
                        row["course_name"],
                        row["credits"],
                        row["category"]
                    )
                )

        except Exception as error:

            messagebox.showerror(
                "Dashboard Error",
                f"Could not load registered courses.\n\n{error}"
            )

    def refresh_courses():

        try:

            for item in courses_tree.get_children():
                courses_tree.delete(item)

            rows = db.get_all_courses_with_student_info(
                student.student_id
            )

            for row in rows:

                courses_tree.insert(
                    "",
                    "end",
                    values=(
                        row["course_code"],
                        row["course_name"],
                        row["credits"],
                        row["category"],
                        row["grade"] or "",
                        row["status"] or ""
                    )
                )

        except Exception as error:

            messagebox.showerror(
                "Courses Error",
                f"Could not load courses.\n\n{error}"
            )

    def refresh_tasks():

        try:

            for item in tasks_tree.get_children():
                tasks_tree.delete(item)

            rows = db.get_all_tasks(
                student.student_id
            )

            for row in rows:

                tasks_tree.insert(
                    "",
                    "end",
                    values=(
                        row["task_id"],
                        row["title"],
                        row["course_code"] or "",
                        row["due_date"] or "",
                        row["status"]
                    )
                )

        except Exception as error:

            messagebox.showerror(
                "Tasks Error",
                f"Could not load tasks.\n\n{error}"
            )

    # -----------------------------------------------------
    # REGISTER FUNCTION
    # -----------------------------------------------------

    def register():

        code = register_entry.get().strip().upper()

        if not code:

            messagebox.showwarning(
                "Register Course",
                "Please enter a course code."
            )

            register_entry.focus()

            return

        try:

            success, message = student.register_course(
                code
            )

            if success:

                messagebox.showinfo(
                    "Register Course",
                    message
                )

                register_entry.delete(
                    0,
                    tk.END
                )

                refresh_dashboard()
                refresh_courses()

            else:

                messagebox.showerror(
                    "Register Course",
                    message
                )

        except Exception as error:

            messagebox.showerror(
                "Register Course",
                f"Could not register the course.\n\n{error}"
            )

    # -----------------------------------------------------
    # DROP FUNCTION
    # -----------------------------------------------------

    def drop():

        code = drop_entry.get().strip().upper()

        if not code:

            messagebox.showwarning(
                "Drop Course",
                "Please enter a course code."
            )

            drop_entry.focus()

            return

        try:

            success, message = student.drop_course(
                code
            )

            if success:

                messagebox.showinfo(
                    "Drop Course",
                    message
                )

                drop_entry.delete(
                    0,
                    tk.END
                )

                refresh_dashboard()
                refresh_courses()

            else:

                messagebox.showerror(
                    "Drop Course",
                    message
                )

        except Exception as error:

            messagebox.showerror(
                "Drop Course",
                f"Could not drop the course.\n\n{error}"
            )

    # -----------------------------------------------------
    # WITHDRAW FUNCTION
    # -----------------------------------------------------

    def withdraw():

        code = withdraw_entry.get().strip().upper()

        if not code:

            messagebox.showwarning(
                "Withdraw Course",
                "Please enter a course code."
            )

            withdraw_entry.focus()

            return

        try:

            success, message = student.withdraw_course(
                code
            )

            if success:

                messagebox.showinfo(
                    "Withdraw Course",
                    message
                )

                withdraw_entry.delete(
                    0,
                    tk.END
                )

                refresh_dashboard()
                refresh_courses()

            else:

                messagebox.showerror(
                    "Withdraw Course",
                    message
                )

        except Exception as error:

            messagebox.showerror(
                "Withdraw Course",
                f"Could not withdraw from the course.\n\n{error}"
            )

    # -----------------------------------------------------
    # ADD TASK FUNCTION
    # -----------------------------------------------------

    def add_task():

        title = task_entry.get().strip()

        if not title:

            messagebox.showwarning(
                "Add Task",
                "Enter a task title."
            )

            task_entry.focus()

            return

        try:

            success, message = student.add_task(
                title
            )

            if success is False:

                messagebox.showerror(
                    "Add Task",
                    message
                )

                return

            messagebox.showinfo(
                "Add Task",
                "Task added successfully."
            )

            task_entry.delete(
                0,
                tk.END
            )

            refresh_tasks()

        except Exception as error:

            messagebox.showerror(
                "Add Task",
                f"Could not add the task.\n\n{error}"
            )

    # -----------------------------------------------------
    # MARK TASK AS DONE
    # -----------------------------------------------------

    def mark_task_done():

        selected = tasks_tree.selection()

        if not selected:

            messagebox.showwarning(
                "Mark as Done",
                "Please select a task first."
            )

            return

        item = tasks_tree.item(
            selected[0]
        )

        task_id = item["values"][0]

        try:

            cursor = db.conn.cursor()

            cursor.execute(
                """
                UPDATE tasks
                SET status = 'Done'
                WHERE task_id = ?
                AND student_id = ?
                """,
                (
                    task_id,
                    student.student_id
                )
            )

            db.conn.commit()

            if cursor.rowcount > 0:

                refresh_tasks()

            else:

                messagebox.showerror(
                    "Mark as Done",
                    "Could not update the selected task."
                )

        except Exception as error:

            messagebox.showerror(
                "Mark as Done",
                f"Could not mark the task as done.\n\n{error}"
            )

    # -----------------------------------------------------
    # DELETE ALL TASKS
    # -----------------------------------------------------

    def delete_all_tasks():

        rows = tasks_tree.get_children()

        if not rows:

            messagebox.showinfo(
                "Delete Tasks",
                "There are no tasks to delete."
            )

            return

        confirm = messagebox.askyesno(
            "Delete All Tasks",
            "Are you sure you want to delete ALL your tasks?\n\n"
            "This action cannot be undone."
        )

        if not confirm:
            return

        try:

            cursor = db.conn.cursor()

            cursor.execute(
                """
                DELETE FROM tasks
                WHERE student_id = ?
                """,
                (
                    student.student_id,
                )
            )

            db.conn.commit()

            refresh_tasks()

            messagebox.showinfo(
                "Delete Tasks",
                "All tasks have been deleted."
            )

        except Exception as error:

            messagebox.showerror(
                "Delete Tasks",
                f"Could not delete the tasks.\n\n{error}"
            )

    # -----------------------------------------------------
    # CONTROL BUTTONS
    # -----------------------------------------------------

    tk.Button(
        register_frame,
        text="Register",
        font=("Segoe UI", 9, "bold"),
        bg=warmYellow,
        fg=deepBlue,
        activebackground=softYellow,
        activeforeground=deepBlue,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=12,
        pady=5,
        command=register
    ).pack()

    tk.Button(
        drop_frame,
        text="Drop",
        font=("Segoe UI", 9, "bold"),
        bg=warmYellow,
        fg=deepBlue,
        activebackground=softYellow,
        activeforeground=deepBlue,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=12,
        pady=5,
        command=drop
    ).pack()

    tk.Button(
        withdraw_frame,
        text="Withdraw",
        font=("Segoe UI", 9, "bold"),
        bg=warmYellow,
        fg=deepBlue,
        activebackground=softYellow,
        activeforeground=deepBlue,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=12,
        pady=5,
        command=withdraw
    ).pack()

    tk.Button(
        task_frame,
        text="Add Task",
        font=("Segoe UI", 9, "bold"),
        bg=warmYellow,
        fg=deepBlue,
        activebackground=softYellow,
        activeforeground=deepBlue,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=12,
        pady=5,
        command=add_task
    ).pack()

    # -----------------------------------------------------
    # REGISTERED COURSES
    # -----------------------------------------------------

    tk.Label(
        dashboard_page,
        text="Registered Courses This Semester",
        font=("Segoe UI", 18, "bold"),
        fg=deepBlue,
        bg=lightWhite
    ).pack(
        anchor="w",
        padx=35,
        pady=(5, 10)
    )

    dashboard_tree_frame = tk.Frame(
        dashboard_page,
        bg=lightWhite
    )

    dashboard_tree_frame.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=(0, 30)
    )

    dashboard_tree = ttk.Treeview(
        dashboard_tree_frame,
        columns=(
            "code",
            "name",
            "credits",
            "category"
        ),
        show="headings",
        height=12
    )

    dashboard_tree.heading(
        "code",
        text="Code"
    )

    dashboard_tree.heading(
        "name",
        text="Course"
    )

    dashboard_tree.heading(
        "credits",
        text="Credits"
    )

    dashboard_tree.heading(
        "category",
        text="Category"
    )

    dashboard_tree.column(
        "code",
        width=100
    )

    dashboard_tree.column(
        "name",
        width=390
    )

    dashboard_tree.column(
        "credits",
        width=80,
        anchor="center"
    )

    dashboard_tree.column(
        "category",
        width=180
    )

    dashboard_tree.pack(
        fill="both",
        expand=True
    )

    # -----------------------------------------------------
    # COURSES PAGE
    # -----------------------------------------------------

    tk.Label(
        courses_page,
        text="Courses",
        font=("Segoe UI", 25, "bold"),
        fg=deepBlue,
        bg=lightWhite
    ).pack(
        anchor="w",
        padx=35,
        pady=(30, 20)
    )

    courses_tree_frame = tk.Frame(
        courses_page,
        bg=lightWhite
    )

    courses_tree_frame.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=(0, 30)
    )

    courses_tree = ttk.Treeview(
        courses_tree_frame,
        columns=(
            "code",
            "name",
            "credits",
            "category",
            "grade",
            "status"
        ),
        show="headings"
    )

    for column, heading in [
        ("code", "Code"),
        ("name", "Course"),
        ("credits", "Credits"),
        ("category", "Category"),
        ("grade", "Grade"),
        ("status", "Status")
    ]:

        courses_tree.heading(
            column,
            text=heading
        )

    courses_tree.column(
        "code",
        width=100
    )

    courses_tree.column(
        "name",
        width=390
    )

    courses_tree.column(
        "credits",
        width=80,
        anchor="center"
    )

    courses_tree.column(
        "category",
        width=180
    )

    courses_tree.column(
        "grade",
        width=80,
        anchor="center"
    )

    courses_tree.column(
        "status",
        width=110,
        anchor="center"
    )

    courses_tree.pack(
        fill="both",
        expand=True
    )

    # -----------------------------------------------------
    # TASK PAGE
    # -----------------------------------------------------

    tk.Label(
        tasks_page,
        text="Tasks",
        font=("Segoe UI", 25, "bold"),
        fg=deepBlue,
        bg=lightWhite
    ).pack(
        anchor="w",
        padx=35,
        pady=(30, 20)
    )

    tasks_tree_frame = tk.Frame(
        tasks_page,
        bg=lightWhite
    )

    tasks_tree_frame.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=(0, 10)
    )

    tasks_tree = ttk.Treeview(
        tasks_tree_frame,
        columns=(
            "id",
            "task",
            "course",
            "due",
            "status"
        ),
        show="headings"
    )

    tasks_tree.heading(
        "id",
        text=""
    )

    tasks_tree.heading(
        "task",
        text="Task"
    )

    tasks_tree.heading(
        "course",
        text="Course"
    )

    tasks_tree.heading(
        "due",
        text="Due Date"
    )

    tasks_tree.heading(
        "status",
        text="Status"
    )

    # Hidden task ID
    tasks_tree.column(
        "id",
        width=0,
        stretch=False
    )

    tasks_tree.column(
        "task",
        width=400
    )

    tasks_tree.column(
        "course",
        width=120,
        anchor="center"
    )

    tasks_tree.column(
        "due",
        width=150,
        anchor="center"
    )

    tasks_tree.column(
        "status",
        width=120,
        anchor="center"
    )

    tasks_tree.pack(
        fill="both",
        expand=True
    )

    # -----------------------------------------------------
    # TASK BUTTONS
    # -----------------------------------------------------

    task_buttons = tk.Frame(
        tasks_page,
        bg=lightWhite
    )

    task_buttons.pack(
        fill="x",
        padx=35,
        pady=(0, 20)
    )

    tk.Button(
        task_buttons,
        text="✓ Mark as Done",
        font=("Segoe UI", 10, "bold"),
        bg=warmYellow,
        fg=deepBlue,
        activebackground=softYellow,
        activeforeground=deepBlue,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=15,
        pady=8,
        command=mark_task_done
    ).pack(
        side="left"
    )

    tk.Button(
        task_buttons,
        text="Delete All Tasks",
        font=("Segoe UI", 10, "bold"),
        bg=deepBlue,
        fg="white",
        activebackground=royalBlue,
        activeforeground="white",
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=15,
        pady=8,
        command=delete_all_tasks
    ).pack(
        side="left",
        padx=(10, 0)
    )

    # -----------------------------------------------------
    # POMODORO
    # -----------------------------------------------------

    tk.Label(
        pomodoro_page,
        text="Pomodoro",
        font=("Segoe UI", 25, "bold"),
        fg=deepBlue,
        bg=lightWhite
    ).pack(
        anchor="w",
        padx=35,
        pady=30
    )

    tk.Label(
        pomodoro_page,
        text="Coming soon",
        font=("Segoe UI", 14),
        fg="#667085",
        bg=lightWhite
    ).pack()

    # -----------------------------------------------------
    # PROFILE PAGE
    # -----------------------------------------------------

    tk.Label(
        profile_page,
        text="Profile",
        font=("Segoe UI", 25, "bold"),
        fg=deepBlue,
        bg=lightWhite
    ).pack(
        anchor="w",
        padx=35,
        pady=(30, 20)
    )

    profile_card = tk.Frame(
        profile_page,
        bg="white",
        bd=1,
        relief="solid"
    )

    profile_card.pack(
        anchor="w",
        padx=35,
        fill="x",
        ipadx=20,
        ipady=20
    )

    profile_name = tk.Label(
        profile_card,
        text="",
        font=("Segoe UI", 20, "bold"),
        fg=deepBlue,
        bg="white"
    )

    profile_name.pack(
        anchor="w",
        padx=25,
        pady=(20, 5)
    )

    profile_fields = {}

    for field in [
        "Student ID",
        "Email",
        "Major"
    ]:

        label = tk.Label(
            profile_card,
            text="",
            font=("Segoe UI", 11),
            fg="#475467",
            bg="white"
        )

        label.pack(
            anchor="w",
            padx=25,
            pady=4
        )

        profile_fields[field] = label

    # -----------------------------------------------------
    # CHANGE PASSWORD
    # -----------------------------------------------------

    def open_change_password():

        password_window = tk.Toplevel(window)

        password_window.title(
            "Change Password"
        )

        password_window.geometry(
            "420x400"
        )

        password_window.resizable(
            False,
            False
        )

        password_window.configure(
            bg=lightWhite
        )

        container = tk.Frame(
            password_window,
            bg=lightWhite
        )

        container.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=30
        )

        tk.Label(
            container,
            text="Change Password",
            font=("Segoe UI", 20, "bold"),
            fg=deepBlue,
            bg=lightWhite
        ).pack(
            pady=(0, 25)
        )

        def password_field(text):

            tk.Label(
                container,
                text=text,
                font=("Segoe UI", 10, "bold"),
                fg=deepBlue,
                bg=lightWhite,
                anchor="w"
            ).pack(
                fill="x"
            )

            entry = tk.Entry(
                container,
                show="•",
                font=("Segoe UI", 11),
                relief="solid",
                bd=1
            )

            entry.pack(
                fill="x",
                ipady=6,
                pady=(5, 15)
            )

            return entry

        old_password = password_field(
            "Old Password"
        )

        new_password = password_field(
            "New Password"
        )

        confirm_password = password_field(
            "Confirm New Password"
        )

        def save_password():

            old = old_password.get()
            new = new_password.get()
            confirm = confirm_password.get()

            if not old or not new or not confirm:

                messagebox.showwarning(
                    "Password",
                    "Please fill in all fields.",
                    parent=password_window
                )

                return

            if new != confirm:

                messagebox.showerror(
                    "Password",
                    "New passwords do not match.",
                    parent=password_window
                )

                return

            if len(new) < 6:

                messagebox.showwarning(
                    "Password",
                    "Password must contain at least 6 characters.",
                    parent=password_window
                )

                return

            try:

                success, message = student.change_password(
                    old,
                    new
                )

                if success:

                    messagebox.showinfo(
                        "Password",
                        message,
                        parent=password_window
                    )

                    password_window.destroy()

                else:

                    messagebox.showerror(
                        "Password",
                        message,
                        parent=password_window
                    )

            except Exception as error:

                messagebox.showerror(
                    "Password",
                    f"Could not change password.\n\n{error}",
                    parent=password_window
                )

        tk.Button(
            container,
            text="CHANGE PASSWORD",
            font=("Segoe UI", 10, "bold"),
            bg=warmYellow,
            fg=deepBlue,
            activebackground=softYellow,
            activeforeground=deepBlue,
            relief="flat",
            bd=0,
            pady=8,
            cursor="hand2",
            command=save_password
        ).pack(
            fill="x",
            pady=10
        )

    tk.Button(
        profile_card,
        text="Change Password",
        font=("Segoe UI", 10, "bold"),
        bg=warmYellow,
        fg=deepBlue,
        activebackground=softYellow,
        activeforeground=deepBlue,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=20,
        pady=8,
        command=open_change_password
    ).pack(
        anchor="w",
        padx=25,
        pady=(20, 20)
    )

    # -----------------------------------------------------
    # REFRESH PROFILE
    # -----------------------------------------------------

    def refresh_profile():

        try:

            student.refresh()

            profile_name.config(
                text=student.name
            )

            profile_fields["Student ID"].config(
                text=f"Student ID: {student.student_id}"
            )

            profile_fields["Email"].config(
                text=f"Email: {student.email}"
            )

            profile_fields["Major"].config(
                text=f"Major: {student.major}"
            )

            welcome_label.config(
                text=f"Welcome back, {student.name}"
            )

        except Exception as error:

            messagebox.showerror(
                "Profile Error",
                f"Could not load profile.\n\n{error}"
            )

    # -----------------------------------------------------
    # NAVIGATION
    # -----------------------------------------------------

    def show_dashboard(button):

        select_tab(button)

        refresh_dashboard()

        dashboard_page.lift()

    def show_courses(button):

        select_tab(button)

        refresh_courses()

        courses_page.lift()

    def show_tasks(button):

        select_tab(button)

        refresh_tasks()

        tasks_page.lift()

    def show_pomodoro(button):

        select_tab(button)

        pomodoro_page.lift()

    def show_profile(button):

        select_tab(button)

        refresh_profile()

        profile_page.lift()

    # -----------------------------------------------------
    # SIDEBAR
    # -----------------------------------------------------

    dashboard_button = sidebar_button(
        "Dashboard",
        show_dashboard
    )

    courses_button = sidebar_button(
        "Courses",
        show_courses
    )

    tasks_button = sidebar_button(
        "Tasks",
        show_tasks
    )

    pomodoro_button = sidebar_button(
        "Pomodoro",
        show_pomodoro
    )

    profile_button = sidebar_button(
        "Profile",
        show_profile
    )

    # -----------------------------------------------------
    # INITIAL LOAD
    # -----------------------------------------------------

    refresh_profile()
    refresh_courses()
    refresh_tasks()
    refresh_dashboard()

    dashboard_page.lift()

    select_tab(
        dashboard_button
    )

    # -----------------------------------------------------
    # CLOSE APPLICATION
    # -----------------------------------------------------

    def close_application():

        try:
            db.close()
        except Exception:
            pass

        window.destroy()

    window.protocol(
        "WM_DELETE_WINDOW",
        close_application
    )

    window.mainloop()