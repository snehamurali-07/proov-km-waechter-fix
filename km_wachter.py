# km_wachter.py
# KM-Waechter decides when a Vossberg Mobility car needs a service.
# Written in 2013. Cleaned up 2024.

SERVICE_INTERVAL_KM = 15000
WARN_AT_PERCENT = 80


def wear_percent(km_since_service: float, interval: float) -> float:
    """Return how many percent of the service interval have been used up.

    Uses true division so a car at 14,900 of 15,000 km reads ~99.3 %,
    not 0 % as it did with floor division.
    """
    return (km_since_service / interval) * 100


def needs_service(car: dict) -> bool:
    """Return True when a car has consumed >= 80 % of its service interval.

    If the car has no recorded last-service reading, we cannot know its
    wear and return False rather than treating it as fully worn.
    """
    if "last_service_km" not in car:
        return False
    km_since = car["odometer"] - car["last_service_km"]
    return wear_percent(km_since, SERVICE_INTERVAL_KM) >= WARN_AT_PERCENT


def check_fleet(fleet: list[dict]) -> list[str]:
    """Flag every car that needs a service and return their IDs."""
    flagged = []
    for car in fleet:
        if needs_service(car):
            flagged.append(car["id"])
            print(f"SERVICE DUE: {car['id']}")
    return flagged
