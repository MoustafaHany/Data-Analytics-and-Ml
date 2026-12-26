import pandas as pd
import numpy as np 
df = pd.read_excel('Employees.xlsx')
df['Time']=pd.to_datetime(df['HIRE_DATE']).dt.time
df.to_excel('Emp_2.xlsx')






