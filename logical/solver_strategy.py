from abc import ABC, abstractmethod

from dto.solution_container import SolutionContainer

class SolverStrategy(ABC):
    @abstractmethod
    def solve(self, objective_function, constraints) -> SolutionContainer:
        pass
