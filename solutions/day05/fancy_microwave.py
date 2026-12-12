"""FancyMircrowave Class"""

import re


REGEX_APPEND = r"\[\d\]"
REGEX_MULTIPLY = r"\[\*\d\]"
REGEX_REPLACE = r"\[\d->\d\]"
REGEX_DIVIDE = r"\[\/\d\]"
REGEX_OCT = r"\[oct\]"
REGEX_BKSP = r"\[bksp\]"

REGEX_INSTRUCTION = r"\[[^\]]{1,4}\]"
REGEX_DIGIT = r"\d"


class FancyMicrowave:
    """Class for operating the Fancy Microwave"""

    def __init__(self):
        self.numeric_value: int = 0  # Screen initial display

    def reset(self) -> None:
        """
        Reset the numeric value back to 0.
        """
        self.numeric_value = 0

    def append(self, button: str) -> None:
        """
        [A]: When pressed, appends A to the displayed value.
        (If the displayed value was 0, it is replaced with A instead.)
        So, if the screen currently shows 0, pushing [3] once would change the value to 3,
        and pushing it a second time would change the value to 33.
        """
        digit = int(re.search(REGEX_DIGIT, button).group())
        if self.numeric_value == 0:
            self.numeric_value = digit
        else:
            self.numeric_value = (self.numeric_value * 10) + digit

    def multiply(self, button: str) -> None:
        """
        [*A]: When pressed, multiplies the displayed value by A.
        If the screen currently shows 0, pushing [*11] once would leave the value as 0;
        if the screen currently shows 123, pushing [*11] would change the value to 1353.
        """
        digit = int(re.search(REGEX_DIGIT, button).group())
        self.numeric_value *= digit

    def divide(self, button: str) -> None:
        """
        [/A]: When pressed, divides the displayed value by A, rounded down.
        If the screen currently shows 118, pushing [/7] would change the value to 16;
        pushing [/7] again would change the value to 2.
        """
        digit = int(re.search(REGEX_DIGIT, button).group())
        self.numeric_value //= digit

    def replace(self, button: str) -> None:
        """
        [A->B]: When pressed, replaces all instances of A in the displayed value with B.
        If the screen currently shows 101, pushing [1->8] would change the value to 808.
        If the screen currently shows 0, pushing [0->8] would change the value to 8.
        """
        digit1 = button[1]
        digit2 = button[4]
        string_value = str(self.numeric_value)
        string_value = string_value.replace(digit1, digit2)
        self.numeric_value = int(string_value)

    def convert_oct(self) -> None:
        """
        [oct]: When pressed, replaces the displayed value with the digits of its octal representation.
        If the screen currently shows 123, pushing [oct] would change the value to 173;
        pushing [oct] a second time would change the value to 255.
        """
        octal_string = oct(self.numeric_value)
        self.numeric_value = int(octal_string[2:])

    def backspace(self) -> None:
        """
        [bksp]: When pressed, removes the rightmost digit of the displayed value.
        (If the displayed value only had one digit, the value becomes 0 instead.)
        If the screen currently shows 26, pushing [bksp] would change the value to 2;
        pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
        """
        string_value = str(self.numeric_value)
        if len(string_value) > 1:
            self.numeric_value = int(string_value[:-1])
        else:
            self.numeric_value = 0

    def process_button(self, button: str) -> None:
        """"""
        if re.match(REGEX_APPEND, button):
            self.append(button)
        elif re.match(REGEX_MULTIPLY, button):
            self.multiply(button)
        elif re.match(REGEX_DIVIDE, button):
            self.divide(button)
        elif re.match(REGEX_REPLACE, button):
            self.replace(button)
        elif re.match(REGEX_OCT, button):
            self.convert_oct()
        elif re.match(REGEX_BKSP, button):
            self.backspace()

    def process_buttons(self, buttons: str) -> None:
        """Process multi-button instructions"""
        # Instructions can be 0 to 3 buttons in lenght
        self.reset()

        button_list = re.findall(REGEX_INSTRUCTION, buttons)
        for button in button_list:
            self.process_button(button)
