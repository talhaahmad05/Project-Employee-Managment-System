import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from app.services.auth import AuthService

class LoginView(ttk.Frame):
    def __init__(self, parent, on_login_success):
        super().__init__(parent)
        self.parent = parent
        self.on_login_success = on_login_success
        self.auth_service = AuthService()

        self.setup_ui()

    def setup_ui(self):
        # Create a container frame to center the login box
        container = ttk.Frame(self)
        container.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Title
        title_label = ttk.Label(container, text="Employee Management System", style="Title.TLabel")
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # Subtitle
        subtitle_label = ttk.Label(container, text="Login to your account", style="Heading.TLabel")
        subtitle_label.grid(row=1, column=0, columnspan=2, pady=(0, 20))

        # Username
        ttk.Label(container, text="Username:").grid(row=2, column=0, sticky=tk.E, padx=5, pady=5)
        self.username_var = tk.StringVar()
        self.username_entry = ttk.Entry(container, textvariable=self.username_var, width=30)
        self.username_entry.grid(row=2, column=1, padx=5, pady=5)

        # Password
        ttk.Label(container, text="Password:").grid(row=3, column=0, sticky=tk.E, padx=5, pady=5)
        self.password_var = tk.StringVar()
        self.password_entry = ttk.Entry(container, textvariable=self.password_var, show="*", width=30)
        self.password_entry.grid(row=3, column=1, padx=5, pady=5)

        # Login Button
        self.login_btn = ttk.Button(container, text="Login", command=self.handle_login)
        self.login_btn.grid(row=4, column=0, columnspan=2, pady=20, ipadx=20)
        
        # Bind enter key
        self.parent.bind('<Return>', lambda event: self.handle_login())

    def handle_login(self):
        username = self.username_var.get().strip()
        password = self.password_var.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return

        user = self.auth_service.login(username, password)
        if user:
            # Check Role
            if user.role not in ['Admin', 'HR']:
                messagebox.showerror("Error", f"Access Denied for role: {user.role}")
                return
            
            # Success
            self.parent.unbind('<Return>')
            self.on_login_success(user)
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")
