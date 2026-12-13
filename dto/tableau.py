import numpy as np
from dto.Value import Value
class Tableau:
    def __init__(self, tableau, is_max):
        if not tableau or not tableau[0]:
            raise ValueError("A tableau must contain at least one row and one column")
        width = len(tableau[0])
        if any(len(row) != width for row in tableau):
            raise ValueError("All tableau rows must have the same number of columns")

        self.__tableau = np.array(
            [
                [value if isinstance(value, Value) else Value(0, value) for value in row]
                for row in tableau
            ],
            dtype=object,
        )
        self.__is_max = is_max
        if not is_max:
            self.__tableau[0, :-1] = [-value for value in self.__tableau[0, :-1]]

        self.__canonicalize_objective_row()

    def __canonicalize_objective_row(self):
        for col in range(self.__tableau.shape[1] - 1):
            basis_row = None
            for row in range(1, self.__tableau.shape[0]):
                value = self.__tableau[row, col]
                if value == 1:
                    if basis_row is not None:
                        basis_row = None
                        break
                    basis_row = row
                elif value != 0:
                    basis_row = None
                    break

            if basis_row is not None:
                factor = self.__tableau[0, col]
                if factor != 0:
                    self.__tableau[0] = [
                        current - factor * row_value
                        for current, row_value in zip(
                            self.__tableau[0], self.__tableau[basis_row]
                        )
                    ]

    @property
    def tableau(self):
        return self.__tableau
    
    @property
    def is_max(self):
        return self.__is_max
    
    def pivot(self, row, col):
        pivot = self.__tableau[row, col]
        if pivot == 0:
            raise ZeroDivisionError("Cannot pivot on a zero tableau coefficient")
        self.__tableau[row] = [value / pivot for value in self.__tableau[row]]

        for i in range(len(self.__tableau)):
            if i != row:
                factor = self.__tableau[i, col]
                self.__tableau[i] = [
                    value - factor * pivot_value
                    for value, pivot_value in zip(
                        self.__tableau[i], self.__tableau[row]
                    )
                ]

    def get_incoming_variable(self):
        z_row = self.__tableau[0]
        return np.argmax(z_row[:-1])
    
    def get_leaving_variable(self, incoming_col):
        col = self.__tableau[1:, incoming_col]
        b = self.__tableau[1:, -1]

        ratios = [
            (b[row] / col[row], row + 1)
            for row in range(len(col))
            if col[row] > 0
        ]
        if not ratios:
            raise ValueError("The objective is unbounded in the selected direction")
        return min(ratios, key=lambda ratio: ratio[0])[1]
    
    def is_optimal(self):
        z_row = self.__tableau[0]
        return np.all(z_row[:-1] <= 0)
    
    def get_variables_coefficients(self):
        return self.__tableau[1:, -1]
    
    def get_objective_function_value(self):
        return self.__tableau[0, -1]
    
    def get_variable_row(self, cb_index):
        return self.__tableau[cb_index]
    
    def get_z_row(self):
        return self.__tableau[0]
    
    def get_inverse_matrix(self, start_index: int):
        return self.__tableau[:, start_index:-1]
    
    def get_column(self, col_index):
        return self.__tableau[:, col_index]

    def delete_artificial_vars(self, var_names: list[str]):
        artificial_var_indices = [i for i, name in enumerate(var_names) if name.startswith("a")]
        self.__tableau = np.delete(self.__tableau, artificial_var_indices, axis=1)