import sys

from PyQt6.QtWidgets import QApplication

from ui import PasswordManagerWindow


def main():
    app = QApplication(sys.argv)

    window = PasswordManagerWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()