LIGHT_THEME= """
QMainWindow, QDialog, QWidget {
    background-color: #F5F7FA;
    color: #1E293B;
    font-family: 'Segoe UI', sans-serif;
    font-size: 13px;
}
QFrame#KpiCard, QGroupBox {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 8px;
    padding: 10px;
}
QGroupBox{
    font-weight: bold;
    margin-top: 10px;
}
QLineEdit, QComboBox, QDateEdit {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 8px;
    padding: 10px;
}
QGroupBox{
    font-weight: bold;
    margin-top: 10px;
}
QLineEdit, QComboBox, QDateEdit{
    background-color: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 5px;
    padding: 6px;
    color: #0F172A;
}
QPUshButton {
    background-color: #2563EB;
    color: #FFFFFF;
    border-radius: 5px;
    padding: 8px 14px;
    font-weight: bold;

}
QPushButton:hover {
    background-color: #1D4ED8;

}

QPushButton#SecondaryBtn {
    background-color: #E2E8F0;
    color: #1E293B;
}

QPushButton#SecondaryBtn:hover{
    background-color: #CBD5E1;
}
QPushButton#DangerBtn {
    background-color: #DC2626;
    color: #FFFFFF;
}

QPushButton#DangerBtn:hover{
    background-color: #B91C1C;
}

QTableWidget {
    background-color: #FFFFFF;
    alternate-background-color: #F8FAFC;
    gridline-color: #E2E8F0;
    border: 1px solid #E2E8F0;
}

QHeaderView::section {
    background-color: #F1F5F9;
    padding: 6px;
    border: none;
    font-weight: bold;
    color: #1E293B;
}
"""

DARK_THEME = """
QMainWIndow, QDialog, QWidget {
    background-color: #0F172A;
    color: #F1F5F9;
    font-family: 'Segoe UI', sans-serif;
    font-size: 13px;
}

QFrame#KpiCard, QGroupBox {
    back-ground-color: #1E293B;
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 10px;
}
QGroupBox{
    font-weight: bold;
    margin-top: 10px;
}

QLineEdit, QComboBox, QDateEdit {
    background-color: #0F172A;
    border: 1px solid #475569;
    border-radius: 5px;
    padding: 6px;
    color: #F8FAFC;

}

QPushButton {
    background-color: #3B82F6;
    color: #FFFFFF;
    border-radius: 5px;
    padding: 8px 14px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #2563EB;
}

QPushButton#SecondaryBtn {
    background-color: #334155;
    color: #F1F5F9;

}

QPushButton#SecondaryBtn:hover {
    background-color: #475569;
}

QPushButton#DangerBtn {
    background-color: #EF4444;
    color: #FFFFFF;
}

QPushButton#DangerBtn:hover {
    background-color: #DC2626;
}

QTableWidget {
    background-color: #1E293B;
    alternate-background-color: #0F172A;
    gridline-color: #334155;
    border: 1px solid #334155;
    color: #F1F5F9;
}

QHeaderView::section {
    background-color: #334155;
    padding: 6px;
    border: none;
    font-weight: bold;
    color: #F8FAFC;
}
"""