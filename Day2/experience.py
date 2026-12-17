started=int(input("Enter started working year: "))
month=int(input("Enter started working month"))
day=int(input("Enter started working day"))
current_year=2026
current_month=12
current_day=16
years=current_year-started
months=current_month-month
days=current_day-day
if days<0:
    days+=30
    months-=1
if months<0:
    months+=12
    years-=1
print(years,"years",months,"months",days,"days")