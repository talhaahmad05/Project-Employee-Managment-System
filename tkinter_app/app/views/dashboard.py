import tkinter as tk
from tkinter import ttk
from app.utils.style import StyleManager

from app.views.employee import EmployeeView
from app.views.department import DepartmentView
from app.views.leave import LeaveView
from app.views.attendance import AttendanceView
from app.views.payroll import PayrollView
from app.views.performance import PerformanceView

class DashboardView(ttk.Frame):
    def __init__(self, parent, user, on_logout):
        super().__init__(parent)
        self.parent = parent
        self.user = user
        self.on_logout = on_logout
        
        # Ensure it takes full space
        self.pack(fill=tk.BOTH, expand=True)
        
        self.setup_ui()
        
    def setup_ui(self):
        # Configure layout (Grid: 1 column for sidebar, 1 for content area)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)
        
        # --- Sidebar ---
        self.sidebar = ttk.Frame(self, style="Sidebar.TFrame", width=250)
        self.sidebar.grid(row=0, column=0, sticky="ns")
        self.sidebar.grid_propagate(False) # Keep width fixed
        
        # Welcome user label
        welcome_lbl = ttk.Label(self.sidebar, text=f"Welcome,\n{self.user.username}\nRole: {self.user.role}", 
                                foreground="white", background=StyleManager.PRIMARY_COLOR, font=StyleManager.FONT_HEADING)
        welcome_lbl.pack(pady=20, padx=10)
        
        # Navigation Buttons
        self.nav_buttons = {}
        
        self.create_nav_button("Employees", lambda: self.show_frame("EmployeeView"))
        self.create_nav_button("Departments", lambda: self.show_frame("DepartmentView"))
        self.create_nav_button("Attendance", lambda: self.show_frame("AttendanceView"))
        self.create_nav_button("Leave", lambda: self.show_frame("LeaveView"))
        self.create_nav_button("Payroll", lambda: self.show_frame("PayrollView"))
        self.create_nav_button("Performance", lambda: self.show_frame("PerformanceView"))
        
        # Logout button at bottom
        logout_btn = ttk.Button(self.sidebar, text="Logout", style="Sidebar.TButton", command=self.on_logout)
        logout_btn.pack(side=tk.BOTTOM, fill=tk.X, pady=20)
        
        # --- Main Content Area ---
        self.content_area = ttk.Frame(self, style="TFrame")
        self.content_area.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        
        # Dictionary to hold the frames
        self.frames = {}
        
        # Create a placeholder frame initially
        self.placeholder = ttk.Label(self.content_area, text="Select a module from the sidebar", style="Heading.TLabel")
        self.placeholder.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        # Register frames
        self.register_frame("EmployeeView", EmployeeView)
        self.register_frame("DepartmentView", DepartmentView)
        self.register_frame("AttendanceView", AttendanceView)
        self.register_frame("LeaveView", LeaveView)
        self.register_frame("PayrollView", PayrollView)
        self.register_frame("PerformanceView", PerformanceView)

        # Bring placeholder back to front initially
        self.placeholder.lift()

    def create_nav_button(self, text, command):
        btn = ttk.Button(self.sidebar, text=text, style="Sidebar.TButton", command=command)
        btn.pack(fill=tk.X, pady=5)
        self.nav_buttons[text] = btn

    def register_frame(self, frame_name, frame_class):
        """Registers and creates a frame, but keeps it hidden initially."""
        frame = frame_class(self.content_area, self.user)
        self.frames[frame_name] = frame
        frame.grid(row=0, column=0, sticky="nsew")
        self.content_area.grid_rowconfigure(0, weight=1)
        self.content_area.grid_columnconfigure(0, weight=1)
        
    def show_frame(self, frame_name):
        self.placeholder.place_forget() # Hide placeholder
        
        if frame_name in self.frames:
            frame = self.frames[frame_name]
            frame.tkraise() # Bring to front
            
            # If the frame has a load_data or refresh method, call it
            if hasattr(frame, 'load_data'):
                frame.load_data()
        else:
            print(f"Frame {frame_name} not registered yet.")
