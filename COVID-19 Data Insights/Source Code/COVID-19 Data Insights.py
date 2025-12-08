import numpy as np
# NumPy Project 02 - COVID-19 Data Insights
# This script simulates COVID-19 daily cases for 3 regions (A, B, C)
# and performs basic analytics using NumPy.

# 1. Create synthetic COVID-19 case data (30 days, 3 regions)
days = np.arange(1, 31)

region_a = np.array([
    50, 60, 65, 70, 80, 90, 120, 150, 160, 170, 180,
    190, 200, 210, 220, 230, 240, 260, 270, 280,
    290, 300, 310, 320, 330, 340, 350, 360, 380, 400
])

region_b = np.array([ 
    30, 35, 40, 45, 55, 65, 75, 90, 110, 130,
    150, 160, 170, 175, 180, 185, 190, 200, 210, 215,
    220, 225, 230, 240, 250, 260, 270, 280, 290, 300
])

region_c = np.array([
    20, 25, 30, 35, 40, 45, 55, 65, 70, 80, 90, 100,
    110, 120, 130, 140, 145, 150, 155, 160, 170,
    180, 185, 190, 195, 200, 205, 210, 215, 220
])
print(len(region_a), len(region_b), len(region_c))  # should print: 30 30 30

cases = np.column_stack((region_a, region_b, region_c))
print("Shape:", cases.shape)

# Stack region into a 2D array: shape (30 days * 3 regions)
cases = np.column_stack((region_a, region_b, region_c))

print("COVID-19 Daily Cases Data (First 5 Days):")
print(cases[:5])  # first 5 days
print("\nShape of cases array:", cases.shape)

# 2. Total cases per region
total_cases_per_region = np.sum(cases, axis=0)
print("\nTotal cases per region(A, B, C):")
print(total_cases_per_region)

# 3. Average daily cases per region
avg_daily_cases_per_region = np.mean(cases, axis=0)
print("\nAverage daily cases per region(A, B, C):")
print(avg_daily_cases_per_region)

# 4. Day-wise total across all regions
total_cases_per_day = np.sum(cases, axis=1)
print("\nTotal cases per day(first 10 days):")
print(total_cases_per_day[:10])

# 5. Identify peak day (max total cases)
peak_day_index = np.argmax(total_cases_per_day)
print("\nPeak day (1-30):", days[peak_day_index])
print("Cases on peak day [Region A, Region B, Region C]:")
print(cases[peak_day_index])

# 6. Simple 7-day moving average for region A
window = 7
moving_avg_a = np.convolve(region_a, np.ones(window) / window, mode='valid')
print("\n7-day moving average for region A (first 5 values):")
print(moving_avg_a[:5])

# 7. Growth comparison between first 10 and last 10 days
first_10_total = np.sum(cases[:10])
last_10_total = np.sum(cases[-10:])
growth_factor = last_10_total / first_10_total

print("\nTotal cases in first 10 days:", first_10_total)
print("Total cases in last 10 days:", last_10_total)
print("Growth factor (last 10 vs first 10 days):", round(growth_factor, 2))
