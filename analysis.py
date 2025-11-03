import pandas as pd

# --- Configuration ---
FILE_NAME = 'weather_data.csv'
TEMP_COLUMN = 'Temperature (C)'

# --- 1. Read and Prepare Data ---
try:
    # Read the CSV file into a Pandas DataFrame
    df = pd.read_csv(FILE_NAME)

    # Convert the Date column to datetime objects
    df['Date'] = pd.to_datetime(df['Date'])

    print(f"Successfully loaded data from {FILE_NAME}")
    print("\n--- Data Preview ---\n", df.head())

except FileNotFoundError:
    print(f"ERROR: The file '{FILE_NAME}' was not found in the project directory.")
    exit()

# --- 2. Calculate Statistics ---

# A. Average Temperature
average_temp = df[TEMP_COLUMN].mean()

# B. Hottest Day (Find the row with the maximum temperature)
hottest_day = df.loc[df[TEMP_COLUMN].idxmax()]

# C. Coldest Day (Find the row with the minimum temperature)
coldest_day = df.loc[df[TEMP_COLUMN].idxmin()]

# --- 3. Display Results ---
print("\n" + "=" * 40)
print("     WEATHER DATA ANALYSIS RESULTS")
print("=" * 40)
print(f"✅ The **Average Temperature** is: **{average_temp:.2f}°C**")

print("\n🔥 The **Hottest Day**:")
print(f"   Date: {hottest_day['Date'].strftime('%Y-%m-%d')}")
print(f"   Temperature: {hottest_day[TEMP_COLUMN]}°C")

print("\n❄️ The **Coldest Day**:")
print(f"   Date: {coldest_day['Date'].strftime('%Y-%m-%d')}")
print(f"   Temperature: {coldest_day[TEMP_COLUMN]}°C")
print("=" * 40)

# Continue from the previous script...

import matplotlib.pyplot as plt

# --- 4. Visualize Results ---

plt.figure(figsize=(10, 6))

# Plot the daily temperature line
plt.plot(df['Date'], df[TEMP_COLUMN], marker='o', linestyle='-', color='skyblue', label='Daily Temperature')

# Draw a line for the Average Temperature
plt.axhline(average_temp, color='green', linestyle='--', linewidth=1.5,
            label=f'Average Temp ({average_temp:.2f}°C)')

# Highlight the Hottest Day
plt.scatter(hottest_day['Date'], hottest_day[TEMP_COLUMN], color='red', s=150, zorder=5)
plt.annotate(f"Hottest\n{hottest_day[TEMP_COLUMN]}$^\circ$C",
             (hottest_day['Date'], hottest_day[TEMP_COLUMN]),
             textcoords="offset points", xytext=(0,15), ha='center', color='red', fontweight='bold')

# Highlight the Coldest Day
plt.scatter(coldest_day['Date'], coldest_day[TEMP_COLUMN], color='blue', s=150, zorder=5)
plt.annotate(f"Coldest\n{coldest_day[TEMP_COLUMN]}$^\circ$C",
             (coldest_day['Date'], coldest_day[TEMP_COLUMN]),
             textcoords="offset points", xytext=(0,-25), ha='center', color='blue', fontweight='bold')

# Set labels and title
plt.title('Daily Temperature Analysis', fontsize=16)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Temperature ($^\circ$C)', fontsize=12)
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle=':', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.show()