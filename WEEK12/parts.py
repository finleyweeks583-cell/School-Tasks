def minutes_to_hours(minutes):
    return minutes / 60
 
def session_cost(hours, rate):
    return round(hours * rate, 2)
 
def format_money(amount):
    return "£" + str(round(amount, 2))

def swim_price(minutes, rate):
    