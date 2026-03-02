
# pip imports
import pandas as pd
from PyQt6.QtWidgets import (
    QApplication, QMainWindow,
    QTableWidget, QTableWidgetItem,
    QVBoxLayout, QHBoxLayout,
    QWidget, QHeaderView,
    QGridLayout, QLabel,
    QCheckBox, QSizePolicy
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import pyqtSignal, pyqtSlot, QObject


# User-defined imports
import ChartWidget

class MainWindow(QMainWindow):
    
    def __init__(self,investments_path):
        super().__init__()   # ← calls the parent QMainWindow __init__
        
        # Now you can set up your window
        self.setWindowTitle("Financial Progress Dashboard")
        self.setGeometry(25, 25, 1400, 700)  # x, y, width, height

        # Create a central widget
        self.centralWidget = QWidget()
        
        # Read in the current investments data
        self.read_investment_csv(investments_path)

        # Create a VBoxLayout for the plots
        self.plotHBox   = QHBoxLayout()

        # Create a QGridLayout for data selection
        self.selectionGrid = QGridLayout()
        
        # Setup the QGrid for selecting financial data
        self.setup_grid()
        
        # Setup the plots for current investment performance
        self.setup_plots()

        # Change the stretch to show more of the canvas    
        self.plotHBox.setStretch(0,1)
        self.plotHBox.setStretch(1,7)

        # Setup the table for displaying investments data
        self.setup_table()

        # Create a QVBoxLayout and add the table to it
        self.centralLayout = QVBoxLayout()
        self.centralLayout.addLayout(self.plotHBox)
        self.centralLayout.addWidget(self.table)


        # Change the stretch to show more of the canvas
        self.centralLayout.setStretch(0, 3)  # canvas
        self.centralLayout.setStretch(1, 2)  # table
        

        # Add the central layout to the central widget
        self.centralWidget.setLayout(self.centralLayout)

        # Now, set the central widget
        self.setCentralWidget(self.centralWidget)
    

    # Read the investments comma separated value data
    def read_investment_csv(self,investments_path):
        
        # Read the data into a data frame
        self.df = pd.read_csv(investments_path)

        if self.df is None:
            raise TypeError(f"self.df is NoneType")

        # Print the data out for confirmation
        print(self.df.head())  # first 5 rows

        # Figure out the size of dataframe
        self.headers                = self.df.columns
        self.headers_index_list     = list(self.headers)
        self.df_size                = self.df.size
        self.df_n_cols              = len(self.headers_index_list)
        self.df_n_rows              = self.df_size  / self.df_n_cols

        # Make sure integer division is possible
        if self.df_size.is_integer():
            self.df_size = int(self.df_size)
        else:
            raise ValueError("Cannot convert float to int for self.df_size")

        if self.df_n_rows.is_integer():
            self.df_n_rows = int(self.df_n_rows)
        else:
            raise ValueError("Cannot convert float to int for self.df_n_rows")


        # Display the size for confirmation
        print(f'Table size info:\ntotal elements = {self.df_size }\nn_rows = {self.df_n_rows}\nn_cols = {self.df_n_cols}')

    # Setup a QGrid to store data selections
    def setup_grid(self):

        # The data is stored as the first column, so we should skip that
        for idx, value in enumerate(self.headers_index_list):

            if idx == 0:
                label_temp  = QLabel("Select Data:")
                self.selectionGrid.addWidget(label_temp,idx,0) # widget, row, column
                label_temp  = QLabel("Y/N")
                self.selectionGrid.addWidget(label_temp,idx,1) # widget, row, column
            else:     
                # Add the header as a QLabel
                label_temp  = QLabel(self.headers_index_list[idx])
                self.selectionGrid.addWidget(label_temp,idx,0) # widget, row, column
    
                # Add a QCheckBox for selection
                check_box   = QCheckBox()     
                check_box.toggled.connect(lambda checked, i=idx: self.update_plots(checked, i))
                self.selectionGrid.addWidget(check_box,idx,1) # widget, row, column

        VBox = QVBoxLayout()
        VBox.addLayout(self.selectionGrid)
        VBox.addStretch()


        # Add the selection grid to the HBox 
        self.plotHBox.addLayout(VBox)
 

    
    # Setup a Figure Canvas from the imported ChartWidgets class
    def setup_plots(self):

        # Create a Canvas object
        self.canvas     = ChartWidget.ChartWidget()
        self.canvas.plot(self.df,self.headers_index_list[1])

        self.plotHBox.addWidget(self.canvas)

        # Initialize a set to keep track of the selected data for plotting
        self.selected_headers = set()
    
    @pyqtSlot()
    def update_plots(self, checked, idx):
        print(f"check box '{self.headers_index_list[idx]}' pressed. value is {checked}")
          
        if checked:
            self.selected_headers.add(self.headers_index_list[idx])
        else:
            self.selected_headers.discard(self.headers_index_list[idx])
        self.canvas.plot(self.df, list(self.selected_headers))

    
    # Setup an excel-like table to view the investments data
    def setup_table(self):

        # Create a QTable object
        self.table = QTableWidget()

        # Create a 2D NumPy array from the dataframe values
        data_2d = self.df.values  # This is a 2D NumPy array
        
        # Rows & columns
        self.table.setRowCount(self.df_n_rows)
        self.table.setColumnCount(self.df_n_cols)

        # Column headers
        self.table.setHorizontalHeaderLabels(self.headers_index_list)


        # Make the header font smaller so all the text can fit on the screen
        header_font = QFont()
        header_font.setPointSize(8)
        self.table.horizontalHeader().setFont(header_font)
        
        # Make the font smaller so all the data can fit on the screen     
        data_font = QFont()
        data_font.setPointSize(8)  # smaller font size (default is usually 12)
        self.table.setFont(data_font)

        # Now, go through the data and import it into the QTable
        for i_row in range(self.df_n_rows):
            for i_col in range(self.df_n_cols):
                data_ij = data_2d[i_row,i_col]
                self.table.setItem(i_row,i_col,QTableWidgetItem(str(data_ij)))


        self.table.resizeColumnsToContents()

        # Optionally cap column width so huge cells don't blow up
        min_width = 100
        max_width = 300  # pixels
        for col in range(self.df_n_cols):
            current_width = self.table.columnWidth(col)
            
            # Cap max width
            if current_width > max_width:
                self.table.setColumnWidth(col, max_width)

            # Keep min width
            elif current_width < min_width:       
                self.table.setColumnWidth(col, min_width)

        # Make columns stretch like Excel
        header = self.table.horizontalHeader()

        # Stretch the last column to fill remaining space
        header.setStretchLastSection(True)



        # header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)















