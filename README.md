# Loan Default Risk Prediction

Project 1

This project predicts if a loan applicant is likely to default on a loan. The model gives a chance of default and a loan officer can use it to decide who to review. The model does not approve or reject loans by itself.

## Files

- `loan_default_analysis.ipynb` - data checks, charts, model and evaluation
- `app.py` - Streamlit app
- `model/loan_pipeline.joblib` - saved pipeline (cleaning steps and model)
- `data/CSE bank data project 1 (1).csv` - dataset
- `report/loan_default_bi_report.pdf` - two page report
- `requirements.txt` - libraries
- `README.md` - this file

## Data

- Source: the dataset link in the assignment brief: https://drive.google.com/file/d/1ep8_8R8p24rTFTYLBlkatyJqFsD8gRUg/view?usp=sharing
- Target: `Risk_Flag` (0 = no default, 1 = default)
- Size: 252,000 rows and 13 columns
- Default rate: 12.3%
- Licence: the assignment brief says the dataset is approved for this project. No separate licence file was provided.
- Collection date: not given in the file

## Libraries

The notebook was run with Python 3.14. The libraries and versions are in `requirements.txt`.

## Setup

```bash
pip install -r requirements.txt
```

## Run the notebook

Open `loan_default_analysis.ipynb` and run all the cells.

## Run the app

```bash
streamlit run app.py
```

## Model results

- Accuracy: 0.574
- Precision: 0.165
- Recall: 0.605
- F1: 0.259
- ROC-AUC: 0.625

The model is Logistic Regression with `class_weight="balanced"`. It was trained on 80% of the data and tested on 20%. The saved file contains the full pipeline, so the app uses the same preprocessing as the notebook.

## Deployment

Streamlit Community Cloud URL: (add link after deploying)

To deploy, push this folder to GitHub and select `app.py` on Streamlit Community Cloud.

## Demo

Example 1: Income 2,000,000; Age 25; Experience 1; single; rented; no car; Software_Developer; Rewa; Madhya_Pradesh; job years 1; house years 10.

Example 2: Income 8,000,000; Age 50; Experience 20; married; owned; car yes; Software_Developer; Rewa; Madhya_Pradesh; job years 10; house years 14.

Enter the values in the form and click "Check risk". The app shows the chance of default and a high or low risk label.

## Limitations

- The model is weak (ROC-AUC 0.625) and the data is imbalanced.
- The results are from one train/test split.
- The collection date is not known, so the model may not work well on current customers.
- Fairness was not tested.
- This is a prototype and not a production credit scoring system.
