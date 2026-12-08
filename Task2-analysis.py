# analysis.py - Pandas EDA for Hospital Appointments
import pandas as pd

df = pd.read_csv("appointments.csv")

print("Original Shape:", df.shape)
print(df.head())

# Cleaning
df = df.drop_duplicates()
df['appointment_date'] = pd.to_datetime(df['appointment_date'], errors='coerce')
df = df.dropna(subset=['appointment_date', 'doctor_name', 'status'])
df['status'] = df['status'].str.strip().str.title()
df = df[df['status'].isin(['Confirmed', 'Cancelled', 'No-Show', 'Completed'])]
df['department'] = df['department'].fillna('General')

print("\nCleaned Shape:", df.shape)

# Indicators
total = len(df)
cancel_rate = (df['status'] == 'Cancelled').mean() * 100
no_show_rate = (df['status'] == 'No-Show').mean() * 100

print(f"\nTotal Appointments: {total}")
print(f"Cancellation Rate: {cancel_rate:.2f}%")
print(f"No-Show Rate: {no_show_rate:.2f}%")

# Group Analytics
print("\n--- Appointments per Doctor ---")
print(df.groupby('doctor_name').size().sort_values(ascending=False))

print("\n--- Appointments per Department ---")
print(df.groupby('department').size())

print("\n--- Appointments per Day ---")
df['day'] = df['appointment_date'].dt.date
print(df.groupby('day').size())

print("\n--- Most Popular Doctor ---")
print(df['doctor_name'].value_counts().head(1))
