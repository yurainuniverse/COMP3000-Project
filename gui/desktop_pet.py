from PyQt6.QtWidgets import QLabel, QWidget
from PyQt6.QtCore import Qt
from pathlib import Path
from PyQt6.QtGui import QPixmap


class DesktopPet(QWidget):
    def __init__(self):
        super().__init__()

        self.drag_position=None
        self.set_upwindow()
        self.set_upimage()
        
    def set_upwindow(self):
        
        
        self.setWindowTitle("AI Desktop Pet")

        self.resize(300, 300)

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint|Qt.WindowType.WindowStaysOnTopHint|Qt.WindowType.Tool)  


        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)




    def set_upimage(self):


        image_path=Path(__file__).resolve().parent.parent/"assets"/"pet"/"idle.png"


        pixmap=QPixmap(str(image_path))


        if pixmap.isNull():
            raise RuntimeError("Failed to load image")

        pixmap=pixmap.scaled(
             300,300,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation
        )



        self.pet_label=QLabel(self)

        self.pet_label.setPixmap(pixmap)

        self.pet_label.resize(pixmap.size())

        self.setFixedSize(pixmap.size())
        self.pet_label.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)


    def mousePressEvent(self, event):
        
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()



    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.MouseButton.LeftButton and self.drag_position is not None:
            self.move(event.globalPosition().toPoint() - self.drag_position)
            event.accept()


    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_position = None
            event.accept()



    