import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from dto.constraint import Constraint
from PySide6.QtWidgets import QWidget, QHBoxLayout,  QLabel, QLineEdit, QComboBox
from PySide6.QtGui import QDoubleValidator
from PySide6.QtCore import QLocale

class ConstraintView(QWidget):
    def __init__(self, variable_names):
        super().__init__()
        self.__variable_names = []
        self.__line_edits = []
        self.__validator = QDoubleValidator()
        self.__limit_value_edit = QLineEdit()
        self.__limit_value_edit.setFixedWidth(60)
        self.__limit_value_edit.setPlaceholderText("Value")
        self.__limit_value_edit.setValidator(self.__validator)
        
        localizacion = QLocale(QLocale.Language.English, QLocale.Country.UnitedStates)
        self.__validator.setLocale(localizacion)
        self.__validator.setNotation(QDoubleValidator.Notation.StandardNotation)


        self.layout = QHBoxLayout()
        self.setLayout(self.layout)

        self.constraint_input = QWidget()
        self.constraint_input.setLayout(QHBoxLayout())

        self.less_greater_combo_box = QComboBox()
        self.less_greater_combo_box.addItems(["<=", ">=", "="])
        self.less_greater_combo_box.setFixedWidth(60)
        self.layout.addWidget(self.constraint_input)
        self.layout.addWidget(self.less_greater_combo_box)
        self.layout.addWidget(self.__limit_value_edit)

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
            self.constraint_input.layout().addWidget(QLabel("+"))
        self.constraint_input.layout().addWidget(label)
        self.constraint_input.layout().addWidget(line)
        self.constraint_input.layout().addWidget(label)

    def build_constraint(self):
        coefficients = []
        for line_edit in self.__line_edits:
            text = line_edit.text()
            if text == "":
                coefficients.append(0.0)
            else:
                coefficients.append(float(text))
        limit_value_text = self.__limit_value_edit.text()
        limit_value = float(limit_value_text) if limit_value_text != "" else 0.0
        relation = self.less_greater_combo_box.currentText()
        return Constraint(coefficients, relation, limit_value)
