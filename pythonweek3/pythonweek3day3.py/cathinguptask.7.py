import statistics
from turtle import pd
sales = [
    120, 150, 130, 180, 200,
    170, 160, 190, 220, 210,
    140, 155, 175, 185, 195
]
mean_sales = statistics.mean(sales)
median_sales = statistics.median(sales)
mode_sales = statistics.mode(sales)
print(f"Mean Sales: {mean_sales}")
print(f"Median Sales: {median_sales}") 
print(f"Mode Sales: {mode_sales}")
top_3 = sorted(sales, reverse=True)[:3]
bottom_3 = sorted(sales)[:3]
print(f"Top 3 Sales: {top_3}")
print(f"Bottom 3 Sales: {bottom_3}")


average_sales = sum(sales) / len(sales)
days_above_avg = sum(1 for s in sales if s > average_sales)
percentage = (days_above_avg / len(sales)) * 100

print(f"Average Sales: {average_sales:.2f}")
print(f"Percentage of days above average: {percentage:.2f}%")

minimum = min(sales)
maximum = max(sales)
group_width = (maximum - minimum) / 3


low_sales = []
medium_sales = []
high_sales = []

for sale in sales:
    if sale <= minimum + group_width:
        low_sales.append(sale)
    elif sale <= minimum + 2 * group_width:
        medium_sales.append(sale)
    else:
        high_sales.append(sale)


print("Low Sales:", low_sales)
print("Medium Sales:", medium_sales)
print("High Sales:", high_sales)