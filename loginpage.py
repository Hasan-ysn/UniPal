import tkinter as tk
from tkinter import ttk, messagebox

from database import Database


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
# DATABASE
# ---------------------------------------------------------

db = Database()
db.connect()
db.create_tables()


# ---------------------------------------------------------
# MAIN LOGIN WINDOW
# ---------------------------------------------------------

login_window = tk.Tk()

login_window.title("UniPal - Login")
login_window.geometry("1200x560")
login_window.resizable(False, False)
login_window.configure(bg=lightWhite)

try:
    login_window.iconbitmap("minimal_icon.ico")
except:
    pass


# ---------------------------------------------------------
# LOAD LOGO / SPLASH ASSET
# ---------------------------------------------------------

try:

    splash_image = tk.PhotoImage(
        file="splash screen.png"
    )

    # Resize if the image is too large
    width = splash_image.width()
    height = splash_image.height()

    scale = max(
        1,
        width // 450,
        height // 350
    )

    if scale > 1:
        splash_image = splash_image.subsample(
            scale,
            scale
        )

except Exception:
    splash_image = None


# ---------------------------------------------------------
# LEFT SIDE
# ---------------------------------------------------------

left_frame = tk.Frame(
    login_window,
    bg=deepBlue,
    width=700
)

left_frame.pack(
    side="left",
    fill="y"
)

left_frame.pack_propagate(False)


if splash_image:

    image_label = tk.Label(
        left_frame,
        image=splash_image,
        bg=deepBlue
    )

    image_label.pack(
        pady=(70, 25)
    )


title_label = tk.Label(
    left_frame,
    text="UniPal",
    font=("Segoe UI", 30, "bold"),
    fg="white",
    bg=deepBlue
)

title_label.pack()


subtitle_label = tk.Label(
    left_frame,
    text="Your University Companion",
    font=("Segoe UI", 12),
    fg=softYellow,
    bg=deepBlue
)

subtitle_label.pack(
    pady=(5, 0)
)


# ---------------------------------------------------------
# RIGHT SIDE
# ---------------------------------------------------------

right_frame = tk.Frame(
    login_window,
    bg=lightWhite
)

right_frame.pack(
    side="right",
    fill="both",
    expand=True
)


login_container = tk.Frame(
    right_frame,
    bg=lightWhite
)

login_container.place(
    relx=0.5,
    rely=0.5,
    anchor="center"
)


tk.Label(
    login_container,
    text="Welcome Back",
    font=("Segoe UI", 26, "bold"),
    fg=deepBlue,
    bg=lightWhite
).pack(
    pady=(0, 5)
)


tk.Label(
    login_container,
    text="Sign in to continue to UniPal",
    font=("Segoe UI", 11),
    fg="#667085",
    bg=lightWhite
).pack(
    pady=(0, 30)
)


# ---------------------------------------------------------
# IDENTIFIER
# ---------------------------------------------------------

tk.Label(
    login_container,
    text="Student ID or Email",
    font=("Segoe UI", 10, "bold"),
    fg=deepBlue,
    bg=lightWhite,
    anchor="w"
).pack(
    fill="x"
)


identifier_entry = tk.Entry(
    login_container,
    font=("Segoe UI", 12),
    width=30,
    relief="solid",
    bd=1
)

identifier_entry.pack(
    ipady=8,
    pady=(6, 18)
)


# ---------------------------------------------------------
# PASSWORD
# ---------------------------------------------------------

tk.Label(
    login_container,
    text="Password",
    font=("Segoe UI", 10, "bold"),
    fg=deepBlue,
    bg=lightWhite,
    anchor="w"
).pack(
    fill="x"
)


password_entry = tk.Entry(
    login_container,
    font=("Segoe UI", 12),
    width=30,
    show="•",
    relief="solid",
    bd=1
)

password_entry.pack(
    ipady=8,
    pady=(6, 25)
)


# ---------------------------------------------------------
# LOGIN FUNCTION
# ---------------------------------------------------------

def login():

    identifier = identifier_entry.get().strip()
    password = password_entry.get()

    if not identifier or not password:

        messagebox.showwarning(
            "Missing Information",
            "Please enter your Student ID/email and password."
        )

        return

    student = db.login(
        identifier,
        password
    )

    if not student:

        messagebox.showerror(
            "Login Failed",
            "Incorrect Student ID/email or password."
        )

        return

    # Close login
    login_window.destroy()

    # Start main application
    import frontend

    frontend.start_app(student)


# ---------------------------------------------------------
# LOGIN BUTTON
# ---------------------------------------------------------

login_button = tk.Button(
    login_container,
    text="LOGIN",
    font=("Segoe UI", 11, "bold"),
    bg=warmYellow,
    fg=deepBlue,
    activebackground=softYellow,
    activeforeground=deepBlue,
    relief="flat",
    cursor="hand2",
    width=28,
    pady=10,
    command=login
)

login_button.pack()


# ---------------------------------------------------------
# SIGNUP
# ---------------------------------------------------------

signup_text = tk.Frame(
    login_container,
    bg=lightWhite
)

signup_text.pack(
    pady=(25, 0)
)


tk.Label(
    signup_text,
    text="Don't have an account?",
    font=("Segoe UI", 10),
    fg="#667085",
    bg=lightWhite
).pack(
    side="left"
)


# ---------------------------------------------------------
# SIGNUP WINDOW
# ---------------------------------------------------------

def open_signup():

    signup_window = tk.Toplevel(login_window)

    signup_window.title("UniPal - Create Account")
    signup_window.geometry("520x650")
    signup_window.resizable(False, False)
    signup_window.configure(bg=lightWhite)

    try:
        signup_window.iconbitmap("minimal_icon.ico")
    except:
        pass

    container = tk.Frame(
        signup_window,
        bg=lightWhite
    )

    container.pack(
        fill="both",
        expand=True,
        padx=55,
        pady=30
    )

    tk.Label(
        container,
        text="Create Your UniPal Account",
        font=("Segoe UI", 22, "bold"),
        fg=deepBlue,
        bg=lightWhite
    ).pack(
        pady=(0, 5)
    )

    tk.Label(
        container,
        text="Enter your university information",
        font=("Segoe UI", 10),
        fg="#667085",
        bg=lightWhite
    ).pack(
        pady=(0, 25)
    )

    # -------------------------
    # Helper
    # -------------------------

    def create_field(label_text):

        tk.Label(
            container,
            text=label_text,
            font=("Segoe UI", 10, "bold"),
            fg=deepBlue,
            bg=lightWhite,
            anchor="w"
        ).pack(fill="x")

        entry = tk.Entry(
            container,
            font=("Segoe UI", 11),
            relief="solid",
            bd=1
        )

        entry.pack(
            fill="x",
            ipady=6,
            pady=(5, 14)
        )

        return entry

    student_id_entry = create_field("Student ID")

    email_entry = create_field("Email")

    name_entry = create_field("Full Name")

    password_entry_signup = tk.Entry(
        container,
        font=("Segoe UI", 11),
        show="•",
        relief="solid",
        bd=1
    )

    tk.Label(
        container,
        text="Password",
        font=("Segoe UI", 10, "bold"),
        fg=deepBlue,
        bg=lightWhite,
        anchor="w"
    ).pack(fill="x")

    password_entry_signup.pack(
        fill="x",
        ipady=6,
        pady=(5, 14)
    )

    # -------------------------
    # MAJOR
    # -------------------------

    tk.Label(
        container,
        text="Major",
        font=("Segoe UI", 10, "bold"),
        fg=deepBlue,
        bg=lightWhite,
        anchor="w"
    ).pack(fill="x")

    major_var = tk.StringVar()

    major_dropdown = ttk.Combobox(
        container,
        textvariable=major_var,
        state="readonly",
        font=("Segoe UI", 11),
        values=[
            "COE - Computer Engineering",
            "EE - Electrical Engineering",
            "ME - Mechanical Engineering",
            "CE - Civil Engineering",
            "CS - Computer Science"
        ]
    )

    major_dropdown.pack(
        fill="x",
        ipady=5,
        pady=(5, 25)
    )

    # -------------------------
    # CREATE ACCOUNT
    # -------------------------

    def create_account():

        student_id = student_id_entry.get().strip()
        email = email_entry.get().strip()
        name = name_entry.get().strip()
        password = password_entry_signup.get()
        major = major_var.get()

        if not all([
            student_id,
            email,
            name,
            password,
            major
        ]):

            messagebox.showwarning(
                "Missing Information",
                "Please fill in all fields.",
                parent=signup_window
            )

            return

        if len(password) < 6:

            messagebox.showwarning(
                "Weak Password",
                "Password must contain at least 6 characters.",
                parent=signup_window
            )

            return

        success, message = db.create_student(
            student_id,
            email,
            name,
            password,
            major
        )

        if not success:

            messagebox.showerror(
                "Account Creation Failed",
                message,
                parent=signup_window
            )

            return

        messagebox.showinfo(
            "Account Created",
            "Your account has been created successfully.\n\n"
            "Please return to the login page and log in manually.",
            parent=signup_window
        )

        signup_window.destroy()

    tk.Button(
        container,
        text="CREATE ACCOUNT",
        font=("Segoe UI", 10, "bold"),
        bg=warmYellow,
        fg=deepBlue,
        activebackground=softYellow,
        relief="flat",
        cursor="hand2",
        width=30,
        pady=9,
        command=create_account
    ).pack()


signup_button = tk.Button(
    signup_text,
    text="Create Account",
    font=("Segoe UI", 10, "bold"),
    fg=royalBlue,
    bg=lightWhite,
    activeforeground=deepBlue,
    activebackground=lightWhite,
    relief="flat",
    cursor="hand2",
    bd=0,
    command=open_signup
)

signup_button.pack(
    side="left",
    padx=(5, 0)
)


# ENTER KEY
login_window.bind(
    "<Return>",
    lambda event: login()
)


identifier_entry.focus()


# ---------------------------------------------------------
# CLOSE
# ---------------------------------------------------------

def close_login():

    db.close()
    login_window.destroy()


login_window.protocol(
    "WM_DELETE_WINDOW",
    close_login
)


login_window.mainloop()