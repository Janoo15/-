# Sikka | Scenario A · Hackathon Teams

**[Try Sikka — Smart Campus Navigation](https://try-sikka.emergent.host/)**

## About

This project checks hackathon registration and team status for student teams such as Sikka, whose entry is a campus navigation app that guides students to lecture halls.

This standalone Python 3 example uses only the standard library. Run `python display.py` for the Sikka demonstration and `python test_rules.py` for the four tests.

## How to use it

1. Count the students on the proposed roster and check whether any student already belongs to another team.
2. Enter the roster size, duplicate membership flag and hours until the event in `can_register` to check eligibility.
3. If someone leaves, use `team_status` with the remaining member count and hours since the team fell below three to check whether the team is active, waiting or cancelled.

## How to add a change

1. Create your own branch from the latest main branch.
2. Test your change, commit it with a clear message and open a pull request using the repository template.
3. Ask a teammate to review and approve it before merging. Never merge your own pull request.

## Team

The proposed responsibilities are divided as follows.

- Reeman Alhamoud leads product requirements and documentation as Product Owner.
- Najd Alsubaie leads design, fixes and releases as Software Developer.
- Jana Alorimah leads defect reporting, test cases and retesting as QA Tester and QA Engineer.
