import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from dto.constraint import Constraint
from PySide6.QtWidgets import QWidget, QVBoxLayout
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
import numpy as np

class GraphView(QWidget):
    def __init__(self, constraints: list[Constraint]):
        super().__init__()
        self.constraints = constraints
        self.__graph = Figure()
        self.__graph_canva = FigureCanvasQTAgg(self.__graph)
        layout = QVBoxLayout()
        layout.addWidget(self.__graph_canva)
        self.setLayout(layout)
        self.plot()

    def plot(self):
        x_max = self.get_max_x() * 1.5
        y_max = self.get_max_y() * 1.5
        ax = self.__graph.add_subplot(111)
        ax.set_xlim(0, x_max)
        ax.set_ylim(0, y_max)
        for constraint in self.constraints:
            adapted_constraint = self.__adapt_contraint(constraint)
            if adapted_constraint is not None:
                m, b = adapted_constraint
                x = np.linspace(0, x_max, 100)
                y = m * x + b
                ax.plot(x, y, label=f"{constraint.coefficients[0]}x {(f'+{constraint.coefficients[1]}' if constraint.coefficients[1] > 0 else f'-{abs(constraint.coefficients[1])}')}y {constraint.relation} {constraint.value}")

                if(constraint.relation == "<=" and constraint.coefficients[1] > 0) or (constraint.relation == ">=" and constraint.coefficients[1] < 0):
                    ax.fill_between(x, y, 0, alpha=0.3)
                elif(constraint.relation == "<=" and constraint.coefficients[1] < 0) or (constraint.relation == ">=" and constraint.coefficients[1] > 0):
                    ax.fill_between(x, y, y_max, alpha=0.3)
            else:
                x = constraint.value / constraint.coefficients[0]
                ax.axvline(x=x, label=f"{constraint.coefficients[0]}x {constraint.relation} {constraint.value}")
                if (constraint.relation == "<=" and constraint.coefficients[0] > 0) or (constraint.relation == ">=" and constraint.coefficients[0] < 0):
                    ax.fill_betweenx(np.linspace(0, 0, 100), x, x2=x_max, alpha=0.3)
                elif (constraint.relation == "<=" and constraint.coefficients[0] < 0) or (constraint.relation == ">=" and constraint.coefficients[0] > 0):
                    ax.fill_betweenx(np.linspace(0, y_max, 100), x, x2=0, alpha=0.3)
        ax.legend()
        self.__graph_canva.draw()

    def __adapt_contraint(self, constraint: Constraint)->list[float]: #m, b
        if constraint.coefficients[1] != 0:
            m = -constraint.coefficients[0] / constraint.coefficients[1]
            b = constraint.value / constraint.coefficients[1]
            return [m, b]
        else:
            return None
    def get_max_x(self)->float:
        max_x = 0
        for constraint in self.constraints:
            if constraint.coefficients[0] != 0:
                x = constraint.value / constraint.coefficients[0]
                if x > max_x:
                    max_x = x
        return max_x
    
    def get_max_y(self)->float:
        max_y = 0
        for constraint in self.constraints:
            if constraint.coefficients[1] != 0:
                y = constraint.value / constraint.coefficients[1]
                if y > max_y:
                    max_y = y
        return max_y