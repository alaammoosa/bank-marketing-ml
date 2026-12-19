# Experiment log (including unsuccessful trials)

All CV results: 5-fold stratified CV on the training set unless stated. Seed 42.

| # | Trial | Result | Kept? / decision |
|---|---|---|---|
| 1 | First dataset choice: *Rain in Australia* (weatherAUS) | EDA done; structural missing values (whole stations without instruments), time-based split needed | ❌ Abandoned — too complex to explain for the time available; switched to Bank Marketing |
| 2 | Considered *Telco Customer Churn* | Data is a fictional IBM sample, not a real company | ❌ Rejected — requirement is a real dataset |
| 3 | Considered *bank-additional-full* and *Give Me Some Credit* | Both valid; would require redoing the work | ❌ Not used — bank-full already meets all requirements |
| 4 | Use the provided Kaggle `test.csv` as test set | All 4,521 rows are already in `train.csv` | ❌ Rejected (leakage) — own stratified 80/20 split |
| 5 | Keep `duration` as a feature | Very strong signal (calls with *yes* ≈ 537 s vs 221 s) but known only after the call | ❌ Dropped (target leakage) |
| 6 | Drop rows with `"unknown"` | Would remove 82% of rows (`poutcome`) | ❌ Rejected — kept `"unknown"` as a category |
| 7 | Added feature `contacted_before` from `pdays = -1` | 23% vs 9% subscription rate; 2nd best feature in ANOVA ranking | ✅ Kept |
| 8 | Seven models with default settings, threshold 0.5 | Accuracy ≈ baseline (88%); recall ≈ 0.2; best ROC-AUC Random Forest 0.777 | Baseline comparison |
| 9 | Decision Tree without depth limit | Train ROC-AUC 1.00 vs CV 0.62 | ❌ Overfits — depth must be limited |
| 10 | SVM on the full training set | ≈ 40 s per fit; full CV ≈ 2–4 min | Kept in model comparison; SVM experiments on an 8,000-row stratified sample |
| 11 | Exp 1: KNN and SVM without scaling | `balance` ≈ 100% of the distance; KNN ROC-AUC 0.61, SVM 0.52 (random) | ❌ Unscaled fails — scaling kept |
| 12 | Exp 2: PCA (5–20 components) + Logistic Regression | ROC-AUC 0.65–0.72, F1 ≈ 0 | ❌ PCA worse than feature selection |
| 13 | Exp 2: Feature selection (ANOVA F), 30 features | LR ROC-AUC 0.759 vs 0.763 with all 51 | Similar — all features kept for the final model |
| 14 | KNN from scratch vs scikit-learn (K = 5) | 100% identical predictions and scores; 34–50 s vs ≈ 1 s | ✅ Verified |
| 15 | Exp 3: GridSearchCV (3-fold) on KNN, DT, RF, LR | Best RF CV 0.792; LR 0.763; KNN 0.728; DT 0.714 | RF selected |
| 16 | Exp 3: Decision Tree depth 1–20 | Underfit at 1–3, best at 7 (0.707), overfit beyond 8 | Demonstrates under/overfitting |
| 17 | Exp 4: thresholds 0.05–0.70 on out-of-fold RF scores, cost FN = 5 × FP | Lowest cost and best F1 at 0.20 | ✅ Threshold 0.20 |
| 18 | Threshold 0.10 (cost ratio 10×) | Recall 0.72 but precision 0.26 | Not chosen with the 5× assumption |
| 19 | Final test evaluation (once) | ROC-AUC 0.804, recall 0.56, precision 0.43, F1 0.49 | Final result |
| 20 | Exp 5: 30% missing values | ROC-AUC 0.751, recall 0.46 | ⚠️ Failure case |
| 21 | Exp 5: numeric noise 0.3 × std | Precision 0.32, accuracy 0.80 | ⚠️ Failure case |
| 22 | Exp 5: only never-contacted clients | Recall 0.40, ROC-AUC 0.77 | ⚠️ Weakest subgroup |
