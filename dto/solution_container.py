from abc import ABC, abstractmethod

from dto.tableau import Tableau

class SolutionContainer(ABC):
    def __init__(self, solved: bool = False, values: dict[str, float] | None = None):
        self.solved = solved
        self.values = values or {}

    @abstractmethod
    def to_dict(self) -> dict[str, object]:
        raise NotImplementedError


class SimplexSolutionContainer(SolutionContainer):
    def __init__(
        self,
        solved: bool = False,
        values: dict[str, float] | None = None,
        tableaus: list[Tableau] | None = None,
        var_names: list[str] | None = None,
        basic_variables: list[str] | None = None,
    ):
        super().__init__(solved, values)
        self.tableaus = tableaus or []
        self.var_names = var_names or []
        self.basic_variables = basic_variables or []

    def to_dict(self) -> dict[str, object]:
        return {
            "solved": self.solved,
            "values": self.values,
            "tableaus": [tableau.tableau.tolist() for tableau in self.tableaus],
            "var_names": self.var_names,
            "basic_variables": self.basic_variables,
        }


class GraphicalSolutionContainer(SolutionContainer):
    def __init__(
        self,
        solved: bool = False,
        values: dict[str, float] | None = None,
        intersections: list[list[float]] | None = None,
    ):
        super().__init__(solved, values)
        self.intersections = intersections or []

    def to_dict(self) -> dict[str, object]:
        return {
            "solved": self.solved,
            "values": self.values,
            "intersections": self.intersections,
        }
