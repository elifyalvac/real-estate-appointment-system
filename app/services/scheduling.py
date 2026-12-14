from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class AppointmentSlot:
    property_id: int
    agent_id: int
    start_time: datetime
    end_time: datetime

    def __post_init__(self) -> None:
        if self.end_time <= self.start_time:
            raise ValueError("Appointment end_time must be strictly after start_time.")


def intervals_overlap(
    start_a: datetime, end_a: datetime, start_b: datetime, end_b: datetime
) -> bool:
    """Returns True only if half-open intervals [start_a, end_a) and [start_b, end_b) intersect."""
    return start_a < end_b and start_b < end_a


def has_time_conflict(existing: AppointmentSlot, candidate: AppointmentSlot) -> bool:
    """
    Checks whether a candidate appointment conflicts with an existing appointment
    on the same property or with the same real estate agent.
    Adjacent appointments (e.g., 10:00-11:00 and 11:00-12:00) do NOT conflict.
    """
    if (
        existing.property_id != candidate.property_id
        and existing.agent_id != candidate.agent_id
    ):
        return False

    return intervals_overlap(
        existing.start_time,
        existing.end_time,
        candidate.start_time,
        candidate.end_time,
    )
