#task1
A = ["apple", 70, 5.2] 

#task2
def my_function(start_date, end_date):
    if end_date > start_date:
        raise ValueError("Start date must be before end date.")
    else:
        duration = start_date - end_date
        return f"Start date: {start_date}, End date: {end_date}, Duration: {duration.days} days"