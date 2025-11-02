import customtkinter
from i18n import I18n
from tkinter import messagebox
import database

class LoginView(customtkinter.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.master = master
        self.i18n = self.master.i18n

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)

        self.language_menu = customtkinter.CTkOptionMenu(self, values=["fr", "en"],
                                                               command=self.master.change_language)
        self.language_menu.grid(row=0, column=0, padx=20, pady=10)

        self.username_label = customtkinter.CTkLabel(self, text=self.i18n.get("username_label"))
        self.username_label.grid(row=1, column=0, padx=20, pady=(20, 5))
        self.username_entry = customtkinter.CTkEntry(self)
        self.username_entry.grid(row=2, column=0, padx=20, pady=5)

        self.password_label = customtkinter.CTkLabel(self, text=self.i18n.get("password_label"))
        self.password_label.grid(row=3, column=0, padx=20, pady=5)
        self.password_entry = customtkinter.CTkEntry(self, show="*")
        self.password_entry.grid(row=4, column=0, padx=20, pady=5)

        self.login_button = customtkinter.CTkButton(self, text=self.i18n.get("login_button"), command=self.login)
        self.login_button.grid(row=5, column=0, padx=20, pady=10)

        self.register_button = customtkinter.CTkButton(self, text=self.i18n.get("register_button"), command=self.register)
        self.register_button.grid(row=6, column=0, padx=20, pady=10)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if database.verify_user(username, password):
            self.master.show_dashboard()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")

    def register(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showerror("Registration Failed", "Username and password cannot be empty")
            return

        if database.create_user(username, password):
            messagebox.showinfo("Registration Successful", "User created successfully")
        else:
            messagebox.showerror("Registration Failed", "Username already exists")
