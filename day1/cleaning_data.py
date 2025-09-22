import pandas as pd

# 📥 Load the Excel file
df = pd.read_excel(r'C:\Users\MOHAMMED AFFAN\OneDrive\Desktop\Elevate labs\day1\Elevate_day1.xlsx')

# 1️⃣ Handle Missing Values
print("Missing values per column:\n", df.isnull().sum())
df.fillna({
    'Income': df['Income'].median(),
    'Education': 'Unknown',
    'Marital_Status': 'Unknown'
}, inplace=True)

# 2️⃣ Remove Duplicate Rows
df.drop_duplicates(inplace=True)

# 3️⃣ Standardize Text Values
df['Education'] = df['Education'].str.strip().str.title()
df['Marital_Status'] = df['Marital_Status'].str.strip().str.title()

# 4️⃣ Convert Date Format (Dt_Customer → dd-mm-yyyy)
df['Dt_Customer'] = pd.to_datetime(df['Dt_Customer'], errors='coerce')
df['Dt_Customer'] = df['Dt_Customer'].dt.strftime('%d-%m-%Y')

# 5️⃣ Rename Columns (lowercase, underscores)
df.columns = [col.strip().lower().replace(' ', '_') for col in df.columns]

# 6️⃣ Fix Data Types
df['year_birth'] = pd.to_numeric(df['year_birth'], errors='coerce').astype('Int64')
df['income'] = pd.to_numeric(df['income'], errors='coerce')  # Ensure numeric
df['income'] = df['income'].fillna(df['income'].median())    # Fill missing with median
df['income'] = df['income'].round().astype('Int64')  
df['dt_customer'] = pd.to_datetime(df['dt_customer'], format='%d-%m-%Y', errors='coerce')

# ✅ Final Check
print("\nCleaned Data Types:\n", df.dtypes)
print("\nCleaned Sample:\n", df.head())

# 💾 Save the cleaned data to a new Excel file
try:
    df.to_excel(r'C:\Users\MOHAMMED AFFAN\OneDrive\Desktop\Elevate labs\day1\    git add [cleaning_data.py](http://_vscodecontentref_/0)cleaned_elevate_day1.xlsx', index=False)
    print("✅ File saved successfully.")
except Exception as e:
    print("❌ Save failed:", e)