from PyQt6.QtWidgets import QApplication, QMainWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()   # ← calls the parent QMainWindow __init__
        
        # Now you can set up your window
        self.setWindowTitle("Financial Progress Dashboard")
        self.setGeometry(25, 25, 900, 700)  # x, y, width, height