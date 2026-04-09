import pandas as pd

# Load dataset
df = pd.read_csv("dataset.csv")

# 1. Handle missing values safely
df = df.ffill()  # replaces the deprecated fillna(method='ffill')

# 2. Remove duplicates
df = df.drop_duplicates()

# 3. Standardize text columns only if they exist
if 'gender' in df.columns:
    df['gender'] = df['gender'].astype(str).str.lower().str.strip()

if 'country' in df.columns:
    df['country'] = df['country'].astype(str).str.title().str.strip()

# 4. Fix date format if a date column exists
for col in df.columns:
    if 'date' in col.lower():
        df[col] = pd.to_datetime(df[col], errors='coerce').dt.strftime('%d-%m-%Y')

# 5. Rename columns uniformly
df.columns = df.columns.str.lower().str.replace(' ', '_')

# 6. Convert 'age' to integer if present
if 'age' in df.columns:
    df['age'] = pd.to_numeric(df['age'], errors='coerce').astype('Int64')

# Save cleaned file
df.to_csv("dataset_cleaned.csv", index=False)
print("✅ Data cleaning completed successfully!")
