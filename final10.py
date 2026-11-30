import pandas as pd
df= pd.read_excel("employee_data.xlsx")
print(df.head())
print(df.isnull().sum())
df["Department"]= df["Department"].fillna("Unknown")
df["Age"]= df["Age"].fillna(df["Age"].mean())
df["Salary"]= df["Salary"].fillna(df["Salary"].mean())
df["Experience"]= df["Experience"].fillna(df["Experience"].mean())
def salery_level(salery):
    if salery >= 60000:
        return "High"
    if salery >= 40000:
            return "Medium"
    else:
        return "Low"
df["Salary-level"]= df["Salary"].apply(salery_level)
df=df.drop_duplicates()
df.to_excel("cleaned_employee_data.xlsx", index=False)

    
    
