import pandas as pd

import numpy as np

df = pd.read_csv(r"A:\ostad\_numpy yt\Employee salary dataset\employee_salary.csv")

print(df.head())


# checking tha missing values 
print("Missing values in each column")

print(df.isnull().sum())

df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')

df['Salary'] = df['Salary'].fillna(df['Salary'].mean())

df['Age'] = pd.to_numeric(df['Age'], errors= 'coerce')

df['Age'] = df['Age'].fillna(df['Age'].median())

df['Experience'] = pd.to_numeric(df['Experience'], errors='coerce')

df['Experience'] = df['Experience'].fillna(df['Experience'].mean())

df['Gender'] = df['Gender'].replace({'M':'Male','F':'Female'})

if df['Gender'].isnull().any():
    df['Gender'].fillna(df['Gender'].mode()[0],inplace=True)



df.replace([np.inf,-np.inf],np.nan,inplace=True)


numeric_cols = df.select_dtypes(include=[np.number]).columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

# remove duplicate records 

df.drop_duplicates(inplace=True)

# replace negative salary

df['Salary'] = np.where(df['Salary']<0,df['Salary'].mean(),df['Salary'])

salary_mean = df['Salary'].mean()

salary_std = df['Salary'].std()

lower_bound = salary_mean- (3*salary_std)

upper_bound = salary_mean + (3*salary_std)

df = df[(df['Salary'] >= lower_bound) & (df['Salary']<= upper_bound)]

df.to_csv('cleaned_Data.csv', index= False)

print("Data cleaning completed! Saved as 'cleaned_Data.csv'")