import pandas as pd

# Step 1: Load the CSV with encoding fallback
try:
    df = pd.read_csv('sales_data.csv', encoding='ISO-8859-1')
except UnicodeDecodeError:
    df = pd.read_csv('sales_data.csv', encoding='cp1252')

print("✅ File loaded successfully!")
print("Initial shape:", df.shape)

# Step 2: Check for missing values
print("\nMissing values before cleaning:\n", df.isnull().sum())

# Step 3: Remove duplicate rows
df.drop_duplicates(inplace=True)

# Step 4: Handle missing values
df.fillna(method='ffill', inplace=True)  # forward fill

# Step 5: Standardize text values (example: gender or country if present)
if 'Gender' in df.columns:
    df['Gender'] = df['Gender'].str.strip().str.lower()

if 'Country' in df.columns:
    df['Country'] = df['Country'].str.strip().str.title()

# Step 6: Convert date columns to datetime format
for col in df.columns:
    if 'date' in col.lower():
        df[col] = pd.to_datetime(df[col], errors='coerce')

# Step 7: Rename all columns to lowercase and replace spaces
df.columns = df.columns.str.lower().str.strip().str.replace(' ', '_')

# Step 8: Fix data types for numeric columns
numeric_cols = ['quantity', 'unit_price', 'total_price', 'cost', 'profit', 'age']
for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

# Step 9: Final check
print("\nFinal shape:", df.shape)
print("Final column names:\n", df.columns)

# Step 10: Save cleaned data
df.to_csv('cleaned_sales_data.csv', index=False)
print("\n✅ Cleaned data saved as 'cleaned_sales_data.csv'")

