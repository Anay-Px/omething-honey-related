import matplotlib.pyplot as plt
import pandas as pd


# Load the new data from operations.csv
df = pd.read_csv("operations.csv", header=0)


# Print the column names and first few rows to inspect the structure
print("Column names:", df.columns)
print("First few rows of the dataset:")
print(df.head())


# Ensure the 'Value' column is treated as a string and remove commas if they exist
df['Value'] = df['Value'].apply(lambda x: str(x).replace(',', '') if isinstance(x, str) else x)


# Convert the 'Value' column to numeric, coerce errors to NaN (in case of conversion issues)
df['Value'] = pd.to_numeric(df['Value'], errors='coerce')


# Drop rows where 'Value' is NaN (if any errors were encountered during conversion)
df.dropna(subset=['Value'], inplace=True)


# Get the unique states and years from the data
unique_states = df['State'].unique()
unique_years = df['Year'].unique()


# Plot the total production for each state over time
plt.figure(figsize=(12, 8))


# Plot production for each state
for state in unique_states:
    state_data = df[df['State'] == state].groupby('Year')['Value'].sum()
    plt.plot(state_data.index, state_data, label=state)


# Customize the plot for state-level trends
plt.ylabel('Total Production')
plt.xlabel('Year')
plt.title('Trends of Production at the State Level')
plt.legend(loc='center left', fontsize='small', bbox_to_anchor=(1.1, 0.5))
plt.xticks(unique_years, rotation=45)  # Rotate year labels for better readability


# Show the plot for state-level trends
plt.show()


# Now let's visualize national-level trends (total production across all states)
national_data = df.groupby('Year')['Value'].sum()


# Plot the national-level trend
plt.figure(figsize=(12, 8))


plt.bar(national_data.index, national_data, color='skyblue', label='National Total Production')


# Customize the plot for national-level trends
plt.ylabel('Total National Production')
plt.xlabel('Year')
plt.title('National Production Trends')
plt.xticks(unique_years, rotation=45)  # Rotate year labels for better readability
plt.legend(loc='center right', fontsize='small', bbox_to_anchor=(1.1, 0.5))


# Show the plot for national-level trends
plt.show()

