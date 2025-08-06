from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QApplication, QMainWindow
import sys


class MyWindow(QMainWindow):
    def __init__(self):
        super(MyWindow, self).__init__()
        self.setGeometry(700,300,600,450) # sets location and with/hight (x,y,w,H)
        self.setWindowTitle("Test window") # sets title
        self.initUI()

    def initUI(self):
        # what to put inside the window
        self.label = QtWidgets.QLabel(self)
        self.label.setText("my first label")
        self.label.move(50,50)

        self.b1 = QtWidgets.QPushButton(self)
        self.b1.setText("click me")
        self.b1.clicked.connect(self.clicked)

    def clicked(self):
        self.label.setText("you pressed the button")
        self.update()

    def update(self):
        self.label.adjustSize()

def window():

    # set up the window
    app = QApplication(sys.argv)
    win = MyWindow()

    # show and what to do when exit
    win.show()
    sys.exit(app.exec())

window()