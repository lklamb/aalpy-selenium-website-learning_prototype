from enum import Enum


class ElementType(Enum):
    NONE = 0
    BUTTON = 1
    # TODO add support for other interactive elements

    def get_type_string(self):
        if self.value == 1:
            return "BUTTON"
        # TODO add identifier string for other interactive elements
        return ""
