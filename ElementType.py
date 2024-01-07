from enum import Enum

class ElementType(Enum):
    NONE = 0
    BUTTON = 1
    HYPERLINK = 2


    def get_type_string(self):
        if self.value == 1:
            return "BUTTON"
        if self.value == 2:
            return "LINK"
        return ""