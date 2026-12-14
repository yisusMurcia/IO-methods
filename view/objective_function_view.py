import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from dto.objective_function import ObjectiveFunction
from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout,  QLabel, QLineEdit, QComboBox
from PySide6.QtGui import QDoubleValidator
from PySide6.QtCore import QLocale

class ObjectiveFunctionView(QWidget):
    def __init__(self, variable_names):
        super().__init__()
        self.__variable_names = []
        self.__line_edits = []
        self.__validator = QDoubleValidator()
        localizacion = QLocale(QLocale.Language.English, QLocale.Country.UnitedStates)
        self.__validator.setLocale(localizacion)
        self.__validator.setNotation(QDoubleValidator.Notation.StandardNotation)
        

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.objective_input = QWidget()
        self.objective_input.setLayout(QHBoxLayout())

        self.max_min_combo_box = QComboBox()
        self.max_min_combo_box.addItems(["Maximize", "Minimize"])
        self.layout.addWidget(self.objective_input)
        self.layout.addWidget(self.max_min_combo_box)

        for var_name in variable_names:
            self.add_variable(var_name)


    def add_variable(self, var_name):
        self.__variable_names.append(var_name)
        label = QLabel(f"{var_name}")
        line = QLineEdit()
        line.setFixedWidth(60)
        line.setPlaceholderText(var_name)
        line.setValidator(self.__validator)
        self.__line_edits.append(line)
        if(var_name != self.__variable_names[0]):
            self.objective_input.layout().addWidget(QLabel("+"))
        self.objective_input.layout().addWidget(line)
        self.objective_input.layout().addWidget(label)

    def build_objective_function(self):
        coefficients = []
        for line_edit in self.__line_edits:
            text = line_edit.text()
            if text == "":
                coefficients.append(0.0)
            else:
                coefficients.append(float(text))
        is_maximize = self.max_min_combo_box.currentText() == "Maximize"
        return ObjectiveFunction(coefficients, is_maximize)
    
    def clean_all(self):
        objective_layout = self.objective_input.layout()
        while objective_layout.count() > 0:
            item = objective_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()
        self.__line_edits.clear()
        self.__variable_names.clear()