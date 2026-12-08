import sys
from PyQt6.QtWidgets import QApplication
from gui.desktop_pet import DesktopPet



from database.database_manager import init_database

def main():
    init_database()
    app = QApplication(sys.argv)
    pet = DesktopPet()
    pet.show()
    sys.exit(app.exec())
    

   
if __name__ == "__main__":
       main()