# import pandas as pd
# my_dict = {
#     "name": ["Alice"],
#     "age": [25],
#     "city": ["Delhi"]
# }
# d=pd.DataFrame(my_dict)
# print(d)


# import pandas as pd
# df=pd.read_csv("money.csv")
# print(df)


# import pandas as pd
# dict={
#     "name":["Jayant","Goldie","Ajay","Nishant","Ram"],
#     "age":[16,30,21,21,19],
#     "city":["gwalior","Bhind","Morena","Datiya","Ujjan"]
# }
# d=pd.DataFrame(dict)
# print(d)


# import pandas as pd
# l1=["jayant","nishant","ajay"]
# d=pd.Series(l1)
# print(d)  


#--------------------index se value nikalna-----------------------
# import pandas as pd
# l1=["jayant","nishant","ajay"]
# print(l1[1])
 

#-------------------index dena--------------------------------
# import pandas as pd
# l1=["jayant","nishant","ajay"]
# myvar = pd.Series(l1, index = ["x", "y", "z"])
# print(myvar)
# print(myvar["x"])

#------------------to make series----------------------
# import pandas as pd
# calories = {"day1": 420, "day2": 380, "day3": 390}
# myvar = pd.Series(calories)
# print(myvar)


#-------------------------index se value nikalna------------------------
# import pandas as pd
# calories = {"day1": 420, "day2": 380, "day3": 390}
# myvar = pd.Series(calories, index = ["day1", "day2"])
# print(myvar)


#---------------------------------to find how much rows--------------------------------
# import pandas as pd
# pd.options.display.max_rows=2
# df=pd.read_csv("money.csv")
# print(df)


#-----------------------------save dataframe to csv---------------------
# import pandas as pd
# dict={
#     "name":["Jayant","Goldie","Ajay","Nishant","Ram"],
#     "age":[16,30,21,21,19],
#     "city":["gwalior","Bhind","Morena","Datiya","Ujjan"]
# }
# df=pd.DataFrame(dict)
# df.to_csv("dict.csv")
# print(df)



#------------------------------------------Viewing and inspecting data-----------------------------------------

#------------------------------returns the first n rows-----------------------------------
# import pandas as pd
# d=pd.read_csv("money.csv")
# df=d.head(5)
# print(df)


#---------------------------------niche ke panch dedega-----------------------------------
# import pandas as pd
# d=pd.read_csv("money.csv")
# df=d.tail(5)
# print(df)


#-----------------------------------returns tuple (rows , columns)------------------------------
# import pandas as pd
# d=pd.read_csv("money.csv")
# df=d.shape
# print(df)


#------------------------------------give info----------------------------------------------
# import pandas as pd
# d=pd.read_csv("money.csv")
# df=d.info()
# print(df)


#----------------------------------tells Summary statistics for numerical columns.-----------------------------
# import pandas as pd
# d=pd.read_csv("money.csv")
# df=d.describe()
# print(df)


#---------------------------------Displays column data types-----------------------------------
# import pandas as pd
# d=pd.read_csv("money.csv")
# df=d.dtypes
# print(df)


#------------------------------------set_index----------------------------------------------

# import pandas as pd
# a={
#     "name":["Jayant","Goldie","Ajay","Nishant","Ram"],
#     "age":[16,30,21,21,19],
#     "city":["gwalior","Bhind","Morena","Datiya","Ujjan"]
# }
# df=pd.DataFrame(a)
# print(df.set_index("name"))


#--------------------------------------reset_index----------------------------------------------

# import pandas as pd
# a={
#     "name":["Jayant","Goldie","Ajay","Nishant","Ram"],
#     "age":[16,30,21,21,19],
#     "city":["gwalior","Bhind","Morena","Datiya","Ujjan"]
# }
# df=pd.DataFrame(a)
# b=df.set_index("name")
# print(b)
# c=b.reset_index()
# print(c)


#--------------------------------------locate index se hota hai-------------------------------------------

# import pandas as pd
# a={
#     "name":["Jayant","Goldie","Ajay","Nishant","Ram"],
#     "age":[16,30,21,21,19],
#     "city":["gwalior","Bhind","Morena","Datiya","Ujjan"]
# }
# df=pd.DataFrame(a)
# print(df.loc[1])


#--------------------------------------------------------------------------------------

import pandas as pd
df=pd.read_csv("data.csv")
# print(df.sort_values("Calories"))                                                          #is mein counting ke hisab se sidha ata hai

# print(pd.DataFrame(df))
# print(df.shape)
# print(df.head(5))
# print(df.tail(5))
# print(df.columns)                                                                          #display columns names
# print(df["Duration"].mean())                                                               #display mean 
# a=pd.DataFrame(df)
# a["Exam_Score"]=[97,85,41,78,98,52,64,78,85,74,85,89,96,87,41,58,68,75,94,92,97,83,75,84,78,65,25,98,96,91,90,80]
# print(a)                                                                                   #to add column and row
# print("Minimum value is: ",a["Exam_Score"].min())                                          #min value find kar ne ke liye
# print("Maximum value is: ",a["Exam_Score"].max())                                          #max value find kar ne ke liye
# print(df["Duration"].sum())                                                                #sum kar ne ke liye
# print((df["Maxpulse"]>130).sum())                                                          #to count no. of people who have above 130+ Maxpulse
# print(df["Duration"].median())                                                             #to find median
# print(df["Maxpulse"]+5)                                                                    #to add 5
# b=a["Exam_Score"].max()
# print(b["Maxpulse"])
# print(df.describe())                                                                       #ye sab ka mean std etc de ta hai
# print(df[["Maxpulse","Duration"]])                                                         #double column sath mein nikal ne ke liye
# print(df.iloc[0:5])                                                                        #loc iloc same hota hai
# print(df.fillna(0))                                                                        #khali jagha par chije fill karne ke liye
# print(df.columns)
# df.to_csv("xyz.csv")
# print(df.dropna())                                                                         #khali item ke row del kar ta hai
# print(df.drop(columns=["Maxpulse"]))                                                       #man chahi column hata sakte hai
# print(df.rename(columns={"Maxpulse":"New_Maxpulse"}))                                      #column ka name change karne ke liye
# print(df.drop_duplicates())                                                                #duplicate rows will be delete
# print(df.to_string())
# print(pd.options.display.max_rows)
# x=df["Calories"].mean()
# df.fillna({"Calories": x},inplace=True)
# print(df.to_string())
# df['Date'] = pd.to_datetime(df['Date'], format='mixed')
# print(df.to_string())


#-------------------------------------------------------------------------------------

# import pandas as pd
# df=pd.Series("data.csv")
# print(df)

# df=pd.read_csv("data.csv")
# print(df["Maxpulse"]>130)

# df=pd.read_csv("data.csv")
# print(((df["Calories"]>300) & df["Maxpulse"]==130))


