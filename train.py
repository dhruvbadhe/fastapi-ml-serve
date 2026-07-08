import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression

df = pd.read_csv('housing.csv').iloc[:,:-1].dropna()
print("read the dataset")

X = df.drop('median_house_value', axis=1)
y = df['median_house_value'].copy()
print('split the dataset into')

model = LinearRegression()
model.fit(X, y)
print('trained the model')


joblib.dump(model, 'model.joblib')
print('saved the model')