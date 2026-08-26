# fleet_utils.py
# Shared formatting and conversion helpers for Vossberg Mobility.
# Written in 2013. Cleaned up 2024: dead code removed, wrong constant fixed.

MILES_PER_KM = 0.621371   # was 1.609 (the km-per-mile ratio — backwards); corrected


def km_to_miles(km: float) -> float:
    """Convert kilometres to miles for the UK partner report."""
    return km * MILES_PER_KM


def format_number(value: float) -> str:
    """Format a number to one decimal place."""
    return f"{value:.1f}"


def format_percent(value: float) -> str:
    """Format a number as a whole-number percentage string."""
    return f"{int(value)}%"
