import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from PySide6.QtWidgets import QApplication
from dto.solution_container import SimplexSolutionContainer
from dto.tableau import Tableau
from view.simplex_result_view import SimplexResultView

# Sample data for testing
tableau = [
            [0, 0, -2, 0, -4, -208],      # objective function row (z row)
            [0, 1, 1/4, 0, -1/2, 6],    # x₂ row
            [0, 0, 2, 1, -10, 0],         # s₂ row (slack variable)
            [1, 0, -1/4, 0, 1, 4]       # x₁ row
        ]
        
var_names = ['x1', 'x2', 's1', 's2', 's3']
cb = ['x2', 's2', 'x1']  # basic variables names
is_feasible = True

if __name__ == "__main__":
    app = QApplication(sys.argv)
    solution = SimplexSolutionContainer(
        solved=is_feasible,
        values={"Z": 208, "x1": 4, "x2": 6},
        tableaus=[Tableau(tableau, True)],
        var_names=var_names,
        basic_variables=cb,
    )
    view = SimplexResultView(solution)
    view.show()
    sys.exit(app.exec())
