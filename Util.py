from ElementType import ElementType
from Letter import Letter

import re
import logging

input_alphabet = []
logger = None
delimiter_for_letter = ";"


def convert_letter_string_to_letter_object(string):
    tokens = re.split(delimiter_for_letter, string)
    if tokens[1] == "BUTTON":
        element_type = ElementType.BUTTON
    # TODO add support for other interactive elements
    else:
        element_type = ElementType.NONE

    letter_object = Letter(tokens[0], element_type, int(tokens[2]), tokens[3])
    return letter_object


def init_logging(level):
    global logger
    logger = logging.getLogger("logger")
    logger.setLevel(level)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    logger.addHandler(console_handler)
