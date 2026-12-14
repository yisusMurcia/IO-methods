import unittest

from PySide6.QtWidgets import QApplication

from view.objective_function_view import ObjectiveFunctionView
from view.problem_entry_view import ProblemEntryView


class TestProblemEntryView(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_view_can_be_created(self):
        view = ProblemEntryView(None)
        self.assertIsNotNone(view)
        view.close()

    def test_clean_problem_removes_constraints_and_resets_constraint_views(self):
        view = ProblemEntryView(None)
        view.add_constraint()
        view.add_constraint()

        view.clean_problem()

        self.assertEqual(view._ProblemEntryView__constraint_layout.layout().count(), 1)
        self.assertEqual(len(view._ProblemEntryView__constraints_views), 1)
        view.close()

    def test_objective_function_clean_all_resets_widgets_and_variables(self):
        view = ObjectiveFunctionView(["x1", "x2"])

        view.clean_all()
        view.add_variable("x1")

        self.assertEqual(view.objective_input.layout().count(), 2)
        self.assertEqual(view.build_objective_function().coefficients, [0.0])
        view.close()
