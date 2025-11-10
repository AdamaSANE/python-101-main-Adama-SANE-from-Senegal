# Take in the following three values from the user:
# 1. investment amount
# 2. interest rate in percentage
# 3. number of years to invest
#
# Calculate the future values and print them to the console.
values_user = input("Enter the investment amount, interest rate (in %), and number of years to invest, separated by commas: ")
investment_amount, interest_rate_percent, years_to_invest = values_user.split(",")
investment_amount = float(investment_amount)
interest_rate = float(interest_rate_percent) / 100
years_to_invest = int(years_to_invest)
future_value = investment_amount * (1 + interest_rate) ** years_to_invest
print(f"Future value of the investment: ${future_value:,.2f}")