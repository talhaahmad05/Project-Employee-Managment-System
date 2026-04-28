from tkinter import ttk

class StyleManager:
    # Color Palette
    PRIMARY_COLOR = "#2C3E50" # Dark Blue
    SECONDARY_COLOR = "#18BC9C" # Teal
    BACKGROUND_COLOR = "#ECF0F1" # Light Gray
    TEXT_COLOR = "#333333"
    TEXT_COLOR_WHITE = "#FFFFFF"
    ERROR_COLOR = "#E74C3C" # Red
    SUCCESS_COLOR = "#2ECC71" # Green
    
    # Fonts
    FONT_FAMILY = "Helvetica"
    FONT_TITLE = (FONT_FAMILY, 24, "bold")
    FONT_HEADING = (FONT_FAMILY, 16, "bold")
    FONT_NORMAL = (FONT_FAMILY, 12)
    FONT_SMALL = (FONT_FAMILY, 10)

    @classmethod
    def apply_theme(cls, root):
        style = ttk.Style(root)
        
        # We can try to use 'clam' theme as a good base if available
        if 'clam' in style.theme_names():
            style.theme_use('clam')
            
        # Configure common styles
        style.configure("TFrame", background=cls.BACKGROUND_COLOR)
        
        style.configure("TLabel", 
                        background=cls.BACKGROUND_COLOR, 
                        foreground=cls.TEXT_COLOR, 
                        font=cls.FONT_NORMAL)
                        
        style.configure("Title.TLabel", 
                        font=cls.FONT_TITLE, 
                        foreground=cls.PRIMARY_COLOR)
                        
        style.configure("Heading.TLabel", 
                        font=cls.FONT_HEADING, 
                        foreground=cls.PRIMARY_COLOR)
                        
        style.configure("TButton", 
                        font=cls.FONT_NORMAL, 
                        background=cls.PRIMARY_COLOR, 
                        foreground=cls.TEXT_COLOR_WHITE,
                        padding=5)
                        
        style.map("TButton",
                  background=[('active', cls.SECONDARY_COLOR)])
                  
        # Sidebar style
        style.configure("Sidebar.TFrame", background=cls.PRIMARY_COLOR)
        style.configure("Sidebar.TButton", 
                        background=cls.PRIMARY_COLOR, 
                        foreground=cls.TEXT_COLOR_WHITE, 
                        borderwidth=0,
                        font=cls.FONT_HEADING)
        style.map("Sidebar.TButton",
                  background=[('active', cls.SECONDARY_COLOR)])
                  
        # Error Label
        style.configure("Error.TLabel", foreground=cls.ERROR_COLOR, font=cls.FONT_SMALL)
        
        # Success Label
        style.configure("Success.TLabel", foreground=cls.SUCCESS_COLOR, font=cls.FONT_SMALL)
