from PySide6.QtWidgets import(
    QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QTabWidget, QWidget, QMessageBox
)
from PySide6.QtCore import Qt
from auth import login_user, register_user
from ui.themes import LIGHT_THEME

class LoginDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Expeense Tracker - Sign In")
        self.setFixedSize(360, 330)
        self.authenticated_user =  None

        layout = QVBoxLayout(self)

        header = QLabel("Personal Expense Tracker")
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header.setStyleSheet("font-size: 16px; font-weight: bold; margin-bottom: 6px;")
        layout.addWidget(header)

        self.tabs = QTabWidget()
        self.tabs.addTab(self._build_login_tab(), "Log In")
        self.tabs.addTab(self._build_register_tab(), "Register")
        layout.addWidget(self.tabs)

        self.setStyleSheet(LIGHT_THEME)

    def _build_login_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)

        self.login_user_input =QLineEdit()
        self.login_user_input.setPlaceholderText("Username")

        self.login_pass_input = QLineEdit()
        self.login_pass_input.setPlaceholderText("Password")
        self.login_pass_input.setEchoMode(QLineEdit.Password)
        self.login_pass_input.returnPressed.connect(self.handle_login)

        login_btn = QPushButton("Log In")
        login_btn.clicked.connect(self.handle_login)

        layout.addWidget(QLabel("Username"))
        layout.addWidget(self.login_user_input)
        layout.addWidget(QLabel("Password"))
        layout.addWidget(self.login_pass_input)
        layout.addSpacing(10)
        layout.addWidget(login_btn)
        layout.addStretch()
        return tab

    def _build_register_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)

        self.reg_user_input = QLineEdit()
        self.reg_user_input.setPlaceholderText("Choose a username (Character > 3)")

        self.reg_pass_input = QLineEdit()
        self.reg_pass_input.setPlaceholderText("Choose a password")
        self.reg_pass_input.setEchoMode(QLineEdit.Password)

        self.reg_confirm_input= QLineEdit()
        self.reg_confirm_input.setPlaceholderText("Confirm password")
        self.reg_confirm_input.setEchoMode(QLineEdit.Password)


        reg_btn = QPushButton("Create Account")
        reg_btn.clicked.connect(self.handle_register)

        layout.addWidget(QLabel("Username"))
        layout.addWidget(self.reg_user_input)
        layout.addWidget(QLabel("Password"))
        layout.addWidget(self.reg_pass_input)
        layout.addWidget(QLabel("Confirm Password"))
        layout.addWidget(self.reg_confirm_input)
        layout.addSpacing(8)
        layout.addWidget(reg_btn)
        layout.addStretch()
        return tab

    def handle_login(self):
        username = self.login_user_input.text()
        password = self.login_pass_input.text()

        user = login_user(username, password)
        if user:
            self.authenticated_user = user
            self.accept()

        else:
            QMessageBox.warning(self, "Login Failed", "Invalid username or password.")
    def handle_register(self):
        username = self.reg_user_input.text()
        password = self.reg_pass_input.text()
        confirm = self.reg_confirm_input.text()

        if password != confirm:
            QMessageBox.warning(self, "Mismatch", "Passwords do not match.")
            return
        success, message = register_user(username, password)
        if success:
            QMessageBox.information(self, "Success", message)
            self.login_user_input.setText(username.strip())
            self.reg_user_input.clear()
            self.reg_pass_input.clear()
            self.reg_confirm_input.clear()
            self.tabs.setCurrentIndex(0)

        else:
            QMessageBox.warning(self, "Registration Error", message)
