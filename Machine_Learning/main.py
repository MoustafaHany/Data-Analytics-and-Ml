import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns
from sklearn.linear_model import LinearRegression
df=pd.read_csv('Machine_Learning\Housing_Data.csv')
x=df[['Size_m2','Bedrooms']]
y=df['Price']
model = LinearRegression()
model.fit(x,y)
prediction = model.predict([[60,2]])[0]
print('The Prediction Size_m2 = 60 & Number of Bedrooms = 2: ',round(prediction,3))
print('Theta 0 = ',model.intercept_)
print('Theta 1 = ',model.coef_[0])
print('Theta 2 = ',model.coef_[1])
print(f"{model.intercept_.astype(int)} + {model.coef_[0].astype(int)} X1 + {model.coef_[1].astype(int)} X2 ")
df['pred_Price']=model.predict(x).astype(int)
df.to_excel('New_Data.xlsx')
print(df.head(20))
plt.figure(figsize=(10,6))
sns.countplot(x=df['Bedrooms'],data=df,hue=df['Bedrooms'])
plt.show()
plt.figure(figsize=(10,6))
plt.scatter(df['Size_m2'],df['Price'],c='blue',label='Data Points')
model1= LinearRegression()
x_line=df[['Size_m2']]
model1.fit(x_line,y)
y_line=model1.predict(x_line)
plt.plot(x_line,y_line,c='red',label='Linear Regression')
plt.scatter(60,round(prediction,3),c='green',label='Prediction Point',s=200)
plt.legend()
plt.grid()
plt.show()



