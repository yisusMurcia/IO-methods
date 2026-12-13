import sys
import os

from logical.simplex_strategy import SimplexStrategy

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from dto.constraint import Constraint
from dto.objective_function import ObjectiveFunction
from dto.solution_container import SimplexSolutionContainer
import unittest

class TestSimplex(unittest.TestCase):
    def test_simplex_maximization(self):
        objective_function = ObjectiveFunction([3, 2], True)
        constraints = [
            Constraint([1, 1], "<=", 4),
            Constraint([2, 1], "<=", 5),
        ]

        solution = SimplexStrategy().solve(objective_function, constraints)

        self.assertIsInstance(solution, SimplexSolutionContainer)
        self.assertTrue(solution.solved)
        self.assertAlmostEqual(solution.values["x1"], 1.0)
        self.assertAlmostEqual(solution.values["x2"], 3.0)
        self.assertAlmostEqual(solution.values["Z"], 9.0)
        self.assertEqual(objective_function.var_names, ["x1", "x2"])

    def test_simplex_minimization_with_artificial_variable(self):
        objective_function = ObjectiveFunction([1, 1], False)
        constraints = [
            Constraint([1, 1], ">=", 4),
            Constraint([1, 0], "<=", 3),
            Constraint([0, 1], "<=", 3),
        ]

        solution = SimplexStrategy().solve(objective_function, constraints)

        self.assertTrue(solution.solved)
        self.assertAlmostEqual(solution.values["x1"], 3.0)
        self.assertAlmostEqual(solution.values["x2"], 1.0)
        self.assertAlmostEqual(solution.values["Z"], 4.0)

    def test_simplex_minimization_with_nonbinding_upper_bound(self):
        solution = SimplexStrategy().solve(
            ObjectiveFunction([1], False),
            [Constraint([1], "<=", 5)],
        )

        self.assertTrue(solution.solved)
        self.assertAlmostEqual(solution.values["x1"], 0.0)
        self.assertAlmostEqual(solution.values["Z"], 0.0)

if __name__ == '__main__':
    unittest.main()