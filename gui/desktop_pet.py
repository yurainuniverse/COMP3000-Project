from PyQt6.QtWidgets import QLabel, QWidget,QMenu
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


        self.original_pixmap=QPixmap(str(image_path))


        if self.original_pixmap.isNull():
            raise RuntimeError("Failed to load image")

        self.pet_label=QLabel(self)

        self.pet_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)

        self.change_pet_size(300)

        
    def change_pet_size(self,size):
        
         pixmap=self.original_pixmap.scaled(
             size,size,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation
        )



        

         self.pet_label.setPixmap(pixmap)

         self.pet_label.resize(pixmap.size())

         self.setFixedSize(pixmap.size())
         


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



    def contextMenuEvent(self, event):

        menu=QMenu(self)

        open_panel=menu.addAction("Main Panel")

        open_panel.setEnabled(False)


        size_menu=menu.addMenu("Pet Size")

        small=size_menu.addAction("Small")

        medium=size_menu.addAction("Medium")

        large=size_menu.addAction("Large")

        
        always_on_top=menu.addAction("Always On Top")


        always_on_top.setCheckable(True)


        always_on_top.setChecked(bool(self.windowFlags() & Qt.WindowType.WindowStaysOnTopHint))


        menu.addSeparator()


         
        exit_action=menu.addAction("exit")


        selected_action=menu.exec(event.globalPos())


        if selected_action==small:
            self.change_pet_size(200)

        elif selected_action==medium:
            self.change_pet_size(300)

        elif selected_action==large:
            self.change_pet_size(400)

        elif selected_action==always_on_top:
            self.toggle_always_on_top()

        elif selected_action==exit_action:
            self.close()



    def toggle_always_on_top(self):

        is_on_top=bool(self.windowFlags() & Qt.WindowType.WindowStaysOnTopHint)


        self.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint,not is_on_top)


        self.show()

  


