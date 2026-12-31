import sys
from PySide6.QtWidgets import QApplication, QDialog
from ui.login_dialog import LoginDialog
from ui.main_window import ExpenseTrackerWindow

def main():
    app = QApplication(sys.argv)

    while True:
        login = LoginDialog()
        if login.exec() == QDialog.Accepted and login.authenticated_user:
            user = login.authenticated_user
            window = ExpenseTrackerWindow(
                user_id= user["user_id"],
                username=user["username"],
            )
            window.show()
            app.exec()

            #Re-open login screen if user clicked "Log Out", otherwise exit
            if not window.logged_out:
                break
        else:
            break

    sys.exit(0)

if __name__ == "__main__":
    main()