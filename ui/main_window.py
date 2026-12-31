from decimal import Decimal, InvalidOperation
from PySide6.QtWidgets import(
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QComboBox, QDateEdit, QPushButton, QTableWidget,
    QTableWidgetItem, QHeaderView, QFrame, QGroupBox, QTabWidget,
    QMessageBox, QInputDialog
)

from PySide6.QtCore import Qt, QDate
from ui.themes import LIGHT_THEME, DARK_THEME
import models

class ExpenseTrackerWindow(QMainWindow):
    def __init__(self, user_id: int, username: str):
        super().__init__()
        self.user_id = user_id
        self.username = username
        self.is_dark = False
        self.logged_out = False

        self.setWindowTitle(f"Personal Expense Tracker = {self.username}")
        self.resize(1120, 700)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        root_layout = QVBoxLayout(central_widget)

        # Top Bar
        top_bar = QHBoxLayout()
        title_lbl = QLabel(f"Personal Expense Tracker | User: {self.username}")
        title_lbl.setStyleSheet("font-size: 16px; font-weight: bold;")

        self.theme_btn = QPushButton("Dark Mode")
        self.theme_btn.setObjectName("SecondaryBtn")
        self.theme_btn.clicked.connect(self.toggle_theme)

        self.logout_btn = QPushButton("Log Out")
        self.logout_btn.setObjectName("SecondaryBtn")
        self.logout_btn.clicked.connect(self.handle_logout)

        top_bar.addWidget(title_lbl)
        top_bar.addStretch()
        top_bar.addWidget(self.theme_btn)
        top_bar.addWidget(self.logout_btn)
        root_layout.addLayout(top_bar)

        #Main split workspace

        workspace = QHBoxLayout()

        #Left Sidebar: Quick Entry * Category Controls
        sidebar = QGroupBox("Log Transaction")
        sidebar.setFixedWidth(310)
        form_layout = QVBoxLayout(sidebar)

        self.type_combo = QComboBox()
        self.type_combo.addItems(["expense", "income"])
        self.type_combo.currentTextChanged.connect(self.load_categories_dropdown)

        self.category_combo = QComboBox()

        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("e.g. 1250.00")

        self.date_input = QDateEdit(QDate.currentDate())
        self.date_input.setCalendarPopup(True)
        self.date_input.setDisplayFormat("yyyy-MM-dd")

        self.method_combo =QComboBox()
        self.method_combo.addItems(["M-pesa", "Cash", "Bank Transfer", "Card"])

        self.note_input = QLineEdit()
        self.note_input.setPlaceholderText("Optional note...")

        self.add_btn = QPushButton("+ Add Transaction")
        self.add_btn.clicked.connect(self.handle_add_transaction)

        self.new_cat_btn = QPushButton("+ Add Custom Category")
        self.new_cat_btn.setObjectName("SecondaryBtn")
        self.new_cat_btn.clicked.connect(self.handle_add_category)

        for label, widget in [
            ("Type", self.type_combo),
            ("category", self.category_combo),
            ("Amount (KES)", self.amount_input),
            ("Date", self.date_input),
            ("Payment Method", self.method_combo),
            ("Note", self.note_input),
        ]:
            form_layout.addWidget(QLabel(label))
            form_layout.addWidget(widget)

        form_layout.addSpacing(10)
        form_layout.addWidget(self.add_btn)
        form_layout.addWidget(self.new_cat_btn)
        form_layout.addStretch()

        # Right Panel: KPI Cards + Tabs
        right_panel = QVBoxLayout()

        kpi_row = QHBoxLayout()
        self.income_val = self._create_kpi_card(kpi_row, "Total Income", "KES 0.00")
        self.expense_val = self._create_kpi_card(kpi_row, "Total Expense", "KES 0.00")
        self.balance_val = self._create_kpi_card(kpi_row, "Net Balance", "KES 0.00")
        right_panel.addLayout(kpi_row)

        self.tabs =QTabWidget()

        #Tab 1: Transaction Ledger
        ledger_tab = QWidget()
        ledger_layout = QVBoxLayout(ledger_tab)

        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels(
            ["ID", "Date", "Type", "Category", "Method", "Amount (KES)", "Note"]
        )
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        ledger_layout.addWidget(self.table)

        table_actions = QHBoxLayout()
        self.delete_btn = QPushButton("Delete Selected Transaction")
        self.delete_btn.setObjectName("DangerBtn")
        self.delete_btn.clicked.connect(self.handle_delete_transaction)
        table_actions.addStretch()
        table_actions.addWidget(self.delete_btn)
        ledger_layout.addLayout(table_actions)


        #tab 2: Phase 2 Analytica Placeholder

        self.charts_tab = QWidget()
        self.charts_layout = QVBoxLayout(self.charts_tab)
        placeholder = QLabel("Phase 2: Numpy, Pandas ^ Matplotlib charts will mount here later in the learning phase.")
        placeholder.setAlignment(Qt.AlignCenter)
        self.charts_layout.addWidget(placeholder)

        self.tabs.addTab(ledger_tab, "Transaction Ledger")
        self.tabs.addTab(self.charts_tab, "Analytics ^ Charts (Phase 2)")
        right_panel.addWidget(self.tabs)

        workspace.addWidget(sidebar)
        workspace.addLayout(right_panel)
        root_layout.addLayout(workspace)

        self.setStyleSheet(LIGHT_THEME)

        #iNITIAL DATA LOAD FROM POSTGRESQL
        self.load_categories_dropdown(self.type_combo.currentText())
        self.refresh_dashboard()

    def _create_kpi_card(self, parent_layout, title:str, initial_value: str) -> QLabel:
        card = QFrame()
        card.setObjectName("KpiCard")
        layout = QVBoxLayout(card)
        title_lbl = QLabel(title)
        val_lbl = QLabel(initial_value)
        val_lbl.setStyleSheet("font-size: 20px; font-weight: bold;")
        layout.addWidget(title_lbl)
        layout.addWidget(val_lbl)
        parent_layout.addWidget(card)
        return val_lbl

    def load_categories_dropdown(self, cat_type: str):
        self.category_combo.clear()
        categories = models.get_categories(self.user_id, cat_type) or []
        for cat in categories:
            self.category_combo.addItem(cat["name"], userData=cat["category_id"])

    def refresh_dashboard(self):
        # 1. Update KPI Cards
        kpis = models.get_kpi_totals(self.user_id)
        self.income_val.setText(f"KES {kpis['income']:,.2f}")
        self.expense_val.setText(f"KES {kpis['expense']:,.2f}")
        self.balance_val.setText(f"KES {kpis['balance']:,.2f}")


        #2. Reload Ledger Table
        rows = models.get_transactions(self.user_id)
        self.table.setRowCount(0)
        for row_idx, tx in enumerate(rows):
            self.table.insertRow(row_idx)
            self.table.setItem(row_idx, 0, QTableWidgetItem(str(tx["transaction_id"])))
            self.table.setItem(row_idx, 1, QTableWidgetItem(str(tx["Transaction_date"])))
            self.table.setItem(row_idx, 2, QTableWidgetItem(tx["type"]))
            self.table.setItem(row_idx, 3, QTableWidgetItem(tx["category_name"]))
            self.table.setItem(row_idx, 4, QTableWidgetItem(tx["payment_method"] or ""))
            self.table.setItem(row_idx, 5, QTableWidgetItem(f"{tx['amount']:,.2f}"))
            self.table.setItem(row_idx, 6, QTableWidgetItem(tx["note"]))


    def handle_add_transaction(self):
        raw_amount = self.amount_input.text().strip()
        try:
            amount = Decimal(raw_amount)

        except InvalidOperation:
            QMessageBox.warning(self, "Invalid Amount", "Enter a valid numeric amount (e.g. 500.00).")
            return

        if amount <= Decimal("0.00"):
            QMessageBox.warning(self, "Invalid amount", "Amount must be greater than 0.00.")
            return

        category_id = self.category_combo.currentData()
        if category_id is None:
            QMessageBox.warning(self, "Missing category", "Please select or add a category first.")
            return

        tx_date = self.date_input.date().toPython()
        method = self.method_combo.currentText()
        note = self.note_input.text()

        success, message = models.add_transaction(
            self.user_id, category_id, amount, tx_date, method, note
        )
        if success:
            self.amount_input.clear()
            self.note_input.clear()
            self.refresh_dashboard()

        else:
            QMessageBox.critical(self, "Database Error", message)

    def handle_delete_transaction(self):
        selected = self.table.currentRow()
        if selected < 0:
            QMessageBox.information(self, "No Selection", "Select a transaction row to delete.")
            return

        tx_id = int(self.table.item(selected, 0 ).text())
        confirm = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Permanently delete transaction #{tx_id}?",
            QMessageBox.Yes | QMessageBox.No,
        )

        if confirm == QMessageBox.Yes:
            if models.delete_transaction(self.user_id, tx_id):
                self.refresh_dashboard()

    def handle_add_category(self):
        current_type = self.type_combo.currentText()
        name, ok = QInputDialog.getText(
            self, "New Category", f"Enter new {current_type} category name: "
        )
        if ok and name.strip():
            success, message = models.add_category(self.user_id, name, current_type)
            if success:
                self.load_categories_dropdown(current_type)

            else:
                QMessageBox.warning(self, "Category Error", message)

    def toggle_theme(self):
        self.is_dark = not self.is_dark
        if self.is_dark:
            self.setStyleSheet(DARK_THEME)
            self.theme_btn.setText("Light Mode")

        else:
            self.setStyleSheet(LIGHT_THEME)
            self.theme_btn.setText('Dark Mode')

    def handle_logout(self):
        self.logged_out =True
        self.close()

