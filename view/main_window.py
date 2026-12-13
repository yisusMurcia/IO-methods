import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from PySide6.QtWidgets import QMainWindow, QStackedWidget, QWidget
from view.problem_entry_view import ProblemEntryView

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.stack = QStackedWidget()

        self.problem_entry_view = ProblemEntryView(self)

        self.stack.addWidget(self.problem_entry_view)

        self.setCentralWidget(self.stack)
        self.setWindowTitle("Linear Programming Solver")
        self.resize(600, 400)

    def open_problem_entry_view(self):
        self.problem_entry_view = ProblemEntryView(self)
        self.problem_entry_view.show()

    def change_view(self, view: QWidget):
        self.stack.addWidget(view)
        self.stack.setCurrentWidget(view)

    def change_view_to_problem_entry(self):
        self.stack.removeWidget(self.stack.currentWidget())
        self.stack.setCurrentWidget(self.problem_entry_view)