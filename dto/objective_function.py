class ObjectiveFunction:
    def __init__(self, coefficients, is_max):
        self.__coefficients = coefficients
        self.__is_max = is_max
        self.__var_names = [f"x{i+1}" for i in range(len(coefficients))]

    @property
    def coefficients(self):
        return self.__coefficients
    @property
    def is_max(self):
        return self.__is_max
    @property
    def var_names(self):
        return self.__var_names