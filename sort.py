import numpy as np

import pyqtgraph as pg
from pyqtgraph.Qt import QtCore

data_size = 100 # number of numbers that will be sorted

# create outer window
win = pg.GraphicsLayoutWidget(show=True, title="Sorting Algorithms Visualized")
win.resize(1400,800)

data = np.random.randint(1, 101, size=(10, data_size)) # generate random numbers between 1 and 100
x_values = np.arange(data_size) # x axis values
ptr = 0 # points at the current dataset
plots = [] # holds bar graphs

def update_plot():
    """
    Updates all graphs with next iteration of their associated sort algorithm.
    """
    global ptr
    plots[0].setData(data[ptr])
    ptr = (ptr + 1) % len(data)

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
    plt_win = win.addPlot(title=title)
    plt = plt_win.plot(y=data[ptr], pen='w', fillLevel=0.0, brush=(0, 255, 0))
    plt_win.showGrid(x=True, y=False)
    #plt_win.setLabel('left', 'Numbers')
    #plt_win.setLabel('bottom', 'Order')
    plt_win.enableAutoRange('xy', False)
    plots.append(plt)

if __name__ == '__main__':
    count = 0
    for title in ('Updating Plot Test', 'Bubble Sort', 'Quick Sort', 'Random Sort', 'Select Sort', 'Sort 1', 'Sort 2', 'Sort 3', 'Sort 4'):
        add_plot(title)
        ptr = (ptr + 1) % len(data)
        if (count + 1) % 3 == 0:
            win.nextRow()
        count += 1
    timer = start_timer(50)
    pg.exec()
