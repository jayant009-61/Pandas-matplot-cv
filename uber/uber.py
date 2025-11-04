import pandas as pd 
df=pd.read_csv("uber/uber.csv")

# print(df.head(10))
# print(df.shape)
# print(df.columns)
# print(df.info())
# print(df.isnull())
print(df[["Booking Value","Ride Distance"]].describe()) 