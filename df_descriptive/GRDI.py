#### In this script, GRDI is added as a column to the anonymised dataset.
#### Any NA's in primary prodcution results in an GRDI=NA

df = pd.read_csv("dataset_nlp/df.csv")

#cols = ["first_actor_gender", "first_director_gender", "first_writer_gender"]

for col in cols:
    df[f"{col}_numerical"] = df[col].map({"female": 1, "male": 0})

    
num_cols = ["first_actor_gender_numerical",
            "first_director_gender_numerical",
            "first_writer_gender_numerical"]

df_NaN = df[df[num_cols].isna().any(axis=1)]
print(df_NaN)