import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from logical.solver_strategy import SolverStrategy
from dto.constraint import Constraint
from dto.objective_function import ObjectiveFunction
from dto.solution_container import GraphicalSolutionContainer
import numpy as np

class GraphicalMethodSolver(SolverStrategy):

    def __init__(self, epsilon: float = 1e-6):
        self.epsilon = epsilon

    def solve(self, objective_function: ObjectiveFunction, constraints: list[Constraint]) -> GraphicalSolutionContainer:
        self.__objective_function = objective_function
        self.__constraints = constraints
        fasiable_intersections = [intersection for intersection in self.__build_intersections() if self.__evaluate_fasiability_intersection(intersection)]
        intersections = [intersection.tolist() for intersection in fasiable_intersections]
        max_value = 0
        optimal_point = None
        for intersection in fasiable_intersections:
            value = self.__evaluate_in_z(intersection)
            if optimal_point is None or (self.__objective_function.is_max and value > max_value) or (not self.__objective_function.is_max and value < max_value):
                max_value = value
                optimal_point = intersection
        values = {}
        if optimal_point is not None:
            values = {
                name: float(value)
                for name, value in zip(objective_function.var_names, optimal_point.tolist())
            }
            values["Z"] = float(max_value)
        return GraphicalSolutionContainer(
            solved=optimal_point is not None,
            values=values,
            intersections=intersections,
        )

    def __build_intersections(self)-> list[np.ndarray]:
        intersections = []
        for i in range(len(self.__constraints)):
            #Append plane intersections
            for val in self.__constraints[i].coefficients:
                intersections.append(np.array([self.__constraints[i].value if val == coef else 0 for coef in self.__constraints[i].coefficients]))
            for j in range(i + 1, len(self.__constraints)):
                intersection = self.__calculate_intersection(self.__constraints[i], self.__constraints[j])
                if intersection is not None:
                    intersections.append(intersection)
        return intersections

    def __calculate_intersection(self, constraint1: Constraint, constraint2: Constraint)-> np.ndarray | None:
        a = np.array([constraint1.coefficients, constraint2.coefficients])
        b = np.array([constraint1.value, constraint2.value])
        try:
            solution = np.linalg.solve(a, b)
            if np.all(solution >= -self.epsilon):  # Check if the solution is in the first quadrant (non-negative)
                return solution
            else:
                return None
        except np.linalg.LinAlgError:
            return None

    def __evaluate_fasiability_intersection(self, intersection: np.ndarray) -> bool:
        for constraint in self.__constraints:
            val = np.dot(constraint.coefficients, intersection)
            if constraint.relation == "<=" and val > constraint.value + self.epsilon:
                return False
            elif constraint.relation == ">=" and val < constraint.value - self.epsilon:
                return False
            elif constraint.relation == "=" and abs(val - constraint.value) > self.epsilon:
                return False
        return True
    
    def __evaluate_in_z(self, intersection: np.ndarray) -> float:
        return np.dot(self.__objective_function.coefficients, intersection)