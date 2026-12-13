import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from dto.constraint import Constraint
import numpy as np
from typing import Optional, Tuple

class GraphicMethodSensibilityAnalizer:
    def __init__(self, max_value: float, optimal_point: list[float], constraints: list[Constraint], objective_values: list[float]):
        self.__max_value = max_value
        self.__optimal_point = optimal_point
        self.__constraints = constraints
        self.__objective_values = objective_values
        self.__active_constraints = self.__get_active_constraints(self.__optimal_point)

    def analyze_vars(self)->str:
        analysis = "Sensitivity Analysis for Decision Variables (in Z):\n"
        if len(self.__active_constraints) < 2:
            return analysis + "Not enough active constraints at the optimal vertex to perform variable sensitivity analysis.\n"

        slope = self.__get_slope(self.__objective_values)
        slopes = [self.__get_slope(c.coefficients) for c in self.__active_constraints]
        slopes.sort()
        if slope != float('inf'):
            #x1
            c1 = [-s*self.__objective_values[1] - self.__objective_values[0] for s in slopes]
            if self.__objective_values[1] > 0:
                c1.reverse()
            
            analysis+= f"x1: {c1[0] if c1[0] != None else "-∞"} <= d <= {c1[1] if c1[1] != None else "∞"}\n"

            #x2
            c2 = [-self.__objective_values[0]/s - self.__objective_values[1] if s != 0 else None for s in slopes]

            if self.__objective_values[1] > 0:
                c2.reverse()

            analysis+= f"x2: {c2[0] if c2[0] != None else "-∞"} <= d <= {c2[1] if c2[1] != None else "∞"}"
            
        return analysis
    
    def __get_active_constraints(self, point: list[float])-> list[Constraint]:
        if point is None:
            return []
        return [constraint for constraint in self.__constraints if self.__is_active_constraint(constraint, point)]

    def __get_intersection(self, value: float)-> list[Constraint]:
        for i in range(len(self.__constraints)):
            for j in range(i + 1, len(self.__constraints)):
                intersection = self.__calculate_intersection(self.__constraints[i], self.__constraints[j])
                if intersection is not None:
                    if np.isclose(np.dot(self.__constraints[0].coefficients, intersection), value, atol=1e-6):
                        return [self.__constraints[i], self.__constraints[j]]
        return None

    def __calculate_intersection(self, constraint1: Constraint, constraint2: Constraint) -> Optional[np.ndarray]:
        a = np.array([constraint1.coefficients, constraint2.coefficients])
        b = np.array([constraint1.value, constraint2.value])
        try:
            return np.linalg.solve(a, b)
        except np.linalg.LinAlgError:
            return None
    
    def analyze_resources(self)->str:
        analysis = "Sensitivity Analysis of Resources:\n"
        active_constraints = [constraint for constraint in self.__constraints if self.__is_active_constraint(constraint, self.__optimal_point)]
        if len(active_constraints) < 2:
            return analysis + "Not enough active constraints at the optimal vertex to perform RHS sensitivity analysis.\n"

        for index, constraint in enumerate(self.__constraints):
            analysis += self.__analyce_resource(index, constraint, active_constraints) + "\n"
        return analysis

    def __get_slope(self, values: list[float])-> float:
        return - values[0] / values[1] if values[1] != 0 else float('inf')
    
    def __analyce_resource(self, index: int, analyzed_constraint: Constraint, active_constraints: list[Constraint])->str:
        analysis = f"Constraint {index + 1} + d: "
        if not self.__is_active_constraint(analyzed_constraint, self.__optimal_point):
            return analysis + "not active at optimal vertex; range not determined."

        partner = self.__find_active_partner(analyzed_constraint, active_constraints)
        if partner is None:
            return analysis + "no second active constraint found to determine RHS range."

        feasible_range = self.__calculate_rhs_range(analyzed_constraint, partner)
        if feasible_range is None:
            return analysis + "no feasible range."

        lower, upper = feasible_range
        lower_text = str(lower) if lower != float("-inf") else "-∞"
        upper_text = str(upper) if upper != float("inf") else "∞"
        return analysis + f"{lower_text} <= d <= {upper_text}"
    
    def __get_fasible_intersection(self, analyzed_constraint: Constraint, partner_constraint: Constraint)-> tuple[np.ndarray, np.ndarray]:
        a = np.array([analyzed_constraint.coefficients, partner_constraint.coefficients])
        b0 = np.array([analyzed_constraint.value, partner_constraint.value])
        b1 = np.array([analyzed_constraint.value + 1, partner_constraint.value])

        try:
            p0 = np.linalg.solve(a, b0)
            p1 = np.linalg.solve(a, b1)
            return p0, p1
        except np.linalg.LinAlgError:
            raise ValueError("Active constraints are parallel or degenerate; cannot compute feasible intersection.")

    def __is_active_constraint(self, constraint: Constraint, point: list[float])-> bool:
        if point is None:
            return False
        return np.isclose(np.dot(constraint.coefficients, point), constraint.value, atol=1e-9)

    def __find_active_partner(self, analyzed_constraint: Constraint, active_constraints: list[Constraint])-> Optional[Constraint]:
        for constraint in active_constraints:
            if constraint is analyzed_constraint:
                continue
            intersection = self.__solve_intersection(analyzed_constraint, constraint)
            if intersection is not None and np.allclose(intersection, self.__optimal_point, atol=1e-9):
                return constraint
        for constraint in active_constraints:
            if constraint is not analyzed_constraint:
                return constraint
        return None

    def __solve_intersection(self, constraint1: Constraint, constraint2: Constraint)-> Optional[np.ndarray]:
        a = np.array([constraint1.coefficients, constraint2.coefficients])
        b = np.array([constraint1.value, constraint2.value])
        try:
            return np.linalg.solve(a, b)
        except np.linalg.LinAlgError:
            return None

    def __calculate_rhs_range(self, analyzed_constraint: Constraint, partner_constraint: Constraint)-> Optional[Tuple[float, float]]:
        try:
            p0, p1 = self.__get_fasible_intersection(analyzed_constraint, partner_constraint)
        except ValueError:
            return None

        direction = p1 - p0
        lower = float("-inf")
        upper = float("inf")
        epsilon = 1e-9

        for constraint in self.__constraints:
            if constraint is analyzed_constraint:
                continue

            k = np.dot(constraint.coefficients, direction)
            r = constraint.value - np.dot(constraint.coefficients, p0)

            if abs(k) < epsilon:
                if constraint.relation == "<=" and r < -epsilon:
                    return None
                if constraint.relation == ">=" and r < -epsilon:
                    return None
                if constraint.relation == "=" and abs(r) > epsilon:
                    return None
                continue

            l = r / k
            if constraint.relation == "<=":
                if k > 0:
                    upper = min(upper, l)
                else:
                    lower = max(lower, l)
            elif constraint.relation == ">=":
                if k > 0:
                    lower = max(lower, l)
                else:
                    upper = min(upper, l)
            else:  # equality
                lower = max(lower, l)
                upper = min(upper, l)

            if upper < lower - epsilon:
                return None

        for coordinate, step in zip(p0, direction):
            if abs(step) < epsilon:
                if coordinate < -epsilon:
                    return None
                continue

            limit = -coordinate / step
            if step > 0:
                lower = max(lower, limit)
            else:
                upper = min(upper, limit)

            if upper < lower - epsilon:
                return None

        return lower, upper
