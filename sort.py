import numpy as np

import pyqtgraph as pg
from pyqtgraph.Qt import QtCore

data_size = 100 # number of numbers that will be sorted

# create outer window
win = pg.GraphicsLayoutWidget(show=True, title="Sorting Algorithms Visualized")
win.resize(1400,800)

data = np.random.randint(1, 101, data_size) # generate random numbers between 1 and 100
x_values = np.arange(data_size) # x axis values
plots = [] # holds bar graphs
y_values = [] # list of numpy.ndarrays of y values for each plot.

def update_plot():
    """
    Updates all graphs with next iteration of their associated sort algorithm.
    """
    y_values[0] = np.random.randint(1, 101, data_size).tolist() # generate random numbers between 1 and 100
    plots[0].setData(y_values[0])

def start_timer(msec: int):
    """
    Starts the timer that allows graphs to be updated.
    Make sure to store the timer returned from this function in a variable, else the timer will be deleted and will not function.
    
    :param msec: Description
    :type msec: int
    """
    timer = QtCore.QTimer()
    timer.timeout.connect(update_plot)
    timer.start(msec)
    return timer

def add_plot(title: str = 'Default Name'):
    """
    Adds a plot with specified title to win (global, type GraphicsLayoutWidget).
    
    :param title: Title of graph.
    :type title: str
    """
    y_values.append(data.tolist())
    plt_win = win.addPlot(title=title)
    plt = plt_win.plot(y=y_values[-1], pen='w', fillLevel=0.0, brush=(0, 255, 0))
    plt_win.showGrid(x=True, y=False)
    plt_win.enableAutoRange('xy', False)
    plots.append(plt)

if __name__ == '__main__':
    count = 0
    for title in ('Updating Plot Test', 'Bubble Sort', 'Quick Sort', 'Random Sort', 'Select Sort', 'Sort 1', 'Sort 2', 'Sort 3', 'Sort 4'):
        add_plot(title)
        if (count + 1) % 3 == 0:
            win.nextRow()
        count += 1
    timer = start_timer(100)
    pg.exec()
