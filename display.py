from roster import SIKKA, CHECK_HOURS, WITHDRAWAL_HOUR, has_duplicate
from rules import can_register, team_status


def main():
    print("Sikka | Smart Campus Navigation | Sample registration")
    for hours in (49, 48):
        accepted = can_register(len(SIKKA), has_duplicate(SIKKA, []), hours)
        print(hours, "hours before start:", "Accepted" if accepted else "Registration closed.")
    print("Example after acceptance: one of three members withdraws.")
    for hour in CHECK_HOURS:
        elapsed = hour - WITHDRAWAL_HOUR
        status = team_status(len(SIKKA) - 1, elapsed)
        if status == "waiting":
            left = 24 - elapsed
            status += f" ({left} hour{'s' if left != 1 else ''} left)"
        print(elapsed, "hours after withdrawal:", status)


if __name__ == "__main__":
    main()
