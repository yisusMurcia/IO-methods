from PySide6.QtWidgets import QLabel, QWidget, QVBoxLayout
from dto.constraint import Constraint
from dto.objective_function import ObjectiveFunction
from dto.solution_container import GraphicalSolutionContainer
from view.graph_view import GraphView
from logical.sensitivity.graphical_method_sensitivity_analyzer import GraphicMethodSensibilityAnalizer

from view.solution_view import SolutionView


class GraphicalMethodView(SolutionView):
    def __init__(
        self,
        solution: GraphicalSolutionContainer,
        constraints: list[Constraint],
        objective_function: ObjectiveFunction,
    ):
        super().__init__(objective_function.var_names)
        self.__solution = solution
        self.__constraints = constraints
        self.__optimal_vars_values = [solution.values[name] for name in objective_function.var_names if name in solution.values]
        self.__optimal_val = solution.values.get("Z")
        self.__objective_function = objective_function
        if self.__optimal_val is not None and len(self.__optimal_vars_values) == 2:
            value_view = QLabel(
                f"Optimal Value: {self.__optimal_val} \n with x1 {self.__optimal_vars_values[0]} "
                f"and x2 {self.__optimal_vars_values[1]}"
            )
        else:
            value_view = QLabel("No optimal value")
        layout = QVBoxLayout()
        layout.addWidget(self.close_button)
        if self.__optimal_val is not None and len(self.__optimal_vars_values) == 2:
            graph_view = GraphView(self.__constraints)
            layout.addWidget(graph_view)
        layout.addWidget(value_view)
        self.setCentralWidget(QWidget())
        self.centralWidget().setLayout(layout)
        self.setWindowTitle("Graph View")
        self.resize(400, 300)

    def render_solution(self) -> QWidget:
        return self.centralWidget()

    def sensitibility_analysis(self, layout):
        analizer = GraphicMethodSensibilityAnalizer(self.__optimal_val, self.__optimal_vars_values, self.__constraints, self.__objective_function.coefficients)
        analyzed_vars_label = QLabel(analizer.analyze_vars())
        analyzed_resources_label = QLabel(analizer.analyze_resources())
        layout.addWidget(analyzed_vars_label)
        layout.addWidget(analyzed_resources_label)