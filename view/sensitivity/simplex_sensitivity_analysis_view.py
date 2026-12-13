import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout,  QLabel, QLineEdit, QPushButton
from PySide6.QtGui import QDoubleValidator
from logical.sensitivity.simplex_sensitivity_analyzer import SimlexSensitivilityAnalyzer
from dto.tableau import Tableau

class SimplexSensitiveAnalysisView(QWidget):
    def __init__(self, tableau: Tableau, var_names: list[str], cb: list[str]):
        super().__init__()
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        self.__new_resource_zvalue = QWidget()
        self.__new_resource_zvalue.setLayout(QHBoxLayout())
        self.__new_resource_zvalue.layout().addWidget(QLabel("New Resource Z Value:"))
        self.__new_resource_zvalue_input = QLineEdit()
        self.__new_resource_zvalue_input.setValidator(QDoubleValidator())
        self.__new_resource_constraints : list[QWidget] = []
        self.__new_resource_constraints_value : list[QLineEdit] = []
        self.__new_resource_analysis = QLabel("Input the coefficients of the new resource to analyze its impact on the objective function.")


        for i in range(len(cb)):
            constraint_widget = QWidget()
            constraint_widget.setLayout(QHBoxLayout())
            constraint_widget.layout().addWidget(QLabel(f"New Resource for B{i}:"))
            constraint_input = QLineEdit()
            constraint_input.setValidator(QDoubleValidator())
            constraint_widget.layout().addWidget(constraint_input)
            self.__new_resource_constraints.append(constraint_widget)
            self.__new_resource_constraints_value.append(constraint_input)

        self.__new_resource_widget = QWidget()
        self.__new_resource_widget.setLayout(QHBoxLayout())
        for constraint_widget in self.__new_resource_constraints:
            self.__new_resource_widget.layout().addWidget(constraint_widget)
        self.__new_resource_widget.layout().addWidget(self.__new_resource_zvalue)
        self.__new_resource_widget.layout().addWidget(self.__new_resource_analysis)

        self.__analyzer = SimlexSensitivilityAnalyzer(tableau, var_names, cb)
        self.__vars_analysis = QLabel(self.__analyzer.analyze_vars())
        self.__resources_analysis = QLabel(self.__analyzer.analyze_resources())
        self.__analyze_new_resource_btn = QPushButton("Analyze New Resource")
        self.__analyze_new_resource_btn.clicked.connect(self.analyze_new_resource)
        self.layout.addWidget(self.__vars_analysis)
        self.layout.addWidget(self.__resources_analysis)
        self.__new_resource_zvalue.layout().addWidget(self.__new_resource_zvalue_input)
        self.layout.addWidget(self.__analyze_new_resource_btn)
        self.layout.addWidget(self.__new_resource_widget)

    def analyze_new_resource(self):
        resource_data = [float(self.__new_resource_zvalue_input.text())]
        for constraint_input in self.__new_resource_constraints_value:
            resource_data.append(float(constraint_input.text()))
        is_beneficial = self.__analyzer.analyze_new_resource(resource_data)
        result_text = "The new resource is beneficial to the objective function." if is_beneficial else "The new resource is not beneficial to the objective function."
        self.__new_resource_analysis.setText(result_text)

