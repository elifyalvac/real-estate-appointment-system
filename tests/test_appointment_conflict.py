from datetime import datetime
import pytest
from app.services.scheduling import AppointmentSlot, has_time_conflict


def test_adjacent_appointments_are_allowed():
    """
    REQ-05: Back-to-back appointments on the same property/agent
    (e.g., 10:00-11:00 and 11:00-12:00) must NOT be treated as a conflict.
    """
    existing = AppointmentSlot(
        property_id=1,
        agent_id=10,
        start_time=datetime(2026, 12, 15, 10, 0),
        end_time=datetime(2026, 12, 15, 11, 0),
    )

    next_slot = AppointmentSlot(
        property_id=1,
        agent_id=10,
        start_time=datetime(2026, 12, 15, 11, 0),
        end_time=datetime(2026, 12, 15, 12, 0),
    )

    prev_slot = AppointmentSlot(
        property_id=1,
        agent_id=10,
        start_time=datetime(2026, 12, 15, 9, 0),
        end_time=datetime(2026, 12, 15, 10, 0),
    )

    assert has_time_conflict(existing, next_slot) is False
    assert has_time_conflict(existing, prev_slot) is False


def test_one_minute_overlap_is_conflict():
    existing = AppointmentSlot(
        property_id=1,
        agent_id=10,
        start_time=datetime(2026, 12, 15, 10, 0),
        end_time=datetime(2026, 12, 15, 11, 0),
    )
    overlapping = AppointmentSlot(
        property_id=1,
        agent_id=10,
        start_time=datetime(2026, 12, 15, 10, 59),
        end_time=datetime(2026, 12, 15, 11, 59),
    )
    assert has_time_conflict(existing, overlapping) is True


def test_different_property_and_different_agent_no_conflict():
    existing = AppointmentSlot(
        property_id=1,
        agent_id=10,
        start_time=datetime(2026, 12, 15, 10, 0),
        end_time=datetime(2026, 12, 15, 11, 0),
    )
    other = AppointmentSlot(
        property_id=2,
        agent_id=20,
        start_time=datetime(2026, 12, 15, 10, 0),
        end_time=datetime(2026, 12, 15, 11, 0),
    )
    assert has_time_conflict(existing, other) is False


def test_invalid_slot_raises_value_error():
    with pytest.raises(ValueError):
        AppointmentSlot(
            property_id=1,
            agent_id=10,
            start_time=datetime(2026, 12, 15, 11, 0),
            end_time=datetime(2026, 12, 15, 10, 0),
        )
