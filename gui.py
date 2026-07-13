from PyQt6.QtWidgets import QMainWindow, QLabel, QLineEdit, QPushButton
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import Qt,pyqtSignal
from PyQt6.QtGui import QPixmap
from password import genarate_password

class MainWindow(QMainWindow):
    data_submitted = pyqtSignal(str, str,str)  #Getting output to this

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Password Generator")
        self.setGeometry(100, 100, 600, 700) #Setting the window
        self.setWindowIcon(QIcon("icon.png")) #Setting Icon
        self.web_box = QLineEdit(self)
        self.user_name_box = QLineEdit(self)
        self.password_box = QLineEdit(self)
        self.submit_button = QPushButton("Submit",self)
        self.initUI()

    def initUI(self):
        #Image Label
        image_label = QLabel(self)
        image_label.setGeometry(0,0,200,200)
        pixmap = QPixmap("pic.png")

        image_label.setPixmap(pixmap)  # putting the image to label
        image_label.setScaledContents(True)
        image_label.setGeometry((self.width() - image_label.width())//2,
                        0,
                          image_label.width(),
                          image_label.height()
                          )

        #User Name and Password labels
        label_web = QLabel("Website Name :", self)
        label_web.setGeometry(30, 250, 200, 100)
        label_web.setStyleSheet("font-size: 25px;"
                                 "font-family: cursive;")

        label_user = QLabel("User Name :",self)
        label_user.setGeometry(30,350,200,100)
        label_user.setStyleSheet("font-size: 25px;"
                                 "font-family: cursive;")
        label_password = QLabel("Password :",self)
        label_password.setGeometry(30,450,200,100)
        label_password.setStyleSheet("font-size: 25px;"
                                    "font-family: cursive;")
        label_web.setAlignment(Qt.AlignmentFlag.AlignRight)
        label_user.setAlignment(Qt.AlignmentFlag.AlignRight)  #Text align to right
        label_password.setAlignment(Qt.AlignmentFlag.AlignRight) #Text align to right

        #User name and Password Enter box
        self.web_box.setGeometry(250,250,200,40)
        self.web_box.setStyleSheet("font-size: 20px;"
                                         "font-family: sans-serif;")
        self.web_box.setPlaceholderText("Enter Website Name")

        self.user_name_box.setGeometry(250,350,200,40)
        self.user_name_box.setStyleSheet("font-size: 20px;"
                                     "font-family: sans-serif;")
        self.user_name_box.setPlaceholderText("Enter Username")

        self.password_box.setGeometry(250, 450, 200, 40)
        self.password_box.setStyleSheet("font-size: 20px;"
                                    "font-family: sans-serif;")
        self.password_box.setPlaceholderText("Enter Password")

        #Buttons

        self.submit_button.setGeometry(75,600,170,40)
        self.submit_button.setStyleSheet("font-size: 20px;"
                                 "font-family: sans-serif;")
        password_button = QPushButton("Generate Password",self)
        password_button.setGeometry(350,600,200,40)
        password_button.setStyleSheet("font-size: 17px;"
                                 "font-family: sans-serif;")

        self.submit_button.clicked.connect(self.submit)
        password_button.clicked.connect(self.genarate)

    def submit(self):  #Submit Button function
        text_web = self.web_box.text()
        text_user =  self.user_name_box.text()
        text_pass = self.password_box.text()
        self.data_submitted.emit(text_web,text_user, text_pass)
        self.submit_button.setDisabled(True)


    def genarate(self): #Creating strong password
        text_pass = genarate_password().crete_password()
        self.password_box.setText(text_pass)




