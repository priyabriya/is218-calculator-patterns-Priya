import math

from calculator.calculation import ArithmeticCalculation
from calculator.commands import (
    CalculateCommand,
    HistoryCommand,
    format_number,
)
from calculator.operations import Operations


OPERATIONS = {
    "add": Operations.add,
    "subtract": Operations.subtract,
    "multiply": Operations.multiply,
    "divide": Operations.divide,
}


def parse_number(text: str) -> float:
    try:
        number = float(text)
    except (TypeError, ValueError) as error:
        raise ValueError("Operands must be valid numbers") from error

    if not math.isfinite(number):
        raise ValueError("Operands must be valid numbers")

    return number


def handle_line(line: str, history: list[str]) -> str | None:
    parts = line.split()

    if not parts:
        return None

    command_name = parts[0].lower()

    if command_name == "history":
        if len(parts) != 1:
            return "Error: history takes no operands"

        entries = HistoryCommand(history).execute()
        if not entries:
            return "History is empty"

        return "\n".join(entries)

    if command_name not in OPERATIONS:
        return f"Error: unknown command '{command_name}'"

    operand_count = len(parts) - 1
    if operand_count != 2:
        return (
            f"Error: command '{command_name}' needs exactly "
            f"2 numbers, got {operand_count}"
        )

    try:
        a = parse_number(parts[1])
        b = parse_number(parts[2])
    except ValueError as error:
        return f"Error: {error}"

    calculation = ArithmeticCalculation.create(
        a,
        b,
        OPERATIONS[command_name],
    )
    command = CalculateCommand(calculation, history)

    try:
        result = command.execute()
    except ValueError as error:
        return f"Error: {error}"

    return format_number(result)


def main() -> None:
    history: list[str] = []
    print("Calculator.")

    while True:
        try:
            line = input("> ")
        except EOFError:
            return

        if line.strip().lower() == "exit":
            print("Goodbye!")
            return

        output = handle_line(line, history)
        if output is not None:
            print(output)