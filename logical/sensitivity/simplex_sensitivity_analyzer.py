import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from dto.tableau import Tableau
import numpy as np

class SimlexSensitivilityAnalyzer:
    def __init__(self, tableau: Tableau, var_names: list[str], cb: list[str]):
        self.__tableau: Tableau = tableau
        self.__tableau.delete_artificial_vars(var_names)
        self.__var_names: list[str] = [var for var in var_names if not var.startswith("a")]
        self.__cb: list[str] = cb

    def analyze_vars(self)->str:
        analysis = "Sensitivity Analysis of Variables:\n"
        for i in self.__var_names:
            if not i.startswith("x"):
                break
            if i in self.__cb:
                analysis += self.__analyze_basic_var(self.__cb.index(i)) + "\n"
            else:
                analysis += self.__analyze_non_basic_var(self.__var_names.index(i)) + "\n"
        return analysis
    
    def analyze_resources(self)->str:
        analysis = "Sensitivity Analysis of Resources:\n"
        start_index = 0
        for i in range(len(self.__var_names)):
            if not self.__var_names[i].startswith("x"):
                start_index = i
                break
        inverse_matrix = self.__tableau.get_inverse_matrix(start_index)

        for i in range(len(self.__cb)):
                analysis += self.__analyze_resource(i, inverse_matrix) + "\n"
        return analysis
    
    def analyze_new_resource(self, resource_data: list[float])->bool: #ResourceData [z, coinstraint coefficients...]
        start_index = 0
        for i in range(len(self.__var_names)):
            if not self.__var_names[i].startswith("x"):
                start_index = i
                break
        inverse_matrix = self.__tableau.get_inverse_matrix(start_index)
        z_in_inverse_matrix: np.ndarray[float] =  inverse_matrix[0]
        z_val =  resource_data[0] + z_in_inverse_matrix.dot(resource_data[1:])
        return z_val <= 0

    def __analyze_basic_var(self, var_index)->str:
        var_name = self.__cb[var_index]
        #Get var row
        var_row = self.__tableau.get_variable_row(var_index +1) #+1 because the first row is the z row
        z_row = self.__tableau.get_z_row()
        negative_coefficients = [z_row[i]/var_row[i] for i in range(len(var_row)-1) if var_row[i] < 0]
        positive_coefficients = [z_row[i]/var_row[i] for i in range(len(var_row)-1) if var_row[i] > 0]

        return f"{var_name} + d: {min(positive_coefficients) if positive_coefficients else '- ∞'} <= d <= {abs((min(negative_coefficients))) if negative_coefficients else '∞'}\n"
    
    def __analyze_non_basic_var(self, var_index)->str:
        var_name = self.__var_names[var_index]
        z_row = self.__tableau.get_variables_coefficients()
        return f"{var_name} + d: d {"<" if self.__tableau.is_max else ">"}= {- z_row[var_index]}\n"
    
    def __analyze_resource(self, cb_index: int, inverse_matrix: np.ndarray[float])->str:
        index = self.__var_names.index(self.__cb[cb_index])
        var_column = inverse_matrix[1:, cb_index]
        var_value: float = self.__tableau.get_variables_coefficients()

        negative_coefficients = [var_value[i]/var_column[i] * -1 for i in range(len(var_column)) if var_column[i] < 0]
        positive_coefficients = [var_value[i] / var_column[i] * -1 for i in range(len(var_column)) if var_column[i] > 0]

        return f"B{cb_index + 1} + d: {max(positive_coefficients) if positive_coefficients else '- ∞'} <= d <= {abs(min(negative_coefficients)) if negative_coefficients else '∞'}\n"
