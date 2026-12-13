import sys
import os
from dto.adapter import Adapter
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from dto.solution_container import SimplexSolutionContainer
from dto.tableau_caretaker import TableauCaretaker

class SimplexStrategy():
    
    def __init__(self):
        self.__solution = None
        self.__tableau = None
        self.__var_names = []
        self.__cb = []

    def set_data(self, objective_function, constraints):
        adapter = Adapter(objective_function, constraints)
        self.__tableau = adapter.get_tableau()
        self.__var_names = adapter.var_names
        self.__cb = adapter.get_cb()

    def solve(self, objective_function, constraints) -> SimplexSolutionContainer:
        self.set_data(objective_function, constraints)
        iterations = 0
        care_taker = TableauCaretaker()
        while not self.__tableau.is_optimal() and iterations < 1000:
            incoming = self.__tableau.get_incoming_variable()
            leaving = self.__tableau.get_leaving_variable(incoming)
            self.__cb[leaving - 1] = self.__var_names[incoming]
            self.__tableau.pivot(leaving, incoming)
            iterations += 1
            care_taker.save_memento(self.__tableau)
        
        coefficients = self.__tableau.get_variables_coefficients()
        values = {name: 0.0 for name in objective_function.var_names}
        for row, variable_name in enumerate(self.__cb, start=1):
            if variable_name in values:
                values[variable_name] = float(self.__tableau.tableau[row, -1])
        values["Z"] = abs(float(self.__tableau.get_objective_function_value()))
        self.__solution = SimplexSolutionContainer(
            solved=self.__tableau.is_optimal() and self.check_feasibility(coefficients),
            values=values,
            tableaus=care_taker.mementos,
            var_names=self.__var_names[:],
            basic_variables=self.__cb[:],
        )
        return self.__solution

    def check_feasibility(self, coefficients: list[float]) -> bool:
        return all(coef >= 0 for coef in coefficients) and not any("a" in self.__cb[i] for i in range(len(coefficients)))

    def get_solution(self) -> SimplexSolutionContainer:
        return self.__solution

    @property
    def cb(self):
        return self.__cb
