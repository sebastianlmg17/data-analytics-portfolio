# Financial Fraud Detection with SVM

[Open the Python notebook](notebooks/financial_fraud_detection_svm.ipynb) · [Data availability](data/README.md) · [Python project catalogue](../README.md)

## 1. Project title and objective

Train a supervised support vector machine to detect fraudulent transactions. This academic case study extends an earlier exploratory exercise, evaluating performance on a held-out split rather than just on the training data.

## 2. Business problem and ML approach

Each row represents one transaction. The target is `Class` (1 = fraud, 0 = legitimate). Missing fraud can cause losses; false alerts consume analyst time and may inconvenience customers. The model is selected on fraud-class F1. Precision, recall, ROC-AUC and error counts show different aspects of performance.

## 3. Dataset

The course-supplied CSV contains 10,492 rows, including 492 positives, and 30 columns: 28 anonymized features, `Amount` and `Class`. The notebook reports no nulls and retains high-amount outliers. Removing 49 exact duplicates leaves 10,443 rows and 473 positives. Original source, sampling and redistribution rights are not verified; neither the CSV nor the notebook's raw row preview is published.

## 4. Tools and environment

Python, pandas, NumPy, Matplotlib and scikit-learn. The results below were reproduced with Python 3.12.16 and the library versions in [requirements.txt](requirements.txt). The notebook can be opened in Colab or local Jupyter.

## 5. Methodology

1. Inspect schema, distributions, class balance, amount outliers and duplicates. The initial descriptive statistics are not used to fit preprocessing or choose hyperparameters.
2. Remove exact duplicates before a stratified 80/20 split (seed 42). Keep the 2,089-row test split, including 95 frauds, out of training and model selection.
3. Fit standardization and a class-weighted RBF SVM together in a scikit-learn pipeline, so scaling is fit within each training fold only.
4. Tune nine C/gamma combinations using five-fold stratified cross-validation on training data and select by F1. Refit the winner (C = 10, gamma = scale); evaluate on test at the default decision threshold.
5. For reference, compare with a rule that labels all test transactions legitimate, assigning an equal score to every row.

## 6. Results

Reproduced from the authorized course CSV; the baseline is calculated separately on the same held-out split.

| Test metric | All-legitimate baseline | RBF SVM |
| --- | ---: | ---: |
| ROC-AUC | 0.5000 | 0.9529 |
| Precision, fraud class | 0.0000* | 0.8022 |
| Recall, fraud class | 0.0000 | 0.7684 |
| F1, fraud class | 0.0000 | 0.7849 |
| True negatives / false positives | 1,994 / 0 | 1,976 / 18 |
| False negatives / true positives | 95 / 0 | 22 / 73 |

*Precision is set to zero for the baseline because it generates no alerts. Mean cross-validation F1 on training was 0.8654, not a held-out test result.

## 7. Interpretation and limitations

The SVM detected 73 of 95 test frauds and raised 18 false alarms. Test F1 fell below cross-validation F1. These estimates come from one random split of one dataset, not a new time period or institution. The data has no timestamps or customer identifiers to check temporal or entity separation. Real use would require time-based and external validation, assessment of error costs and review capacity, and monitoring for drift. Decision scores are not calibrated fraud probabilities.

## 8. How to reproduce

1. Obtain the original input from the authorized course source. Use the filename `fraud (1).csv`.
2. In [the notebook](notebooks/financial_fraud_detection_svm.ipynb), upload the CSV to the Colab session or place it in the local working directory (typically alongside the notebook). For a local Python 3.12 environment, run `python -m pip install -r requirements.txt` from the project directory and open the notebook in Jupyter.
3. Run all cells in order. Compare the printed matrix and metrics with the table. The trivial baseline can be reproduced by replacing predictions and scores with a vector of zeroes on `y_test` in the same metrics.

## 9. Project status

**Exploratory complete.** The notebook was re-executed in Python and reproduced the saved results. No claim is made about external validation or production readiness.
