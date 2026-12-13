from PySide6.QtWidgets import QWidget, QHBoxLayout,  QLabel

class VarValueView(QWidget):
    def __init__(self, var_name: str, value: float):
        super().__init__()
        self.__var_name = var_name
        self.__value = value

        self.label = QLabel(f"{var_name} = {self.adjust_value()}")

        self.layout = QHBoxLayout()
        self.setLayout(self.layout)
        self.layout.addWidget(self.label)

    def adjust_value(self) -> str:
        if self.__value == int(self.__value):
            return str(int(self.__value))
        else:
            return str(self.__value)