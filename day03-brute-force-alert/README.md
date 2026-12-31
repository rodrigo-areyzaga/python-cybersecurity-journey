# Brute-Force Alert Check

Day 3 independent project. Asks for a number of failed logins and a
time window in minutes, then says whether to raise an alert.

## Rules

| Condition | Result |
|---|---|
| Failures below 0, or minutes 0 or less | INVALID INPUT |
| 5 or more failures within 10 minutes or less | ALERT |
| Anything else | NO ALERT |

## Run

    python3 alert_check.py

## Tests

| Failures | Minutes | Expected | Result |
|---|---|---|---|
| 5 | 10 | ALERT | Pass |
| 4 | 10 | NO ALERT | Pass |
| 5 | 11 | NO ALERT | Pass |
| 0 | 5 | NO ALERT | Pass |
| 5 | 0 | INVALID INPUT | Pass |

## Limitations

- Non-numeric or decimal input crashes the program.
- The threshold is an assumption, not measured from real logs.
