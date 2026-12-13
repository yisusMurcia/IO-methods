import sys
import os

from logical.graphical_method_solver import GraphicalMethodSolver
from logical.solver_strategy import SolverStrategy
from dto.solution_container import SolutionContainer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

class SolverService:
    def __init__(self):
        self.__solver_strategy: SolverStrategy = GraphicalMethodSolver()

    def set_solver_strategy(self, solver_strategy):
        self.__solver_strategy = solver_strategy

    def solve(self, objective_function, constraints) -> SolutionContainer:
        if not self.__solver_strategy:
            raise ValueError("No solver strategy set")
        result = self.__solver_strategy.solve(objective_function, constraints)
        return result
