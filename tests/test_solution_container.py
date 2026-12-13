import unittest

from dto.solution_container import (
    GraphicalSolutionContainer,
    SimplexSolutionContainer,
    SolutionContainer,
)
from logical.simplex_strategy import SimplexStrategy


class TestSolutionContainers(unittest.TestCase):
    def test_solution_container_is_abstract(self):
        with self.assertRaises(TypeError):
            SolutionContainer()

    def test_simplex_solution_container_serializes_result(self):
        solution = SimplexSolutionContainer(True, {"x1": 2.0, "Z": 6.0})

        self.assertEqual(
            solution.to_dict(),
            {
                "solved": True,
                "values": {"x1": 2.0, "Z": 6.0},
                "tableaus": [],
                "var_names": [],
                "basic_variables": [],
            },
        )

    def test_graphical_solution_container_serializes_intersections(self):
        solution = GraphicalSolutionContainer(
            True,
            {"x1": 2.0, "x2": 1.0},
            [[2.0, 1.0]],
        )

        self.assertEqual(solution.to_dict()["intersections"], [[2.0, 1.0]])

    def test_simplex_solvers_follow_strategy_hierarchy(self):
        self.assertTrue(issubclass(SimplexSolutionContainer, SolutionContainer))
        self.assertTrue(issubclass(GraphicalSolutionContainer, SolutionContainer))


if __name__ == "__main__":
    unittest.main()
