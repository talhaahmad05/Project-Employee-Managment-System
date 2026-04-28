import sys
import os

# Add the tkinter_app directory to the python path so imports work correctly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tkinter as tk
from app.utils.style import StyleManager
from app.views.login import LoginView
from app.views.dashboard import DashboardView

class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Employee Management System")
        self.geometry("1000x600")
        self.minsize(800, 500)

        StyleManager.apply_theme(self)

        self.current_frame = None
        self.show_login()

    def show_login(self):
        if self.current_frame:
            self.current_frame.destroy()
            
        self.current_frame = LoginView(self, self.on_login_success)
        self.current_frame.pack(fill=tk.BOTH, expand=True)

    def show_dashboard(self, user):
        if self.current_frame:
            self.current_frame.destroy()
            
        self.current_frame = DashboardView(self, user, self.on_logout)
        self.current_frame.pack(fill=tk.BOTH, expand=True)

    def on_login_success(self, user):
        self.show_dashboard(user)

    def on_logout(self):
        self.show_login()

if __name__ == "__main__":
    app = App()
    app.mainloop()
