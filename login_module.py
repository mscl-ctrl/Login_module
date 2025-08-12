import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import sqlite3

class LoginSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Login System")
        self.root.geometry("400x350")
        self.root.resizable(False, False)
        
        self.setup_database()
        self.create_login_ui()
        
    def setup_database(self):
        """Initialize the SQLite database"""
        self.conn = sqlite3.connect("user_accounts.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS users (
                            username TEXT PRIMARY KEY,
                            password TEXT NOT NULL)""")
        self.conn.commit()
        
    def create_login_ui(self):
        """Create the login interface"""
        # Main Frame
        self.main_frame = ttk.Frame(self.root, padding=20)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        ttk.Label(self.main_frame, text="Welcome", font=("Arial", 16)).pack(pady=(0, 20))
        
        # Username Field
        username_frame = ttk.Frame(self.main_frame)
        username_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(username_frame, text="Username:", width=12, anchor="e").pack(side=tk.LEFT, padx=5)
        self.username_entry = ttk.Entry(username_frame)
        self.username_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Password Field
        password_frame = ttk.Frame(self.main_frame)
        password_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(password_frame, text="Password:", width=12, anchor="e").pack(side=tk.LEFT, padx=5)
        self.password_entry = ttk.Entry(password_frame, show="*")
        self.password_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Remember Me Checkbox
        self.remember_me = tk.IntVar()
        ttk.Checkbutton(self.main_frame, text="Remember me", variable=self.remember_me).pack(pady=5)
        
        # Login Button
        ttk.Button(self.main_frame, text="Login", command=self.login).pack(pady=10)
        
        # Register Link
        ttk.Button(self.main_frame, text="Don't have an account? Register", 
                  command=self.show_register, style="Link.TButton").pack()
        
        # Styling
        self.style = ttk.Style()
        self.style.configure("Link.TButton", foreground="blue", borderwidth=0)
        
    def login(self):
        """Handle login process"""
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if not username or not password:
            messagebox.showwarning("Warning", "Please enter both username and password")
            return
            
        self.cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?",
                          (username, password))
        if self.cursor.fetchone():
            self.open_dashboard(username)
        else:
            messagebox.showerror("Error", "Invalid username or password")
            
    def open_dashboard(self, username):
        """Open new window after successful login"""
        # Hide login window
        self.root.withdraw()
        
        # Create dashboard window
        dashboard = tk.Toplevel()
        dashboard.title("Dashboard")
        dashboard.geometry("600x400")
        
        # Add content to dashboard
        welcome_frame = ttk.Frame(dashboard, padding=20)
        welcome_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(welcome_frame, 
                 text=f"Welcome back, {username}!",
                 font=("Arial", 18)).pack(pady=20)
        
        ttk.Label(welcome_frame, 
                 text="You are now logged in to the system",
                 font=("Arial", 12)).pack(pady=10)
        
        # Logout button
        ttk.Button(welcome_frame, text="Logout", 
                  command=lambda: self.logout(dashboard)).pack(pady=20)
        
        # Handle window closing
        dashboard.protocol("WM_DELETE_WINDOW", lambda: self.logout(dashboard))
    
    def logout(self, window):
        """Handle logout process"""
        window.destroy()
        self.root.deiconify()
        self.password_entry.delete(0, tk.END)  # Clear password field
        
    def show_register(self):
        """Show registration dialog"""
        register_window = tk.Toplevel(self.root)
        register_window.title("Register Account")
        register_window.geometry("350x300")
        
        ttk.Label(register_window, text="Register New Account", font=("Arial", 14)).pack(pady=10)
        
        # Username
        ttk.Label(register_window, text="Username:").pack(anchor="w", padx=20)
        reg_username = ttk.Entry(register_window)
        reg_username.pack(fill=tk.X, padx=20, pady=5)
        
        # Password
        ttk.Label(register_window, text="Password:").pack(anchor="w", padx=20)
        reg_password = ttk.Entry(register_window, show="*")
        reg_password.pack(fill=tk.X, padx=20, pady=5)
        
        # Confirm Password
        ttk.Label(register_window, text="Confirm Password:").pack(anchor="w", padx=20)
        reg_confirm = ttk.Entry(register_window, show="*")
        reg_confirm.pack(fill=tk.X, padx=20, pady=5)
        
        # Register Button
        ttk.Button(register_window, text="Register", command=lambda: 
                  self.register_user(reg_username.get(), reg_password.get(), reg_confirm.get(), register_window)).pack(pady=10)
        
    def register_user(self, username, password, confirm, window):
        """Handle user registration"""
        if password != confirm:
            messagebox.showerror("Error", "Passwords don't match!")
            return
            
        if not username or not password:
            messagebox.showwarning("Warning", "Please complete all fields")
            return
            
        try:
            self.cursor.execute("INSERT INTO users VALUES (?, ?)", (username, password))
            self.conn.commit()
            messagebox.showinfo("Success", "Registration successful!")
            window.destroy()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Username already exists")

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginSystem(root)
    root.mainloop()
