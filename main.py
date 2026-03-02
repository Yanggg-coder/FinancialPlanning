# Native imports
import os
import sys

# pip imports
from PyQt6.QtWidgets import QApplication

# User defined imports
import MainWindow

# Setup the investments .csv filepaths
investments_data = "Budget With Yaya - Investments.csv"
investments_path = os.path.join('.', investments_data)




if __name__ == "__main__":
    print('main.py is running as the top-level module')

    print('starting GUI display...')

    # Setup Qt window application
    app = QApplication(sys.argv)
    window = MainWindow.MainWindow(investments_path)
    window.show()
    sys.exit(app.exec())

