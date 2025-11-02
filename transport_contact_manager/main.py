import customtkinter
from i18n import I18n
import database
from login_view import LoginView
from dashboard_view import DashboardView

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        self.i18n = I18n()
        database.init_database()

        self.title(self.i18n.get("app_title"))
        self.geometry("1100x580")

        # set grid layout 1x2
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self.show_login()


    def show_login(self):
        if hasattr(self, 'dashboard_view'):
            self.dashboard_view.destroy()
        self.login_view = LoginView(self)
        self.login_view.pack(fill="both", expand=True)

    def show_dashboard(self):
        self.login_view.destroy()
        self.dashboard_view = DashboardView(self)
        self.dashboard_view.pack(fill="both", expand=True)

    def change_language(self, language):
        self.i18n.set_language(language)
        self.title(self.i18n.get("app_title"))
        self.login_view.destroy()
        self.show_login()


if __name__ == "__main__":
    app = App()
    app.mainloop()
