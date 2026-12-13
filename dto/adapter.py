import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from dto.constraint import Constraint
from dto.objective_function import ObjectiveFunction
from dto.tableau import Tableau
from dto.Value import Value


class Adapter:
    def __init__(self, objective_function, constraints):
        self.__objective_function = objective_function
        self.__constraints = constraints
        self.__var_names = objective_function.var_names.copy()
        self.__cb = []

    def build_table(self):
        constraints = [self.__constraints[i].coefficients[:] for i in range(len(self.__constraints))]
        objective_function = self.__objective_function.coefficients[:]

        for i in range(len(constraints)):
            # Add slack or excess variable
            if self.__constraints[i].relation == "<=":
                for j in range(len(constraints)):
                    constraints[j].append(1 if j == i else 0)
                self.__var_names.append(f"s{i+1}")
                objective_function.append(0)
                self.__cb.append(f"s{i+1}")
            else:
                if self.__constraints[i].relation == ">=":
                    for j in range(len(constraints)):
                        constraints[j].append(-1 if j == i else 0)
                    self.__var_names.append(f"e{i+1}")
                    objective_function.append(0)
                
                # Add artificial variable
                for j in range(len(constraints)):
                    constraints[j].append(1 if j == i else 0)
                self.__var_names.append(f"a{i+1}")
                objective_function.append(
                    Value(-1 if self.__objective_function.is_max else 1, 0)
                )
                self.__cb.append(f"a{i+1}")

        # add the RHS values
        for i in range(len(constraints)):
            constraints[i].append(self.__constraints[i].value)
        objective_function.append(0)

        return [objective_function] + constraints
    
    def get_tableau(self):
        return Tableau(self.build_table(), self.__objective_function.is_max)
    
    @property
    def var_names(self):
        return self.__var_names
    
    def get_cb(self):
        return self.__cb