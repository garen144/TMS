import customtkinter
from i18n import I18n
import database

class PasteListView(customtkinter.CTkToplevel):
    def __init__(self, master, dashboard, **kwargs):
        super().__init__(master, **kwargs)
        self.i18n = I18n()
        self.dashboard = dashboard

        self.title("Paste List")
        self.geometry("400x300")

        self.textbox = customtkinter.CTkTextbox(self)
        self.textbox.pack(padx=20, pady=20, fill="both", expand=True)

        self.create_button = customtkinter.CTkButton(self, text="Create", command=self.create_contacts)
        self.create_button.pack(pady=10)

    def create_contacts(self):
        phone_numbers = self.textbox.get("1.0", "end-1c").splitlines()
        for number in phone_numbers:
            if number.strip(): # Ensure we don't add empty lines
                database.add_contact(number.strip(), "", "", 0.0)

        self.dashboard.refresh_contacts()
        self.destroy()
