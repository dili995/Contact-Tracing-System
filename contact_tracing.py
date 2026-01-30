# =========================================
# Student Name: Kamdilichukwu Kizito Egenti
# Learner ID: ALT/SOD/TIN/025/0007
# Track: Data Engineering
# Mini Project: Contact Tracing System
# =========================================

infection_status = {}
contacts = []


def clean_name(name: str) -> str:
    """Remove extra spaces and standardize name formatting."""
    return name.strip()


def add_person(name: str, infected: bool):
    """
    Add or update a person's infection status.
    Returns True if newly added, False if updated.
    """
    cleaned_name = clean_name(name)

    if cleaned_name in infection_status:
        infection_status[cleaned_name] = infected
        return False
    else:
        infection_status[cleaned_name] = infected
        return True


def add_contact(person1: str, person2: str, duration: int):
    """
    Add a contact event between two people.
    """
    if duration <= 0:
        return

    p1 = clean_name(person1)
    p2 = clean_name(person2)

    if p1 == p2:
        return

    # Auto-add missing people as not infected
    if p1 not in infection_status:
        add_person(p1, False)

    if p2 not in infection_status:
        add_person(p2, False)

    contacts.append((p1, p2, duration))


def get_high_risk_contacts() -> list:
    """
    Returns a list of high-risk exposure:
    (exposed_person, infected_person, total_exposure_time)
    """
    exposure_totals = {}

    for p1, p2, duration in contacts:
        p1_infected = infection_status.get(p1, False)
        p2_infected = infection_status.get(p2, False)

        # Only consider contacts involving exactly one infected person
        if p1_infected and not p2_infected:
            key = (p2, p1)
        elif p2_infected and not p1_infected:
            key = (p1, p2)
        else:
            continue

        exposure_totals[key] = exposure_totals.get(key, 0) + duration

    # Filter exposures >= 15 minutes
    high_risk = [
        (exposed, infected, total)
        for (exposed, infected), total in exposure_totals.items()
        if total >= 15
    ]

    # Sort by exposure time (highest first)
    high_risk.sort(key=lambda x: x[2], reverse=True)

    return high_risk


# Sample Data (Required)

add_person("Alice", False)
add_person("Bob", True)
add_person("Rose", False)
add_person("John", False)
add_person("Emma", False)

add_contact("Alice", "Bob", 35)
add_contact("Alice", "Bob", 15)
add_contact("Bob", "Rose", 10)
add_contact("Bob", "Rose", 10)
add_contact("John", "Bob", 5)
add_contact("Emma", "Alice", 20)
add_contact("Emma", "Bob", 20)
add_contact("Alice", "John", 10)
add_contact("John", "Rose", 5)
add_contact("Rose", "Emma", 5)
add_contact("Bob", "Emma", 10)
add_contact("Bob", "Emma", 10)


# -----------------------------
# Exposure Report
# -----------------------------

high_risk_contacts = get_high_risk_contacts()

print("\nExposure Report")
print("---------------")
print(f"Total People: {len(infection_status)}")
print(f"Total Contact Events: {len(contacts)}")
print(f"Infected People: {sum(infection_status.values())}")
print(f"High Risk Individuals: {len(high_risk_contacts)}")

print("\nTop Exposures:")
for exposed, infected, total in high_risk_contacts:
    print(f"- {exposed} exposed to {infected} for {total} minutes")
