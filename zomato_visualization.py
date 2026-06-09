import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sns

"""DATA CLEANING"""

df = pd.read_csv("zomato.csv",encoding="latin1")
print(df.head())
df.info()
df = df.dropna(subset=["Cuisines"])
df = df.drop_duplicates()
print(df.isnull().sum())
print(df["Votes"].unique())
print(df["Price range"].unique())
print(df["Average Cost for two"].unique())
print(df["Country Code"].unique())
print(df["Cuisines"].unique())
print(df["City"].unique())
print(df["Has Table booking"].unique())
print(df["Has Online delivery"].unique())
df["City"] = df["City"].replace("ÛÁstanbul", "Istanbul")


"""DATA ANALYSIS"""

# # city analysis
print(len(df))
print(len(df.columns))
city = df["City"].value_counts()
print(city)
print(city.head())
print(city.tail())

city_votes = df.groupby("City")["Votes"].sum()
print(city_votes)
highest_votes = city_votes.idxmax()
print(highest_votes)

city_avg_votes = df.groupby("City")["Votes"].mean()
highest_city = city_avg_votes.idxmax()
print(highest_city)
max_avg = city_avg_votes.max()
print(max_avg)

# restaurant analysis 
restaurant = df["Restaurant Name"].value_counts()
print(restaurant)
restaurant_votes = df.groupby("Restaurant Name")["Votes"].sum()
print(restaurant_votes)
highest_votes = restaurant_votes.idxmax()
max_votes_value = restaurant_votes.max()
print(highest_votes, max_votes_value)
unique_rest = df["Restaurant Name"].nunique()
print(unique_rest)

# votes analysis 
votes  = df["Votes"].value_counts()
avg_votes = votes.mean()
print(avg_votes)
max_vote = votes.max()
print(max_vote)
min_votes = votes.min()
print(min_votes)
max_voted_rest = df.groupby("Restaurant Name")["Votes"].sum().sort_values(ascending = False).head(10)
print(max_voted_rest)
city_wise_vote = df.groupby("City")["Votes"].sum().sort_values(ascending=False).head(10)
print(city_wise_vote)

# cost analysis 
print(df["Average Cost for two"].describe())
cost = df["Average Cost for two"].value_counts().head(10)
print(cost)
avg_cost = cost.mean()
print(avg_cost)
max = cost.max()
print(max)
min = cost.min()
print(min)
df["cost category"] = pd.cut(df["Average Cost for two"],
                              bins=[0,500,2000,1000000],
                               labels=["low","medium","high"])
cost_category = df.groupby("cost category")["Votes"].mean()
print(cost_category)

# cuisine analysis
cuisine = df["Cuisines"].value_counts().head(10)
print(cuisine)
most_popular = df.groupby("Cuisines")["Votes"].mean().sort_values(ascending=False).head(10)
print(most_popular)
print(df["Votes"].dtype)
print(df["Has Online delivery"].unique())
online_delivery = df.groupby("Has Online delivery")["Votes"].mean()
print(online_delivery)
table_booking = df.groupby("Has Table booking")["Votes"].mean()
print(table_booking)


"""VISUALIZATION"""


# top 10 cities with most restaurants
city_counts = df["City"].value_counts().head(10)
sns.barplot(x=city_counts.values, y=city_counts.index)
plt.title("TOP 10 Cities with Most Restaurants")
plt.tight_layout()
plt.show()

# votes distribution 
sns.histplot(df["Votes"], bins=30)
plt.title("Distribution of Votes")
plt.show()

# cost distribution 
sns.histplot(df["Average Cost for two"], bins=30)
plt.title("Distribution of Cost for Two")
plt.xlim(0, 50000)
plt.show()

# cost category vs votes 
df["cost category"] = pd.cut(df["Average Cost for two"],
                              bins=[0,500,2000,1000000],
                               labels=["low","medium","high"])
cost_category = df.groupby("cost category")["Votes"].mean()
sns.barplot(x="cost category", y="Votes", data=df)
plt.title("Cost Category vs Average Votes")
plt.show()

# online delivery vs votes
sns.barplot(x="Has Online delivery", y="Votes", data=df)
plt.title("Online Delivery vs Votes")
plt.show()

# table booking vs votes
sns.barplot(x="Has Table booking", y="Votes", data=df)
plt.title("Table Booking vs Votes")
plt.show()

# most common cuisines 
cuisine_counts = df["Cuisines"].value_counts().head(10)
sns.barplot(x=cuisine_counts.values, y=cuisine_counts.index)
plt.title("Top 10 Cuisines")
plt.tight_layout()
plt.show()

# most popular cuisines by votes
popular_cuisines = df.groupby("Cuisines")["Votes"].mean().sort_values(ascending=False).head(10)
sns.barplot(x=popular_cuisines.values, y=popular_cuisines.index)
plt.title("Top 10 Most Popular Cuisines by Average Votes")
plt.tight_layout()
plt.show()