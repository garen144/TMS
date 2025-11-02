import customtkinter
from i18n import I18n
from paste_list_view import PasteListView
import database
from tkinter import messagebox
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.master = master
        self.i18n = self.master.i18n

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Contact list display area
        # Search and filter frame
        self.search_frame = customtkinter.CTkFrame(self)
        self.search_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        self.tonnage_filter_entry = customtkinter.CTkEntry(self.search_frame, placeholder_text=self.i18n.get("tonnage_placeholder"))
        self.tonnage_filter_entry.pack(pady=10)

        self.location_filter_entry = customtkinter.CTkEntry(self.search_frame, placeholder_text=self.i18n.get("location_placeholder"))
        self.location_filter_entry.pack(pady=10)

        self.search_button = customtkinter.CTkButton(self.search_frame, text=self.i18n.get("search_button"), command=self.search_contacts)
        self.search_button.pack(pady=10)

    def search_contacts(self):
        tonnage = self.tonnage_filter_entry.get()
        location = self.location_filter_entry.get()
        contacts = database.search_contacts(tonnage, location)
        self.contact_list_textbox.delete("1.0", "end")
        for contact in contacts:
            self.contact_list_textbox.insert("end", f"{contact}\n")

    def refresh_contacts(self):
        contacts = database.get_all_contacts()
        self.contact_list_textbox.delete("1.0", "end")
        for contact in contacts:
            self.contact_list_textbox.insert("end", f"{contact}\n")

    def add_contact_window(self):
        # Create a new window for adding a contact
        add_window = customtkinter.CTkToplevel(self.master)
        add_window.title("Add Contact")
        add_window.geometry("400x300")

        # Add entry fields for contact details
        phone_entry = customtkinter.CTkEntry(add_window, placeholder_text="Phone Number")
        phone_entry.pack(pady=10)
        truck_type_entry = customtkinter.CTkEntry(add_window, placeholder_text="Truck Type")
        truck_type_entry.pack(pady=10)
        address_entry = customtkinter.CTkEntry(add_window, placeholder_text="Address")
        address_entry.pack(pady=10)
        tonnage_entry = customtkinter.CTkEntry(add_window, placeholder_text="Tonnage")
        tonnage_entry.pack(pady=10)

        def save_contact():
            database.add_contact(phone_entry.get(), truck_type_entry.get(), address_entry.get(), tonnage_entry.get())
            self.refresh_contacts()
            add_window.destroy()

        save_button = customtkinter.CTkButton(add_window, text="Save", command=save_contact)
        save_button.pack(pady=10)

    def delete_selected_contact(self):
        # For simplicity, we'll delete the contact that's currently selected in the textbox.
        # A more robust solution would use a proper listbox or treeview.
        try:
            selected_text = self.contact_list_textbox.get("sel.first", "sel.last")
            contact_id = int(selected_text.split(',')[0][1:]) # Get the ID from the string representation
            database.delete_contact(contact_id)
            self.refresh_contacts()
        except Exception as e:
            print(f"Error deleting contact: {e}")
            messagebox.showerror("Delete Error", "Could not delete the selected contact. Please select a full line.")

        self.contact_list_textbox = customtkinter.CTkTextbox(self.contact_list_frame)
        self.contact_list_textbox.pack(fill="both", expand=True)

        # Contact management buttons
        self.button_frame = customtkinter.CTkFrame(self)
        self.button_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

        self.add_button = customtkinter.CTkButton(self.button_frame, text=self.i18n.get("add_button"), command=self.add_contact_window)
        self.add_button.pack(pady=10)

        self.edit_button = customtkinter.CTkButton(self.button_frame, text=self.i18n.get("edit_button"))
        self.edit_button.pack(pady=10)

        self.delete_button = customtkinter.CTkButton(self.button_frame, text=self.i18n.get("delete_button"), command=self.delete_selected_contact)
        self.delete_button.pack(pady=10)

        self.refresh_contacts()

        self.import_button = customtkinter.CTkButton(self.button_frame, text=self.i18n.get("import_button"), command=self.import_contacts)
        self.import_button.pack(pady=10)

        self.export_button = customtkinter.CTkButton(self.button_frame, text=self.i18n.get("export_button"), command=self.export_contacts)
        self.export_button.pack(pady=10)

        self.paste_list_button = customtkinter.CTkButton(self.button_frame, text=self.i18n.get("paste_list_button"), command=self.open_paste_list_window)
        self.paste_list_button.pack(pady=10)

    def open_paste_list_window(self):
        PasteListView(self.master, self)

    def import_contacts(self):
        filepath = customtkinter.filedialog.askopenfilename(
            filetypes=[("Excel files", "*.xlsx"), ("Text files", "*.txt")]
        )
        if not filepath:
            return

        if filepath.endswith(".xlsx"):
            import openpyxl
            workbook = openpyxl.load_workbook(filepath)
            sheet = workbook.active
            for row in sheet.iter_rows(min_row=2, values_only=True):
                database.add_contact(row[0], row[1], row[2], row[3])
        elif filepath.endswith(".txt"):
            with open(filepath, "r") as f:
                for line in f:
                    data = line.strip().split(",")
                    database.add_contact(data[0], data[1], data[2], data[3])

        self.refresh_contacts()

    def export_contacts(self):
        filepath = customtkinter.filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("Text files", "*.txt")],
        )
        if not filepath:
            return

        contacts = database.get_all_contacts()

        if filepath.endswith(".xlsx"):
            import openpyxl
            workbook = openpyxl.Workbook()
            sheet = workbook.active
            sheet.append(["Phone Number", "Truck Type", "Address", "Tonnage"])
            for contact in contacts:
                sheet.append(contact[1:])
            workbook.save(filepath)
        elif filepath.endswith(".txt"):
            with open(filepath, "w") as f:
                for contact in contacts:
                    f.write(",".join(map(str, contact[1:])) + "\n")
