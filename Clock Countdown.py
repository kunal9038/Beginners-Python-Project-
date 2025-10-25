from datetime import datetime

date1_str = input("Enter the first date (YYYY-MM-DD): ")
date2_str = input("Enter the second date (YYYY-MM-DD): ")

date_format = "%Y-%m-%d"
date1 = datetime.strptime(date1_str, date_format)
date2 = datetime.strptime(date2_str, date_format)

difference = date2 - date1

print("Difference", difference)
print("Total days", difference.days)
print("Total Seconds", difference.total_seconds())


