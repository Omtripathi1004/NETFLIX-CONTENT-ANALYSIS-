# netflix database of movie and tv shows

import pandas as pd
import matplotlib.pyplot as plt

# read the csv file into a pandas dataframe

df = pd.read_csv('netflixData.csv')

# display the first 5 rows of the dataframe

print(df.head())

# clean data

df =df.dropna(subset=['Production Country','Release Date','Rating','Duration','Content Type'])

# no. of movies and tv shows count

content_counts = df['Content Type'].value_counts()

plt.figure(figsize=(6,4))

plt.bar(content_counts.index,content_counts.values,color =['yellow','blue'])

plt.title('no. of movie and tv shows')

plt.xlabel('content type')
plt.ylabel('count of content')
plt.tight_layout()
plt.savefig('content_counts.png', dpi=300, bbox_inches = 'tight')
plt.show()

# distribution of ratings

ratings = df['Rating'].value_counts()
plt.figure(figsize=(8,6))
plt.pie(ratings.values, labels = ratings.index, autopct='%1.1f%%',startangle = 90)
plt.title('Distribution of ratings on Netflix')
plt.tight_layout()
plt.savefig('ratings_distribution.png', dpi=300, bbox_inches = 'tight')
plt.show()

# distribution of duration of movies

movie_df =df[df['Content Type']== 'Movie'].copy()
movie_df['Duration_int'] = movie_df['Duration'].str.replace('min','').astype(int)
plt.figure(figsize=(8,6))
plt.hist(movie_df['Duration_int'], bins = 30 , color ='orange', edgecolor ='blue')
plt.title('Distribution of duration of movies on Netflix')
plt.xlabel('Duration in minutes')
plt.ylabel('number of movies')
plt.tight_layout()
plt.savefig('duration_distribution.png',dpi = 300, bbox_inches = 'tight')
plt.show()

# realese year vs no. of content

release_year_counts = df['Release Date'].value_counts().sort_index()
plt.figure(figsize=(10,6))
plt.scatter(release_year_counts.index, release_year_counts.values, color ='pink', marker ='o')
plt.title('Release year vs no of content on Netflix')
plt.xlabel('Release Year')
plt.ylabel(' number of content')
plt.tight_layout()
plt.savefig('release_year_vs_content.png', dpi = 300 , bbox_inches = 'tight')
plt.show()

# top 10 production countries 

country_counts = df['Production Country'].value_counts().head(10)
plt.figure(figsize= (10,6))
plt.barh(country_counts.index,country_counts.values, color = 'cyan')
plt.title(' top 10 production countries ')
plt.xlabel('number of content')
plt.ylabel('countries')
plt.tight_layout()
plt.savefig('top_countries.png', dpi = 300 ,bbox_inches ='tight')
plt.show()

content_by_year = df.groupby('Release Date')['Content Type'].value_counts().unstack().fillna(0)
fig , ax = plt.subplots(1,2,figsize=(12,6))

ax[0].plot(content_by_year.index, content_by_year['Movie'], label = 'Movie', marker = 'o')
ax[0].set_title('Movies by year')
ax[0].set_xlabel('release year')
ax[0].set_ylabel('number of content')

ax[1].bar(content_by_year.index, content_by_year['TV Show'], label = 'TV Show', 
color = 'orange')
ax[1].set_title('TV Shows by year')
ax[1].set_xlabel('release year')
ax[1].set_ylabel('number of content')
plt.tight_layout()
plt.savefig('content_by_year.png', dpi = 300 , bbox_inches = 'tight')
plt.show()
