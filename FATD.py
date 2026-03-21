import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("/Users/kushagrarajpurohit/Desktop/Projects/Music/FATD_ALBUM/For_All_The_Dogs.csv")
#df = pd.read_csv("For_All_The_Dogs.csv")

print(df.head())
print(df.shape)
print(df.columns)

plt.figure(figsize=(20, 8))
plt.scatter(df['Song Name'], df['Krish '], color='blue', label='Krishs Rating', s=100, alpha=0.6)
plt.scatter(df['Song Name'], df['Dhanvi'], color='green', label='Dhanvis Rating', s=100, alpha=0.6)
plt.scatter(df['Song Name'], df['Public'], color='red', label='Public Rating', s=100, alpha=0.6)


plt.title("Individual Ratings vs Public Ratings Across Songs")
plt.xlabel("Song Names")
plt.ylabel("Ratings")
plt.grid(True, linestyle=':', alpha=0.6)
plt.xticks(rotation=45, ha = 'right', fontsize=5)
plt.legend()
plt.show()



# numeric index column in your dataframe
df['x_idx'] = np.arange(len(df))

plt.figure(figsize=(20, 8))

# -scatter
#sns.regplot(data=df, x='x_idx', y='Krish ', color='blue', label='Krish', scatter_kws={'s':100})
#sns.regplot(data=df, x='x_idx', y='Dhanvi', color='green', label='Dhanvi', scatter_kws={'s':100})
#sns.regplot(data=df, x='x_idx', y='Public', color='red', label='Public', scatter_kws={'s':100})

sns.lineplot(data=df, x="x_idx", y="Krish ", label="Krish", marker="o")
sns.lineplot(data=df, x="x_idx", y="Dhanvi", label="Dhanvi", marker="o")
sns.lineplot(data=df, x="x_idx", y="Public", label="Public", marker="o")

# Replace numeric ticks back with Song Names
plt.title("Trend Comparison of Ratings Across Songs")
plt.xlabel("Song Names")
plt.ylabel("Ratings")
plt.grid(True, linestyle=':', alpha=0.6)
plt.xticks(ticks=df['x_idx'], labels=df['Song Name'], rotation=45, ha='right',fontsize =5)
plt.legend()
plt.show()


######################################################################
#-Data with flexible regeression line

# Clean column names
df.columns = df.columns.str.strip()

# Create index
df['x_idx'] = np.arange(len(df))

# Create average
df["Average"] = df[["Krish", "Dhanvi", "Public"]].mean(axis=1)

plt.figure(figsize=(20, 8))
# Actual data line
sns.lineplot(data=df, x="x_idx", y="Average", marker="o", label="Average Ratings")

# Smooth LOWESS trend
sns.regplot(
    data=df,
    x="x_idx",
    y="Average",
    lowess=True,
    scatter=False,
    color="black",
    label="Trend"
)

# Set song names BEFORE showing
plt.xticks(ticks=df['x_idx'], labels=df['Song Name'], rotation=45, ha='right', fontsize =5)
plt.title("Average Rating Trend with Smoothed Curve")
plt.xlabel("Song Names")
plt.ylabel("Ratings")
plt.legend()
plt.grid(True, linestyle=':', alpha=0.6)
plt.show()


#### Difference from the public
df["Krish_diff"] = df["Krish"] - df["Public"]
df["Dhanvi_diff"] = df["Dhanvi"] - df["Public"]

print(df["Krish_diff"])
print(df["Dhanvi_diff"])


df['x_idx'] = np.arange(len(df))
plt.figure(figsize=(20, 8))
sns.lineplot(data=df, x="x_idx", y="Krish_diff", label="Krish", marker="o")
sns.lineplot(data=df, x="x_idx", y="Dhanvi_diff", label="Dhanvi", marker="o")
plt.title("Deviation from Public Ratings Across Songs")
plt.xlabel("Song Names")
plt.ylabel("Ratings")
plt.xticks(ticks=df['x_idx'], labels=df['Song Name'], rotation=45, ha='right', fontsize =5)
plt.legend()
plt.show()
