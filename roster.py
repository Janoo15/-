"""Sample roster and withdrawal times for the Sikka demonstration."""
SIKKA = ("Reeman Alhamoud", "Najd Alsubaie", "Jana Alorimah")
WITHDRAWAL_HOUR = 0
CHECK_HOURS = (23, 24)


def has_duplicate(roster, other_teams):
    return len(set(roster)) != len(roster) or any(
        set(roster).intersection(team) for team in other_teams
    )
