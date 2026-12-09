from PyQt6.QtWidgets import QWidget
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QColor

class DesktopPet(QWidget):
    def __init__(self):
        super().__init__()
        self.set_upwindow()
        
    def set_upwindow(self):
        
        
        self.setWindowTitle("AI Desktop Pet")

        self.resize(700, 700)

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint|Qt.WindowType.WindowStaysOnTopHint|Qt.WindowType.Tool)  


        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

    def paintEvent(self,event):

        painter = QPainter(self)

        painter.fillRect(self.rect(), QColor(100, 150, 255, 150))

        painter.end()





