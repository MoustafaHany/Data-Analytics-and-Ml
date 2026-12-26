import pandas as pd
Data={
    "Student_ID":[11,12,21,22],
    "Student_Name":['Mostafa','Ahmed','Mariam','Mona'],
    "Student_Score":[96,77,70,87]
}
df=pd.DataFrame(Data)
df.index=[chr(i) for i in range(97,101)]
print(df)
