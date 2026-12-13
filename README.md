# Phishing Website Detection

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/whm-ai/phishing-website-detection/blob/main/Phishing_Detection.ipynb)

A machine learning project that classifies websites as **phishing** or **legitimate** using pre-extracted website features. The notebook cleans the data, compares three classification models, trains a Random Forest classifier, and evaluates it on unseen data.

## Project contents

```
├── Phishing_Detection.ipynb            # cleaning, model comparison, training, evaluation
└── Data/
    ├── Phishing_Websites_Dataset.csv   # dataset used by the notebook
    └── Phishing Websites Features.pdf  # feature reference document
```

## Dataset

[Phishing Websites](https://archive.ics.uci.edu/dataset/327/phishing%20websites) from the UCI Machine Learning Repository (CC BY 4.0).

- 11,055 rows, 30 features, 1 target column.
- The features are pre-extracted from the URL, the page content, and external sources; the dataset does not contain raw URLs.
- Every feature is encoded with three values:

| Value | Meaning |
|---:|---|
| `1` | Legitimate |
| `0` | Suspicious |
| `-1` | Phishing |

  A few features only use `-1` and `1`.

- Target column `Result`: `-1` = phishing, `1` = legitimate.

## Method

1. **Feature selection:** 7 features that depend on external sources (WHOIS, Alexa, PageRank, Google index, PhishTank lists) were removed: `Domain_registeration_length`, `age_of_domain`, `web_traffic`, `Page_Rank`, `Google_Index`, `Links_pointing_to_page`, `Statistical_report`. 23 features remain.
2. **Cleaning:** removed exact duplicate rows and rows with identical features but different labels. This is done before splitting so the same row cannot appear in both the training and test sets (data leakage). 2,935 of the 11,055 rows remain (1,535 legitimate, 1,400 phishing).
3. **Split:** 80% training / 20% test, stratified on `Result`, `random_state=42`.
4. **Model selection:** Logistic Regression, Decision Tree, and Random Forest compared with five-fold stratified cross-validation on the training set only, so the test set is not used to choose the model.
5. **Final model:** Random Forest (300 trees), evaluated once on the test set.

No scaling or encoding is needed: the features are already numeric and ordered, and tree-based models do not depend on feature scale.

## Results

| Model | Mean cross-validation accuracy |
|---|---:|
| Logistic Regression | 92.72% |
| Decision Tree | 94.42% |
| Random Forest | 96.12% |

The Random Forest reached **97.79% accuracy on the test set** (587 websites):

| | Precision | Recall |
|---|---:|---:|
| Phishing | 98.2% | 97.1% |
| Legitimate | 97.4% | 98.4% |

The costliest error is a phishing site classified as legitimate: **8 of 280** phishing sites were missed, and 5 legitimate sites were flagged as phishing.

Training accuracy is 100%, which is typical for a Random Forest. The cross-validation score (96.12%) and the test score are close, so overfitting appears to be mild.

## Run the notebook

**Google Colab:** click the badge at the top and run all cells. The notebook downloads the dataset from this repository automatically.

**Locally:**

1. Clone or download this repository.
2. Install the packages:

   ```bash
   pip install pandas matplotlib seaborn scikit-learn jupyter
   ```

3. Open `Phishing_Detection.ipynb` in Jupyter and run the cells in order from the repository root.

## Limitations

- Removing duplicates and the 7 columns leaves only 2,935 rows, so the test set has 587 websites and each error moves the scores noticeably.
- The model needs the dataset's prepared feature columns; it cannot classify a raw URL directly.
- Producing these features for a live website requires extra tooling, and several of the remaining features (such as `SSLfinal_State` and `DNSRecord`) still depend on external lookups.
- The dataset dates from 2015, and phishing techniques have changed since then.
- The results come from one dataset and one split, so they do not guarantee the same performance on websites seen in the wild.

## Citation

Mohammad, R. & McCluskey, L. (2012). *Phishing Websites* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C51W2X
