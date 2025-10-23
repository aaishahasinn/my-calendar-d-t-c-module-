import datetime
import calendar

# get current date
today = datetime.date.today()

print("📅 Welcome to the Mini Calendar Viewer!")
print("--------------------------------------")
print(f"Today's Date: {today.strftime('%A, %B %d, %Y')}")
print("\nHere’s this month’s calendar:\n")

# show current month's calendar
print(calendar.month(today.year, today.month))

# ask user for another month
year = int(input("\nEnter a year to view: "))
month = int(input("Enter a month number (1-12): "))

print(f"\n📆 Calendar for {calendar.month_name[month]} {year}:\n")
print(calendar.month(year, month))

print("✨ Stay organized & keep shining! ✨")
