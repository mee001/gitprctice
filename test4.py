import pandas as pd

data = {
    "Department": ["Devops", "Cloud", "Cloud"],
    "Employee": ["Arya", "Mrityunjay", "Minal"],
    "Salary": ["$1000","$1000","$1000"]
}

df = pd.DataFrame(data)

df.to_excel("dict_new.xlsx", index=False)

print("Excel file created successfully!")
