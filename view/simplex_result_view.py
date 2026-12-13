from PySide6.QtWidgets import QLabel, QTableWidget, QTableWidgetItem, QWidget, QVBoxLayout, QScrollArea

from view.sensitivity.simplex_sensitivity_analysis_view import SimplexSensitiveAnalysisView
from view.variable_value_view import VarValueView
from dto.solution_container import SimplexSolutionContainer
from dto.tableau import Tableau

from view.solution_view import SolutionView


class SimplexResultView(SolutionView):
    def __init__(self, solution: SimplexSolutionContainer):
        super().__init__(solution.var_names)
        self.__solution = solution
        self.__var_names = solution.var_names
        self.__cb = solution.basic_variables
        self.__tableau = solution.tableaus[0]
        self.__tableau_list = self.__tableau.tableau.tolist()
        self.__table_containter = QWidget()
        self.__table_layout = QVBoxLayout(self.__table_containter)
        self.__scroll_table_view = QScrollArea()


        layout = QVBoxLayout()
        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

        self.setWindowTitle("Simplex Result")
        self.resize(400, 300)

        layout.addWidget(self.close_button)
        for table in solution.tableaus:
            self.__table_layout.addWidget(self.create_table(table))

        self.__scroll_table_view.setWidget(self.__table_containter)

        layout.addWidget(self.__scroll_table_view)



        if solution.solved:
            layout.addWidget(VarValueView("Z", solution.values["Z"]))
            for var_name in self.__var_names:
                layout.addWidget(VarValueView(var_name, solution.values.get(var_name, 0.0)))
        else:
            layout.addWidget(QLabel("No feasible solution"))

    def render_solution(self) -> QWidget:
        return self.centralWidget()

    def create_table(self, tableau: Tableau)-> QTableWidget:
        tableau_list = tableau.tableau.tolist()

        num_rows = len(tableau_list) + 1  # +1 for header
        num_cols = len(tableau_list[0]) + 1  # +1 for CB column
        table = QTableWidget(num_rows, num_cols)
        table.setRowCount(num_rows)
        table.setColumnCount(num_cols)

        table.setEditTriggers(QTableWidget.NoEditTriggers)  # Make table read-only
        table.verticalHeader().setVisible(False)  # Hide row numbers
        table.horizontalHeader().setVisible(False)  # Hide column numbers

        # Set header row
        table.setItem(0, 0, QTableWidgetItem("CB"))
        for col in range(1, num_cols - 1):
            idx = col - 1
            if idx < len(self.__var_names):
                item = QTableWidgetItem(self.__var_names[idx])
            else:
                item = QTableWidgetItem(f"S{idx - len(self.__var_names) + 1}")
            table.setItem(0, col, item)

        #Last item for B
        table.setItem(0, num_cols - 1, QTableWidgetItem("B"))

        # Set CB column
        table.setItem(1, 0, QTableWidgetItem("z"))
        for i in range(len(self.__cb)):
            item = QTableWidgetItem(self.__cb[i])
            table.setItem(i + 2, 0, item)

        # Set data
        for i in range(len(self.__tableau_list)):
            for j in range(len(self.__tableau_list[0])):
                item = QTableWidgetItem(self.adjust_value(self.__tableau_list[i][j]))
                table.setItem(i + 1, j + 1, item)

        return table
    
    def adjust_value(self, value) -> str:
        if hasattr(value, "m"):
            if value.m != 0:
                return str(value)
            value = value.num
        if value == int(value):
            return str(int(value))
        else:
            return str(value)
        
    def operate_sensitivity_analysis(self, layout: QVBoxLayout):
        analysis_view = SimplexSensitiveAnalysisView(self.__tableau, self.__var_names, self.__cb)
        layout.addWidget(analysis_view)