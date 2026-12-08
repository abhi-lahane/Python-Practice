
# ==========================================
# PYTHON DATETIME MODULE
# ==========================================

import datetime

# 1. CURRENT DATE
today = datetime.date.today()
print("Current Date:", today)


# 2. CURRENT DATE AND TIME
now = datetime.datetime.now()
print("Current Date and Time:", now)


# 3. CURRENT TIME
current_time = datetime.datetime.now().time()
print("Current Time:", current_time)


# 4. CREATE A SPECIFIC DATE
d = datetime.date(2026, 12, 9)
print("Specific Date:", d)


# 5. CREATE A SPECIFIC TIME
t = datetime.time(10, 30, 45)
print("Specific Time:", t)


# 6. CREATE DATE AND TIME
dt = datetime.datetime(2026, 12, 9, 10, 30, 45)
print("DateTime:", dt)


# 7. EXTRACT DATE COMPONENTS
now = datetime.datetime.now()

print("Year:", now.year)
print("Month:", now.month)
print("Day:", now.day)
print("Hour:", now.hour)
print("Minute:", now.minute)
print("Second:", now.second)


# 8. FORMATTING DATE USING STRFTIME()
now = datetime.datetime.now()

print("Date:", now.strftime("%d-%m-%Y"))
print("Time:", now.strftime("%H:%M:%S"))
print("Day:", now.strftime("%A"))
print("Month:", now.strftime("%B"))
print("Complete:", now.strftime("%d/%m/%Y %I:%M %p"))


# 9. CONVERT STRING INTO DATE USING STRPTIME()
date_string = "09-12-2026"

date_object = datetime.datetime.strptime(
    date_string, "%d-%m-%Y"
)

print("Converted Date:", date_object)


# 10. DATE DIFFERENCE
date1 = datetime.date(2026, 12, 9)
date2 = datetime.date(2026, 12, 20)

difference = date2 - date1

print("Date Difference:", difference.days, "days")


# 11. ADD DAYS USING TIMEDELTA
today = datetime.date.today()

new_date = today + datetime.timedelta(days=7)

print("After 7 Days:", new_date)


# 12. SUBTRACT DAYS
old_date = today - datetime.timedelta(days=5)

print("5 Days Before:", old_date)


# 13. ADD HOURS
now = datetime.datetime.now()

new_time = now + datetime.timedelta(hours=5)

print("After 5 Hours:", new_time)


# 14. CHECK LEAP YEAR
year = 2024

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print(year, "is Leap Year")
else:
    print(year, "is Not Leap Year")


# 15. WEEKDAY
today = datetime.date.today()

print("Weekday Number:", today.weekday())
# Monday = 0 and Sunday = 6


# 16. ISOWEEKDAY
print("ISO Weekday:", today.isoweekday())
# Monday = 1 and Sunday = 7


# 17. TIMESTAMP
now = datetime.datetime.now()

print("Timestamp:", now.timestamp())


# 18. UTC CURRENT TIME
utc_time = datetime.datetime.now(datetime.timezone.utc)

print("UTC Time:", utc_time)


# 19. REPLACE DATE
today = datetime.date.today()

new_date = today.replace(year=2027)

print("Replaced Year:", new_date)


# 20. COMPARE TWO DATES
date1 = datetime.date(2026, 12, 9)
date2 = datetime.date(2026, 12, 20)

if date1 < date2:
    print("Date1 is Earlier")
else:
    print("Date2 is Earlier")


# ==========================================
# END OF DATETIME MODULE
# ==========================================
