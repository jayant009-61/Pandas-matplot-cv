import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("Kaggle/kaggle-croco.csv")
# print(df)

# print(df.head())
# print(df.shape)
# print(df.dtypes)
# print(df.info)
# print(df.isnull().sum())                       #khali value wali jagha ko find karne ke liye
# print(df.describe())
# print(df[df['Observed Length (m)'] > 4])
# print(df[df['Country/Region'] == "India"])
# print(df[df['Conservation Status'] == "Critically Endangered"])
# print(df[['Common Name', 'Scientific Name', 'Country/Region']])
# print(df[(df["Sex"]=="Female")&(df["Age Class"]=="Adult")])
# print(df["Country/Region"].value_counts())
# print(df.groupby('Habitat Type')['Observed Length (m)'].mean())
# print(df.groupby('Family')['Observed Weight (kg)'].max())
# print(df.groupby('Country/Region')['Scientific Name'].nunique())
# print(df.groupby('Sex')[['Observed Length (m)', 'Observed Weight (kg)']].mean())
# print(df.sort_values('Observed Length (m)', ascending=False))
# print(df.sort_values(['Country/Region', 'Observed Weight (kg)']))
# print(df.nlargest(5, 'Observed Weight (kg)'))
# print(df[(df['Observed Length (m)'] > 5) & (df['Observed Weight (kg)'] < 400)])
# print(df[df['Observer Name'].str.startswith("Dr.", na=False)])
# print(df[df['Notes'].str.contains("injury", case=False, na=False)])
# print(df[pd.to_datetime(df['Date of Observation']) > "2020-01-01"])
# print(df.groupby('Scientific Name')['Country/Region'].nunique().loc[lambda x: x > 1])
# print(df['Observed Length (m)'].agg(['mean', 'median', 'std']))
# def size_category(x):
#     if x < 2:
#         return "Small"
#     elif x <= 4:
#         return "Medium"
#     else:
#         return "Large"

# df['Size Category'] = df['Observed Length (m)'].apply(size_category)
# print(df['Size Category'].value_counts())
# print(df[['Observed Length (m)', 'Observed Weight (kg)']].corr())
# print(df.groupby('Age Class')['Observed Weight (kg)'].mean().idxmax())
# print(df.groupby('Conservation Status')['Observed Length (m)'].mean())

# Histogram of Length
# plt.figure(figsize=(6,4))
# df['Observed Length (m)'].hist(bins=20, color='skyblue', edgecolor='black')
# plt.title("Histogram of Observed Length (m)")
# plt.xlabel("Length (m)")
# plt.ylabel("Count")
# plt.savefig("hist_observed_length.png")
# plt.close()

# # Bar chart by Habitat
# plt.figure(figsize=(6,4))
# df['Habitat Type'].value_counts().plot(kind='bar', color='green', edgecolor='black')
# plt.title("Observations per Habitat Type")
# plt.xlabel("Habitat Type")
# plt.ylabel("Count")
# plt.savefig("bar_habitat_type.png")
# plt.close()

# print("✅ Plots saved as 'hist_observed_length.png' and 'bar_habitat_type.png'")