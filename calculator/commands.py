from calculator.calculation import Calculation


def format_number(value: float) -> str:
    return f"{value:g}"


class CalculateCommand:
    def __init__(
        self,
        calculation: Calculation,
        history: list[str],
        label: str | None = None,
    ):
        self.calculation = calculation
        self.history = history
        self.label = (
            label
            if label is not None
            else calculation.operation.__name__
        )

    def execute(self) -> float:
        result = self.calculation.execute()

        entry = (
            f"{self.label} "
            f"{format_number(self.calculation.a)} "
            f"{format_number(self.calculation.b)} = "
            f"{format_number(result)}"
        )
        self.history.append(entry)

        return result


class HistoryCommand:
    def __init__(self, history: list[str]):
        self.history = history

    def execute(self) -> list[str]:
        return self.history.copy()