# Machine Learning

Predictive projects in Dataiku and Python, with results and evaluation limits.

**Open Python code:** [Fraud detection with SVM](Python/Financial-Fraud-Detection-SVM/notebooks/financial_fraud_detection_svm.ipynb) · [Fraud anomaly detection](Python/Financial-Fraud-Anomaly-Detection/notebooks/financial_fraud_anomaly_detection.ipynb) · [Churn](Python/Customer-Churn-Prediction/notebooks/customer_churn_prediction.ipynb) · [Titanic](Python/Titanic-Survival/titanic_analysis.ipynb) · [Titanic tree experiments](Python/Titanic-Survival/titanic_survival_prediction.ipynb)

## Browse by tool

- [Dataiku](Dataiku/) — current projects, including those with supporting Python.
- [Python](Python/) — Financial Fraud Anomaly Detection, Customer Churn Prediction and Titanic Survival, with notebooks and evaluation limits.

## Project catalogue

| Project | Problem | Distinct contribution | Tools | Status |
| --- | --- | --- | --- | --- |
| [Credit Card Customer Segmentation](Dataiku/Credit-Card-Customer-Segmentation/) | Unsupervised credit-card customer segmentation | K-Means k=3/5/7, scaling, outlier handling, five interpretable financial profiles, empirical cluster centers | Dataiku | k=5 selected; descriptive case study, Dataiku model not exported |
| [Credit Risk Evaluation](Dataiku/Credit-Risk-Evaluation/) | High/low credit-risk classification | Decision Tree, Random Forest and Gradient Boosting comparison; credit-risk error interpretation | Dataiku | Model comparison documented |
| [Bank Term Deposit](Dataiku/Bank-Term-Deposit/) | Campaign-response classification | Leakage prevention, sampling experiments and optimized Random Forest | Dataiku, Python | Final model documented |
| [Fraud Detection](Dataiku/Fraud-Detection/) | Transaction-fraud classification | KNN vs GaussianNB; scaling and threshold comparison | Dataiku, Python | Final comparison documented; dataset/generalization limits apply |
| [Madrid Housing](Dataiku/Madrid-Housing/) | Property-price regression | Data integration, district encoding, ANOVA and multiple OLS | Dataiku | Final comparison pending |
| [Employee Attrition](Dataiku/Employee-Attrition/) | Employee-departure classification | Sampling tradeoffs, cross-validation leakage awareness and Logistic Regression | Dataiku, Python | Final interpretation pending |
| [Boston Housing](Dataiku/Boston-Housing-Regularization/) | Housing-value regression | OLS, Ridge, Lasso and feature reduction | Dataiku | Final model documented |
| [Titanic Survival](Dataiku/Titanic-Survival/) | Passenger-survival classification | Introductory feature engineering and classifier comparison | Dataiku | Further evaluation and final results pending |
| [Titanic Survival · Python](Python/Titanic-Survival/) | Passenger-survival classification | Feature preparation, pipeline baselines and model selection | Python | Exploratory comparison; independent final evaluation pending |
| [Financial Fraud Detection with SVM · Python](Python/Financial-Fraud-Detection-SVM/) | Supervised transaction fraud classification | Leakage-aware scaling, stratified grid search and held-out evaluation against a trivial baseline | Python, scikit-learn | Exploratory complete; saved results reproduced; source CSV not included |
| [Financial Fraud Anomaly Detection · Python](Python/Financial-Fraud-Anomaly-Detection/) | Unsupervised transaction anomaly detection | DBSCAN vs Isolation Forest (P95/P85), confusion matrices and precision–recall trade-off | Python, scikit-learn | Exploratory complete; source CSV not included; no independent holdout |
| [Customer Churn Prediction · Python](Python/Customer-Churn-Prediction/) | Customer-churn classification | Logistic Regression vs Random Forest, oversampling and LR threshold tuning | Python | Reproduced exploratory comparison; independent final evaluation pending |

[Back to portfolio](../README.md)
