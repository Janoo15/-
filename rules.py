"""Scenario A. Times are measured in hours."""
from math import isfinite


def valid_hours(value):
    return (type(value) is int and value >= 0) or (
        type(value) is float and isfinite(value) and value >= 0
    )


def can_register(members, has_duplicate, hours_before_start):
    return (
        type(members) is int and 3 <= members <= 5
        and has_duplicate is False
        and valid_hours(hours_before_start) and hours_before_start > 48
    )


def team_status(members, hours_since_drop):
    """Check a registered team. Count time from the first drop below three."""
    if type(members) is not int or not 0 <= members <= 5:
        raise ValueError("Expected a member count from 0 to 5.")
    if not valid_hours(hours_since_drop):
        raise ValueError("Expected nonnegative elapsed hours.")
    if members >= 3:
        return "active"
    return "waiting" if hours_since_drop < 24 else "cancelled"
