from abc import ABCMeta, abstractmethod

from PySide6.QtWidgets import QMainWindow, QPushButton, QWidget


class _QtABCMeta(type(QMainWindow), ABCMeta):
    pass


class SolutionView(QMainWindow, metaclass=_QtABCMeta):
    def __init__(self, var_names: list[str]):
        super().__init__()
        self.var_names = var_names
        self.close_button = QPushButton("<")

    @abstractmethod
    def render_solution(self) -> QWidget:
        raise NotImplementedError
