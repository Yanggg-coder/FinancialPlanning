

#pip imports
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import pandas as pd

# Initialize the chart widget using FigureCanvas support
class ChartWidget(FigureCanvas):

    # Call the class and superclass constructors
    def __init__(self, parent=None):
        fig = Figure(figsize=(6, 3))
        super().__init__(fig)
        self.setParent(parent)
        self.ax = fig.add_subplot(111)

    
    def plot(self, df, headers_to_plot):
        self.ax.clear()  # clear old lines


        # Convert Date column to datetime
        # date = pd.to_datetime(df['Date'], errors='coerce')
        
        if isinstance(headers_to_plot, str):
            headers_to_plot = [headers_to_plot]

        # Extract the date before the loop
        date = df['Date']
        for header in headers_to_plot:
  
            # Remove $ and commas, then convert to float
            plot_data = df[header].replace('[\$,]', '', regex=True).astype(float) / 1e3
            self.ax.plot(date, plot_data, marker='o', linestyle='-', label=header)
    
        self.ax.set_xlabel("Date")
        self.ax.set_ylabel("Value ($ thousands)")
        self.ax.grid(True)

        if len(headers_to_plot) > 0:
            self.ax.legend()  # shows which line is which
        self.draw()
            