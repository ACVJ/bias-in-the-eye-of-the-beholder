# Bias in the Eye of the Beholder 

This repository has been created as the product for the exam in the course "Natural Language Processing" in the master of Cognitive Science, autumn semester 2026. 

## Setup 
The analysis is run on Python 3.12.3. 

## How to use + re-create environment 

In terminal: 
1. Clone the git repo "https://github.com/ACVJ/bias-in-the-eye-of-the-beholder.git" locally into a folder of users choice:
 ```clone https://github.com/ACVJ/bias-in-the-eye-of-the-beholder.git```

2. Activate environment:
    ```source setup.sh``` 
Environment contains a requirement file and a bash script.

Code has been build in uCloud. If setup is bugging, one may attempt the following to troubleshhot:

In terminal: 
a. Attach environment: ```python3 -m ipykernel install --user --name=.venv``` 
b. Install requirements: ```pip install -r requirements.txt```
c. Source environment: ```source .venv/bin/activate ```
One may refresh the page to see the kernel appear. 

3. Open nobebooks and follow numerical indices.


## Data 
In the data folder, you'll find the dataset used by Jad Doughman, Wael Khreich (2025), downloaded via the url https://zenodo.org/records/14203180. 

The data folder also contained an anonymized version of the data, where reviewer gender has been added, and reviewer names replaced with integer IDs. This is to protect privacy concerns. Concerns that are particularly relevant in a dataset, where there is a risk of incorrectly mapping harmful sentiment labels onto users. 

The anonymous dataset was created by filtering emails, organisations and abbriviations from the original dataset with a regular expression. Then, using [genderize.io](https://genderize.io/) and manual annotation, gender was added for each unique review name. Sanity check was conducted through visual assessment. Each reviewer name was randomly assigned an integer, in the column "reviewer_id". Finally, the reviewer name column was dropped from the dataset. 

## Analysis 
This analysis completes classification of moview review datasets, as flagged with sexist content or not. 
Notebook 1-2: completes descriptive statistics on the dataset with movie reivew. 
Notebook 3-4: Fine-tuning distilled roBERTa model
Notebook 5: Splitting reviews into sentences and tokenize input data
Notebook 6: Assign probabilities for sentences based on logits from fine tuned model
Notebook 7: Descriptive and statistical analysis of probability output. 