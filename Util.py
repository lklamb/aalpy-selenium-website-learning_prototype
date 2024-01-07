from ElementType import ElementType
from Letter import Letter
import re

link = "https://ki-re-ru.github.io/"

input_alphabet_counter = 0
max_size_input_alphabet = 5
input_alphabet = [None] * max_size_input_alphabet


def convert_letter_string_to_letter_object(string):
    tokens = re.split("_", string)
    if tokens[1] == "BUTTON":
        element_type = ElementType.BUTTON
    elif tokens[1] == "LINK":
        element_type = ElementType.HYPERLINK
    else:
        element_type = ElementType.NONE

    letter_object = Letter(tokens[0], element_type, int(tokens[2]), tokens[3])
    return letter_object