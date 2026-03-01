import pandas as pd
import numpy as np
print("=== 1. Creating Series ===")
s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
print(s)
print("\n=== 2. Creating DataFrame ===")
data = {
'Name': ['Alice', 'Bob', 'Charlie', 'David'],
'Age': [25, 30, 35, 40],
'Dept': ['IT', 'HR', 'IT', 'HR'],
'Salary': [50000, 60000, 55000, 58000]
}
df = pd.DataFrame(data)
print(df)
print("\n === 3. Basic Information ===")
print("Shape:", df.shape)
print("\n Info:")
df.info()

print("\n=== 4. Head and Tail ===")
print(df.head(2))
print(df.tail())

print("\n === 5. Selcting Columns ===")
print(df['Name'])
print(df[['Name', 'Salary']])
print("\n === 7. Adding New Column === ")
df['Bonus'] = [2000, 3000, 2500, 2800]
print(df)

print("\n === 8. Dropping Columns ===")
df_dropped = df.drop('Bonus', axis = 1)
print(df_dropped)

print("\n 9. Handling Misssing Values === ")
df_nan = pd.DataFrame({
    'A': [1,2,np.nan],
    'B': [4,np.nan,6]
})
print(df_nan)

print("\n Check missing Values:")
print(df_nan.isnull())

print("\n Drop Missing Values:")
print(df_nan.dropna())

print("\n === 10. Statistical Functions ===")
print("Mean Salary:", df['Salary'].mean())
print("Sum Salary:", df['Salary'].sum())
print("Max Salary:", df['Salary'].max())
print("Min Salary:", df['Salary'].min())

print("\n=== 11. Sorting Data === ")
print(df.sort_values(by = 'Salary'))

print("\n=== 12. Filtering Data (Salary > 55000) === ")
print(df[df['Salary'] > 55000])

print("\n=== 13. GroupBy === ")
print(df.groupby('Dept')['Salary'].mean())

print("\n=== 14. Apply Function (Inctrease Salary by 1000) === ")
df['Salary'] = df['Salary'].apply(lambda x: x + 1000)
print(df)

print("\n=== 15. Value Counts ===")
print(df['Dept'].value_counts())

print("\n === 16. Describe (Summary Statistics) ===")
print(df.describe())

print("\n === 17. Export Data to CSV ===")
df.to_csv("output.csv", index = False)
print("Data exported to output.csv")
df = pd.read_csv("output.csv")
print(df.head())