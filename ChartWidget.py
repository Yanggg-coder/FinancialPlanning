

#pip imports
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

# Initialize the chart widget using FigureCanvas support
class ChartWidget(FigureCanvas):
    def __init__(self, parent=None):
        fig = Figure(figsize=(6, 3))
        super().__init__(fig)
        self.setParent(parent)
        self.ax = fig.add_subplot(111)

    def plot(self, df):
        self.ax.clear()
        # # Example: plot Value column over Date
        self.ax.plot(df['Date'], df['Nick Personal'], marker='o', linestyle='-')
        # self.ax.set_title("Projected Portfolio Value")
        self.ax.set_xlabel("Date")
        self.ax.set_ylabel("Value ($)")
        self.ax.grid(True)
        self.draw()
        