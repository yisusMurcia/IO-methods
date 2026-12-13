from __future__ import annotations
from PySide6.QtWidgets import QHBoxLayout, QLabel, QComboBox, QPushButton, QWidget, QVBoxLayout
from view.constraint_view import ConstraintView
from view.objective_function_view import ObjectiveFunctionView
from logical.graphical_method_solver import GraphicalMethodSolver
from services.solver_service import SolverService
from dto.solution_container import GraphicalSolutionContainer, SimplexSolutionContainer
from logical.simplex_strategy import SimplexStrategy
from view.graphical_method_view import GraphicalMethodView
from view.simplex_result_view import SimplexResultView

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from view.main_window import MainWindow


class ProblemEntryView(QWidget):
    def __init__(self, main_window: MainWindow):
        super().__init__()

        self.__solver_service: SolverService = SolverService()
        self.__variables_names = ["x1"]
        self.__main_window = main_window
        self.__obj_func_view: ObjectiveFunctionView = ObjectiveFunctionView(self.__variables_names)
        self.__constraints_views: list[ConstraintView] = [ConstraintView(self.__variables_names)]

        self.__constraint_layout = QWidget()
        self.__constraint_layout.setLayout(QVBoxLayout())
        self.__constraint_layout.layout().addWidget(self.__constraints_views[0])

        self.__variable_names_view = QLabel()
        self.__add_constraint_button = QPushButton("Add constraint")
        self.__add_variable_button = QPushButton("Add variable")
        self.__add_variable_button.clicked.connect(self.add_variable)
        self.__add_constraint_button.clicked.connect(self.add_constraint)

        self.__add_widget = QWidget()
        self.__add_widget.setLayout(QHBoxLayout())
        self.__add_widget.layout().addWidget(self.__add_variable_button)
        self.__add_widget.layout().addWidget(self.__add_constraint_button)

        self.__strategy_selection = QComboBox()
        self.__strategy_selection.addItems(["Graphical Method", "Simplex Method (Big m)"])
        self.__strategy_selection.currentTextChanged.connect(self.define_strategy)
        self.__solve_button = QPushButton("Solve")
        self.__solve_button.clicked.connect(self.solve_problem)

        self.__clean_problem_button = QPushButton("Clean problem")
        self.__clean_problem_button.clicked.connect(self.clean_problem)
        self.__solve_widget = QWidget()
        self.__solve_widget.setLayout(QHBoxLayout())
        self.__solve_widget.layout().addWidget(self.__strategy_selection)
        self.__solve_widget.layout().addWidget(self.__clean_problem_button)
        self.__solve_widget.layout().addWidget(self.__solve_button)


        central_widget = QWidget()

        layout = QVBoxLayout(central_widget)
        self.setLayout(layout)
        layout.addWidget(self.__variable_names_view)
        layout.addWidget(self.__obj_func_view)
        layout.addWidget(self.__constraint_layout)
        layout.addWidget(self.__add_widget)
        layout.addWidget(self.__solve_widget)


        self.setWindowTitle("Problem Entry")
        self.resize(400, 200)

    def add_variable(self):
        if(len(self.__variables_names) == 2):
            self.__strategy_selection.setCurrentText("Simplex Method (Big m)")
            self.__strategy_selection.setEnabled(False)
        varname: str = "x"+str(len(self.__variables_names)+1)
        self.__variables_names.append(varname)
        self.__obj_func_view.add_variable(varname)
        self.update_variable_names_view()
        for constraint_view in self.__constraints_views:
            constraint_view.add_variable(varname)

    def update_variable_names_view(self):
        self.__variable_names_view.setText("Variables: "+", ".join(self.__variables_names))

    def add_constraint(self):
        constraint_view = ConstraintView(self.__variables_names)
        self.__constraints_views.append(constraint_view)
        self.__constraint_layout.layout().addWidget(constraint_view)

    def solve_problem(self):
        objective_function = self.__obj_func_view.build_objective_function()
        constraints = [constraint_view.build_constraint() for constraint_view in self.__constraints_views]
        solution = self.__solver_service.solve(objective_function, constraints)
        if isinstance(solution, SimplexSolutionContainer):
            solution_view = SimplexResultView(solution)
        elif isinstance(solution, GraphicalSolutionContainer):
            solution_view = GraphicalMethodView(solution, constraints, objective_function)
        else:
            raise TypeError(f"Unsupported solution container: {type(solution).__name__}")
        solution_view.close_button.clicked.connect(
            lambda: self.__main_window.change_view_to_problem_entry()
        )
        self.__main_window.change_view(solution_view)

    def define_strategy(self, strategy: str):
        if strategy == "Graphical Method":
            self.__solver_service.set_solver_strategy(GraphicalMethodSolver())
        elif strategy == "Simplex Method (Big m)":
            self.__solver_service.set_solver_strategy(SimplexStrategy())

    def clean_problem(self):
        self.__variables_names = ["x1"]
        self.__obj_func_view.clean_all()
        self.__obj_func_view.add_variable("x1")
        while self.__constraint_layout.layout().count() > 0:
            item = self.__constraint_layout.layout().itemAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()
            else:
                self.__constraint_layout.layout().removeItem(item)
        self.add_constraint()
        self.update_variable_names_view()