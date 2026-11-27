
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTableWidget,
    QTableWidgetItem, QMessageBox, QHeaderView
)

from database import Database
from crypto import CryptoManager


class PasswordManagerWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.db = Database()
        self.crypto = CryptoManager()
        self.current_id = None

        self.setWindowTitle("Password Manager")
        self.resize(900, 600)

        self.build_ui()
        self.load_data()

    def build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)

        title = QLabel("🔐 Password Manager")
        title.setStyleSheet("font-size:22px;font-weight:bold;")
        layout.addWidget(title)

        self.search = QLineEdit()
        self.search.setPlaceholderText("Search website...")
        self.search.textChanged.connect(self.filter_table)
        layout.addWidget(self.search)

        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(
            ["Website", "Username", "Password"]
        )
        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.table.cellClicked.connect(self.row_selected)
        layout.addWidget(self.table)

        self.website = QLineEdit()
        self.website.setPlaceholderText("Website")

        self.username = QLineEdit()
        self.username.setPlaceholderText("Username")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        layout.addWidget(self.website)
        layout.addWidget(self.username)
        layout.addWidget(self.password)

        buttons = QHBoxLayout()

        add_btn = QPushButton("Add")
        add_btn.clicked.connect(self.add_record)

        update_btn = QPushButton("Update")
        update_btn.clicked.connect(self.update_record)

        delete_btn = QPushButton("Delete")
        delete_btn.clicked.connect(self.delete_record)

        clear_btn = QPushButton("Clear")
        clear_btn.clicked.connect(self.clear_inputs)

        show_btn = QPushButton("Show/Hide")
        show_btn.clicked.connect(self.toggle_password)

        buttons.addWidget(add_btn)
        buttons.addWidget(update_btn)
        buttons.addWidget(delete_btn)
        buttons.addWidget(clear_btn)
        buttons.addWidget(show_btn)

        layout.addLayout(buttons)

        self.statusBar().showMessage("Ready")

        self.setStyleSheet("""
            QWidget{
                background:#202124;
                color:white;
                font-size:12px;
            }
            QLineEdit,QTableWidget{
                background:#2d2d30;
                border:1px solid #444;
                padding:6px;
            }
            QPushButton{
                background:#0d6efd;
                border:none;
                padding:8px;
                border-radius:6px;
                color:white;
            }
            QPushButton:hover{
                background:#0b5ed7;
            }
        """)

    def load_data(self):
        self.table.setRowCount(0)

        for row in self.db.get_all():
            rid, website, username, enc = row
            password = self.crypto.decrypt(enc)

            index = self.table.rowCount()
            self.table.insertRow(index)

            item0 = QTableWidgetItem(website)
            item0.setData(Qt.ItemDataRole.UserRole, rid)

            self.table.setItem(index, 0, item0)
            self.table.setItem(index, 1, QTableWidgetItem(username))
            self.table.setItem(index, 2, QTableWidgetItem(password))

    def filter_table(self):
        text = self.search.text().lower()

        for row in range(self.table.rowCount()):
            visible = text in self.table.item(row, 0).text().lower()
            self.table.setRowHidden(row, not visible)

    def row_selected(self, row, column):
        self.current_id = self.table.item(row, 0).data(Qt.ItemDataRole.UserRole)

        self.website.setText(self.table.item(row, 0).text())
        self.username.setText(self.table.item(row, 1).text())
        self.password.setText(self.table.item(row, 2).text())

    def add_record(self):
        website = self.website.text().strip()
        username = self.username.text().strip()
        password = self.password.text()

        if not website or not username or not password:
            QMessageBox.warning(self, "Missing", "Fill all fields.")
            return

        encrypted = self.crypto.encrypt(password)
        self.db.add_password(website, username, encrypted)

        self.load_data()
        self.clear_inputs()

    def update_record(self):
        if self.current_id is None:
            return

        encrypted = self.crypto.encrypt(self.password.text())

        self.db.update(
            self.current_id,
            self.website.text(),
            self.username.text(),
            encrypted
        )

        self.load_data()

    def delete_record(self):
        if self.current_id is None:
            return

        self.db.delete(self.current_id)
        self.load_data()
        self.clear_inputs()

    def clear_inputs(self):
        self.current_id = None
        self.website.clear()
        self.username.clear()
        self.password.clear()

    def toggle_password(self):
        if self.password.echoMode() == QLineEdit.EchoMode.Password:
            self.password.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.password.setEchoMode(QLineEdit.EchoMode.Password)
