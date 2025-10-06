import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

dataset = pd.read_csv('C:\\Users\\Karol\\PycharmProjects\\Iris_classification\\data\\IRIS.csv', header=0)
#print(dataset['species'].value_counts())
X = dataset.drop(columns=['species'], axis=1)
Y = dataset['species']
train_X, test_X, train_Y, test_Y = train_test_split(X, Y, test_size=0.2, stratify=Y, random_state=1)
model = LogisticRegression()
model.fit(train_X, train_Y)
prediction = model.predict(test_X)
accuracy = accuracy_score(prediction, test_Y)

output = pd.read_csv('C:\\Users\\Karol\\PycharmProjects\\Iris_classification\\dane.csv', header = 0)
print(model.predict(output))
