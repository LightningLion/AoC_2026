"""FancyMircrowave Class"""

import re


REGEX_APPEND = re.compile(r"\[(\d)\]")
REGEX_MULTIPLY = re.compile(r"\[\*(\d)\]")
REGEX_REPLACE = re.compile(r"\[(\d)->(\d)\]")
REGEX_DIVIDE = re.compile(r"\[\/(\d)\]")
REGEX_OCT = re.compile(r"\[oct\]")
REGEX_BKSP = re.compile(r"\[bksp\]")

REGEX_INSTRUCTION = re.compile(
    r"\[(?:\d|\*\d+|/\d+|\d->\d|oct|bksp)\]"
)
REGEX_DIGIT = re.compile(r"\d")


class FancyMicrowave:
    """Class for operating the Fancy Microwave"""

    def __init__(self):
        self.display_value: int = 0  # Screen initial display

    def __init__(self, value: int):
        """Initialize the object with the provided value."""
        self.display_value = value

    def reset(self) -> None:
        """
        Reset the numeric value back to 0.
        """
        self.display_value = 0

    def set_value(self, value: int) -> None:
        self.display_value = value

    def append_digit(self, number: int) -> None:
        """
        [A]: When pressed, appends A to the displayed value.
        (If the displayed value was 0, it is replaced with A instead.)
        So, if the screen currently shows 0, pushing [3] once would change the value to 3,
        and pushing it a second time would change the value to 33.
        """
        if self.display_value == 0:
            self.display_value = number
        else:
            self.display_value = (self.display_value * 10) + number

    def multiply_display(self, multiplier: int) -> None:
        """
        [*A]: When pressed, multiplies the displayed value by A.
        If the screen currently shows 0, pushing [*11] once would leave the value as 0;
        if the screen currently shows 123, pushing [*11] would change the value to 1353.
        """
        self.display_value *= multiplier

    def divide_display(self, divisor: int) -> None:
        """
        [/A]: When pressed, divides the displayed value by A, rounded down.
        If the screen currently shows 118, pushing [/7] would change the value to 16;
        pushing [/7] again would change the value to 2.
        """
        if divisor == 0:
            raise ValueError("Cannot divide by zero.")

        self.display_value //= divisor

    def replace_digit(self, old_digit: str, new_digit: str) -> None:
        """
        [A->B]: When pressed, replaces all instances of A in the displayed value with B.
        If the screen currently shows 101, pushing [1->8] would change the value to 808.
        If the screen currently shows 0, pushing [0->8] would change the value to 8.
        """
        self.display_value = int(str(self.display_value).replace(old_digit, new_digit))

    def convert_to_octal(self) -> None:
        """
        [oct]: When pressed, replaces the displayed value with the digits of its octal representation.
        If the screen currently shows 123, pushing [oct] would change the value to 173;
        pushing [oct] a second time would change the value to 255.
        """
        self.display_value = int(oct(self.display_value)[2:])

    def backspace(self) -> None:
        """
        [bksp]: When pressed, removes the rightmost digit of the displayed value.
        (If the displayed value only had one digit, the value becomes 0 instead.)
        If the screen currently shows 26, pushing [bksp] would change the value to 2;
        pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
        """
        self.display_value //= 10

    def press_button(self, button: str) -> None:
        """Process an individual button instruction."""

        if match := REGEX_APPEND.fullmatch(button):
            self.append_digit(int(match.group(1)))

        elif match := REGEX_MULTIPLY.fullmatch(button):
            self.multiply_display(int(match.group(1)))

        elif match := REGEX_DIVIDE.fullmatch(button):
            self.divide_display(int(match.group(1)))

        elif match := REGEX_REPLACE.fullmatch(button):
            self.replace_digit(match.group(1), match.group(2))

        elif REGEX_OCT.fullmatch(button):
            self.convert_to_octal()

        elif REGEX_BKSP.fullmatch(button):
            self.backspace()

        else:
            raise ValueError(f"Unknown button instruction: {button}")

    def execute_sequence(self, buttons: str) -> None:
        """Process multi-button instructions"""
        # Instructions can be 0 to 3 buttons in lenght
        self.reset()

        button_list = re.findall(REGEX_INSTRUCTION, buttons)
        for button in button_list:
            self.press_button(button)
