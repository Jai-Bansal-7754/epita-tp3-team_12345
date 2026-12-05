"""Wallet data models and student discount logic."""

from dataclasses import dataclass
from typing import Literal

from campuspay.exceptions import InvalidProfileError, NegativeBalanceError

VALID_PROFILES = ("standard", "boursier")


@dataclass
class Wallet:
    """Represents a student CampusPay wallet account.

    Attributes:
        student_id: Unique string identifier for the student (e.g. 'alice.smith').
        balance_cents: Non-negative balance in euro cents (e.g. 1500 for 15.00€).
        profile: Student category, either 'standard' or 'boursier'.

    Raises:
        NegativeBalanceError: If balance_cents < 0.
        InvalidProfileError: If profile is not in VALID_PROFILES.
    """
    student_id: str
    balance_cents: int
    profile: str = "standard"

    def __post_init__(self) -> None:
        if self.balance_cents < 0:
            raise NegativeBalanceError(
                "Balance cannot be negative"
        )

        if self.profile not in VALID_PROFILES:
           raise InvalidProfileError(
                "Invalid student profile"
        )


def calculate_discount(amount_cents: int, profile: str) -> int:
    if amount_cents < 0:
        raise ValueError("Amount cannot be negative")

    if profile == "boursier":
        return int(round(amount_cents * 0.20))

    if profile == "standard":
        return 0

    raise InvalidProfileError("Invalid student profile")
    
    raise NotImplementedError("Student B: implement calculate_discount in Cycle 1!")
