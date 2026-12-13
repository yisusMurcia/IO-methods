class Value:
    def __init__(self, m, num):
        self.__m = m
        self.__num = num

    @property
    def m(self):
        return self.__m

    @property
    def num(self):
        return self.__num

    @staticmethod
    def __parts(value):
        if isinstance(value, Value):
            return value.__m, value.__num
        if isinstance(value, (int, float)):
            return 0, value
        return NotImplemented

    def __add__(self, other):
        parts = self.__parts(other)
        if parts is NotImplemented:
            return NotImplemented
        other_m, other_num = parts
        return Value(self.__m + other_m, self.__num + other_num)

    def __sub__(self, other):
        parts = self.__parts(other)
        if parts is NotImplemented:
            return NotImplemented
        other_m, other_num = parts
        return Value(self.__m - other_m, self.__num - other_num)

    def __radd__(self, other):
        return self + other

    def __rsub__(self, other):
        parts = self.__parts(other)
        if parts is NotImplemented:
            return NotImplemented
        other_m, other_num = parts
        return Value(other_m - self.__m, other_num - self.__num)

    def __mul__(self, other):
        if isinstance(other, Value):
            if self.__m != 0 and other.__m != 0:
                raise TypeError("Multiplication would require representing M squared")
            return Value(
                self.__m * other.__num + self.__num * other.__m,
                self.__num * other.__num,
            )
        if not isinstance(other, (int, float)):
            return NotImplemented
        return Value(self.__m * other, self.__num * other)

    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        if isinstance(other, Value):
            if other.__m != 0:
                raise TypeError("Cannot divide by a value containing M")
            other = other.__num
        if not isinstance(other, (int, float)):
            return NotImplemented
        return Value(self.__m / other, self.__num / other)

    def __neg__(self):
        return Value(-self.__m, -self.__num)

    def __abs__(self):
        return Value(abs(self.__m), abs(self.__num)) if self.__m == 0 else (
            self if self.__m > 0 else -self
        )

    def __float__(self):
        return float(self.__num)

    def __int__(self):
        if self.__m != 0:
            raise ValueError("Cannot convert a value containing M to int")
        return int(self.__num)

    def __str__(self):
        if self.__m == 0:
            return str(self.__num)
        if self.__num == 0:
            return f"{self.__m}M"
        sign = "+" if self.__num > 0 else "-"
        return f"{self.__m}M {sign} {abs(self.__num)}"

    def __eq__(self, other):
        parts = self.__parts(other)
        if parts is NotImplemented:
            return NotImplemented
        return (self.__m, self.__num) == parts

    def __lt__(self, other):
        parts = self.__parts(other)
        if parts is NotImplemented:
            return NotImplemented
        return (self.__m, self.__num) < parts

    def __le__(self, other):
        parts = self.__parts(other)
        if parts is NotImplemented:
            return NotImplemented
        return (self.__m, self.__num) <= parts

    def __gt__(self, other):
        parts = self.__parts(other)
        if parts is NotImplemented:
            return NotImplemented
        return (self.__m, self.__num) > parts

    def __ge__(self, other):
        parts = self.__parts(other)
        if parts is NotImplemented:
            return NotImplemented
        return (self.__m, self.__num) >= parts
