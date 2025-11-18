import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Titanic Dataset.csv")
df.head(10)

sns.boxplot(data = df, x = "Embarked", y = "Age")
plt.show()

plt.scatter(x = df["Fare"], y = df["Survived"])
plt.ylabel("Survived")
plt.xlabel("Fare")
plt.show()

plt.scatter(x = df["Parch"], y = df["Survived"])
plt.ylabel("Survived")
plt.xlabel("Parch")
plt.show()

plt.scatter(x = df["SibSp"], y = df["Survived"])
plt.ylabel("Survived")
plt.xlabel("SibSp")
plt.show()

association_categorial = pd.crosstab(df["Gender"], df["Embarked"])
print(association_categorial)