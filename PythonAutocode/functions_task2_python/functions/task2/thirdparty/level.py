class Level:

    def __init__(self, s):
        self.id = s

    @staticmethod
    def default_level():
        return Level("0")

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Level):
            return self.id == other.id
        else:
            return NotImplemented

    def __ne__(self, other):
        e = self.__eq__(other)
        if e is NotImplemented:
            return NotImplemented
        return not e
