import pandas as pd
import numpy as np 
df=pd.read_excel('Employees.xlsx')
print(df.iloc[df['SALARY']>=17000,['FIRST_NAME','SALARY']])

