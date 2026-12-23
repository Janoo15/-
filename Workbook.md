# Sikka | RP05 Final Project

**[Try Sikka — Smart Campus Navigation](https://try-sikka.emergent.host/)**

**Scenario A — Hackathon Teams** · Due 24 December 2026

**Hackathon entry** — Sikka uses a student's timetable, a 3D campus map and directional arrows to guide them to lecture halls. This workbook examines how the team registers its entry and keeps its place after a withdrawal.

**Repository link** — https://github.com/Janoo15/-

| Name | Proposed role | GitHub username |
|---|---|---|
| Reeman Alhamoud | Product Owner | techreeman |
| Najd Alsubaie | Software Developer | Najd17 |
| Jana Alorimah | QA Tester and QA Engineer | Janoo15 |

The course specifies four students. Confirm that the instructor accepts three students covering four roles.

## 1.1 Problem statement

| Field | Answer |
|---|---|
| User | Student team leaders entering a hackathon |
| Problem | A single withdrawal can make a team ineligible. |
| When and where | During online registration and roster changes before the hackathon |
| Evidence | Sikka has three members. One withdrawal would leave two, one below the minimum. This is a worked example. |
| Numeric goal | Zero incorrect cancellations before the 24-hour replacement deadline. |

During online registration and roster changes before a hackathon, student team leaders risk losing their place when someone withdraws. For example, one withdrawal would reduce Sikka from three members to two, below the minimum. The goal is zero incorrect cancellations before the 24-hour replacement period ends.

## 1.2 Requirements

| Type | Requirement |
|---|---|
| Functional 1 | Accept a roster only if it has 3–5 students and none belongs to another team. |
| Functional 2 | Reject new registrations when 48 hours or less remain before the event. |
| Functional 3 · Special rule | If membership falls below three, mark the team as waiting. Restore active status if it regains at least three members before 24 hours pass. Cancel it at 24 hours if still short. |
| Non-functional 1 | Return a registration decision within 2 seconds for at least 95 of 100 test requests. |
| Non-functional 2 | Display a roster status change within 5 seconds of a withdrawal in 100 of 100 test updates. |

## 1.3 User stories and acceptance criteria

| Story | Given | When | Then |
|---|---|---|---|
| As a team leader, I want to register our team so we can present Sikka. | Three students belong to no other team and 49 hours remain. | I submit the roster. | Registration succeeds. |
| As a team leader, I want time to replace a member so we can keep our place. | A withdrawal left two members 23 hours ago. | I check our status. | I see waiting with one hour left. |
| As a participant, I want a clear deadline so I know whether we can enter. | Three eligible students are ready and exactly 48 hours remain. | I submit the roster. | The system rejects registration and displays “Registration closed.” |

## 1.4 Modules and contract

| Proposed module | Does | Does not |
|---|---|---|
| rules.py | Decides registration eligibility and team status. | Store student records. |
| roster.py | Stores the sample roster and withdrawal time and checks for duplicates. | Decide eligibility. |
| display.py | Shows decisions and time remaining. | Change team records or rules. |

**Proposed contract** — `can_register(members, has_duplicate, hours_before_start)`

- Input — A nonnegative integer member count, a Boolean indicating existing membership elsewhere and nonnegative hours until the start.
- Output — Return True only for 3–5 members, no duplicate membership and more than 48 hours remaining. Otherwise return False.
- Invalid input — Return False for wrong types or negative counts or times.
