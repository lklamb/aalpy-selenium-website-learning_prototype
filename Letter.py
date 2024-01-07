import ElementType


class Letter:
    def __init__(self, url: str, element_type: ElementType, index, name=None):

        self.url = url
        self.type = element_type
        self.index = index
        self.name = name

    def get_letter_string(self):
        string = self.url + "_" + str(self.type.get_type_string()) + "_" + str(self.index) + "_" + self.name
        return string