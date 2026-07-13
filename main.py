import sys
from PyQt6.QtWidgets import QApplication
from gui import MainWindow
from mail import sending_mail


def handle_submitted_data(webname,username, password):
    sending_mail(web=webname,username=username, password=password)


def main():
    app = QApplication(sys.argv)

    # Create Object
    window = MainWindow()
    window.data_submitted.connect(handle_submitted_data)
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()