failed_logins = int(input("How many failed logins?\n"))
per_minute = int(input("In how many minutes?\n"))

if failed_logins < 0 or per_minute <= 0:
    print("INVALID INPUT")
elif failed_logins >= 5 and per_minute <= 10:
    print("ALERT")
else:
    print("NO ALERT")
