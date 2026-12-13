import unittest

from dto.constraint import Constraint
from dto.objective_function import ObjectiveFunction
from dto.solution_container import GraphicalSolutionContainer, SolutionContainer
from logical.graphical_method_solver import GraphicalMethodSolver
from services.solver_service import SolverService


class TestSolverReturnsContainer(unittest.TestCase):
    def test_graphical_solver_returns_optimal_solution_container(self):
        objective_function = ObjectiveFunction([3, 2], True)
        constraints = [
            Constraint([1, 0], "<=", 4),
            Constraint([0, 1], "<=", 3),
            Constraint([1, 1], "<=", 5),
        ]

        solution = GraphicalMethodSolver().solve(objective_function, constraints)

        self.assertIsInstance(solution, GraphicalSolutionContainer)
        self.assertTrue(solution.solved)
        self.assertEqual(solution.values, {"x1": 4.0, "x2": 1.0, "Z": 14.0})
        self.assertIn([4.0, 1.0], solution.intersections)

    def test_solver_service_returns_solution_container(self):
        service = SolverService()
        service.set_solver_strategy(GraphicalMethodSolver())

        solution = service.solve(
            ObjectiveFunction([1, 1], True),
            [
                Constraint([1, 0], "<=", 2),
                Constraint([0, 1], "<=", 2),
            ],
        )

        self.assertIsInstance(solution, SolutionContainer)
        self.assertTrue(solution.solved)


if __name__ == "__main__":
    unittest.main()
