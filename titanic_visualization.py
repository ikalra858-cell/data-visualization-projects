import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 
import seaborn as sns

""" reading and handling data"""

df = pd.read_csv("titanic.csv")
print(df.head())
df = df.drop(columns=["deck"])
df["age"] = df["age"].fillna(df["age"].median())
df = df.dropna(subset=["embarked","embark_town"])
print(df.isnull().sum())
print(df)


"""visualization"""

# survived vs not survived
sns.countplot(x="survived",data = df ,palette="PuOr",hue="sex")
plt.xlabel("Survived & Not Survived")
plt.title("COUNT OF SURVIVED VS NOT SURVIVED")
plt.show()

# survived vs not survived (gender)
sns.countplot(x="survived",data = df ,palette="PuOr",hue="sex")
plt.xlabel("Survived & Not Survived")
plt.title("COUNT OF SURVIVED VS NOT SURVIVED (GENDER)")
plt.show()

# survived vs not survived (class)
sns.countplot(x="pclass", data=df , hue="survived", palette="plasma")
plt.xlabel("Survived & Not Survived")
plt.title("COUNT OF SURVIVED VS NOT SURVIVED (CLASS)")
plt.show()

# age distribution 
sns.histplot(x="age" , data=df, color="red")
plt.xlabel("Age Distribution")
plt.title("AGE DISTRIBUTION")
plt.show()

"""numerical"""

# count of survived vs non survived 
count = df["survived"].value_counts()
print(count)

# % of total survived
total = len(df)
survived = df["survived"].sum()
pct_survived = (survived/total)*100
print(pct_survived)

# survival rate by gender
males = df[df["sex"] == "male"] 
male_survived = males["survived"].sum()
male_total = len(males)
pct_male_survived = (male_survived/male_total)*100
print(pct_male_survived)

female = df[df["sex"] == "female"]
female_survived = female["survived"].sum()
total_female = len(female)
pct_female_survived = (female_survived/total_female)*100
print(pct_female_survived)

# survival by class 
class1 = df[df["pclass"] == 1]
total_class1_survived  = class1["survived"].sum()
total_pclass = len(class1)
pct_class1 = (total_class1_survived/total_pclass)*100
print(pct_class1)

class2 = df[df["pclass"] == 2]
total_class2_survived = class2["survived"].sum()
total_pclass = len(class2)
pct_class2 = (total_class2_survived/total_pclass)*100
print(pct_class2)

class3 = df[df["pclass"] == 3]
total_class3_survived = class3["survived"].sum()
total_pclass = len(class3)
pct_class3 = (total_class3_survived/total_pclass)*100
print(pct_class3)