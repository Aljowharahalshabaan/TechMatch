"""TechMatch registration and recovery rules."""
from math import isfinite


def valid_hours(value):
    return (type(value) is int and value >= 0) or (
        type(value) is float and isfinite(value) and value >= 0
    )


def can_register(members, has_designer, hours_before_start):
    return (
        type(members) is int and 3 <= members <= 5
        and has_designer is True
        and valid_hours(hours_before_start) and hours_before_start > 48
    )


def team_status(members, hours_since_drop):
    """Evaluate a previously registered team at a single point in time."""
    if type(members) is not int or not 0 <= members <= 5 or not valid_hours(hours_since_drop):
        raise ValueError("Expected 0 to 5 members and nonnegative finite hours")
    if members >= 3:
        return "active"
    return "waiting" if hours_since_drop <= 24 else "cancelled"
