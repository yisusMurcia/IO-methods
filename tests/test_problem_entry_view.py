import unittest

from PySide6.QtWidgets import QApplication

from view.problem_entry_view import ProblemEntryView


class TestProblemEntryView(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_view_can_be_created(self):
        view = ProblemEntryView(None)
        self.assertIsNotNone(view)
        view.close()
