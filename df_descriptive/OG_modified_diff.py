## This script provides the original and the anonumized dataset side by side, to be aware of the differences. 
##This may be important depending on the analysis chosen 

#%pip install pandas
import pandas as pd

url = "https://zenodo.org/records/14203180/files/movie_reviews.csv?download=1" #public available dataset 
OG_movie_reviews_df = pd.read_csv(url)

df = pd.read_csv("gitnlp/data/df.csv") # anonymized dataset 

print(f"There is {OG_movie_reviews_df["reviewer_name"].nunique()} unique reviewers in the orginal dataframe, reviewing {OG_movie_reviews_df["movie_name"].nunique()} unique movies, and {OG_movie_reviews_df["review_text"].nunique()} unique reviews")
print(f"The anonumous dataset with gendered reviewers contains {df["reviewer_id"].nunique()} unique reviewers, reviewing {df["movie_name"].nunique()} unique movies, and {df["review_text"].nunique()} unique reviews")








