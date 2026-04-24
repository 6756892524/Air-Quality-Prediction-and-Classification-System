from data_preprocessing import DataPreprocessor
import matplotlib.pyplot as plt
import seaborn as sns
pre=DataPreprocessor("final_dataset.csv")
pre.load_dataset()
print(pre.df) # 1461,12 cols
# print(pre.shape())
# print(pre.df.head())
# print(pre.df.info())
# print(pre.df.isnull().sum())  # no missing values present here
# pre.df = pre.df.drop(['Date', 'Month', 'Year', 'Holidays_Count','Days'], axis=1, errors='ignore')
# print(pre.df.head())
# print(pre.df.isnull().sum().sum())
# plt.scatter(pre.df["CO"], pre.df["AQI"])
# plt.title("PM2.5 vs AQI")
# plt.xlabel("PM2.5")
# plt.ylabel("AQI")
# plt.show()

# Exploratory Data Analysis starts from here
#  sirff countpllot hi bta rha hai konsi values kitni hai yha pr
# sns.countplot(x='NO2', data=pre.df, order=pre.df['NO2'].value_counts().index)
# plt.xlabel("AQI Category")
# plt.ylabel("Count")
# plt.title("Distribution of AQI Categories")
# plt.show()


# pie plot
# counts = pre.df['PM2.5'].value_counts()

# plt.pie(counts, labels=counts.index, autopct='%1.1f%%')
# plt.title("Year Distribution")
# plt.show()

# sns.histplot(pre.df['CO'], bins=20,kde=True)  kam hoti jaa rhi hai jaise qty badh rhi hai
# plt.xlabel("NO2 values")
# plt.ylabel("Frequency")
# plt.title("Distribution of NO2")
# plt.show()

#   kuch values mai gadbad hai aage bhag rhi hai
# 
#  bivariate data
# sns.scatterplot(x=pre.df['NO2'], y=pre.df['AQI'])

# plt.title("NO2 vs AQI")
# print(pre.df.corr())   #corr bta rha hai + mean acha hai -ve  kharab and No2 kam relate kr rha  hai toh dusra features lena padega
# plt.show()
