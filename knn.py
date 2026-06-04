# import libraries
from sklearn.neighbors import KNeighborsClassifier
import pandas as pd

# read data
churn_df = pd.read_csv("telecom_churn_clean.csv")

#print(churn_df.head())
#print(churn_df.loc[0])

# clean data for fitting
x = churn_df[["total_day_charge", "total_day_calls"]].values
y = churn_df["churn"].values

# initiating knn model
knn = KNeighborsClassifier()

knn.fit(x, y) # fit model



