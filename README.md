# Project Title

## Setup 
The analysis is run on Python 3.12.3. 

## How to use + re-create environment 
1. Clone the git repo "https://github.com/ACVJ/bias-in-the-eye-of-the-beholder" locally into a folder of users choice. 
2. source setup.sh 

## Data 
In the data folder, you'll find the dataset used by Jad Doughman, Wael Khreich (2025), downloaded via the url https://zenodo.org/records/14203180. 

The data folder also contained an anonymized version of the data, where reviewer gender has been added, and reviewer names replaced with integer IDs. This is to protect privacy concerns. Concerns that are particularly relevant in a dataset, where there is a risk of incorrectly mapping harmful sentiment labels onto users. 

The anonymous dataset was created by filtering emails, organisations and abbriviations from the original dataset with a regular expression. Then, using [genderize.io](https://genderize.io/) and manual annotation, gender was added for each unique review name. Each reviewer name was randomly assigned an integer, in the column "reviewer_id". Finally, the reviewer name column was dropped from the dataset. 