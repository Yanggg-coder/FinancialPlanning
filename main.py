# Native imports
import os
import sys

# pip imports
import pandas as pd
from PyQt6.QtWidgets import QApplication

# User defined imports
import MainWindow

# Setup the investments .csv filepaths
investments_data = "Budget With Yaya - Investments.csv"
investments_path = os.path.join('.', investments_data)

# Read the data into a data frame
df = pd.read_csv(investments_path)

# Print the data out for confirmation
print(df.head())  # first 5 rows
print(df.tail())  # last 5 rows

if __name__ == "__main__":
    print('main.py is running as the top-level module')

    print('starting GUI display...')

    # Setup Qt window application
    app = QApplication(sys.argv)
    window = MainWindow.MainWindow()
    window.show()
    sys.exit(app.exec())