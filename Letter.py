import ElementType
import Util


class Letter:
    def __init__(self, url: str, element_type: ElementType, index, name=None):
        self.url = url
        self.type = element_type
        self.index = index
        self.name = name

    def get_letter_string(self):
        string = (self.url + Util.delimiter_for_letter + str(self.type.get_type_string()) + Util.delimiter_for_letter
                  + str(self.index) + Util.delimiter_for_letter + self.name)
        return string
