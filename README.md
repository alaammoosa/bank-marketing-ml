# Machine Learning Decision Support System — Bank Term-Deposit Marketing

Decision supported: **which clients should the bank call in its next term-deposit campaign?**
Binary target `y` (subscribed: yes / no). Data Mining & Machine Learning semester project, An-Najah National University.

## Dataset
- Kaggle: `prakharrathi25/banking-dataset-marketing-targets` → file `train.csv` (= UCI `bank-full.csv`)
  https://www.kaggle.com/datasets/prakharrathi25/banking-dataset-marketing-targets
- Original source: UCI Machine Learning Repository, *Bank Marketing* — Moro, Cortez & Rita (2014),
  *A data-driven approach to predict the success of bank telemarketing*, Decision Support Systems.
- 45,211 clients, 16 input features. The provided `test.csv` is **not used** (all its rows are inside `train.csv`).

## Project structure
```
bank_project/
├── data/
│   ├── train.csv, test.csv        original Kaggle files (input)
│   ├── data_dictionary.csv        created by the notebook
│   ├── bank_clean.csv             created by the notebook
│   └── bank_train.csv, bank_test.csv   fixed stratified 80/20 split (seed 42)
├── notebooks/
│   └── Bank_Marketing_Project.ipynb   the whole project, run top to bottom
├── results/                        CSV tables of every experiment (created by the notebook)
├── models/final_model.joblib       final pipeline + threshold (created by the notebook)
├── app/app.py                      Streamlit application
├── experiment_log.md
├── contribution_statement.md
└── requirements.txt
```

## How to reproduce
1. Python 3.11 and the packages: `pip install -r requirements.txt`
2. Put `train.csv` and `test.csv` in `data/`.
3. Open `notebooks/Bank_Marketing_Project.ipynb` → **Restart → Run All** (≈ 15–20 min; SVM and tuning are the slow parts).
   All random steps use `SEED = 42`.
4. Run the application from the project folder:
   ```
   streamlit run app/app.py
   ```

## Notebook sections
1 Setup · 2 Data understanding · 3 Data dictionary · 4 Cleaning · 5 Train/test split · 6 Preprocessing pipeline ·
7 Baseline + 6 models · 8 KNN from scratch · 9 Exp 1 raw vs scaled · 10 Exp 2 feature selection vs PCA ·
11 Exp 3 tuning, under/overfitting · 12 Exp 4 metrics, confusion matrices, threshold · 13 Final test evaluation ·
14 Error analysis · 15 Exp 5 robustness · 16 Score calibration · 17 Save model · 18 Limitations

## Team
Alaa Mousa, Dana Salah — repository: https://github.com/alaammoosa/bank-marketing-ml

## AI-assistance disclosure
We used Claude (an AI assistant) to write the parts of the code we could not write ourselves, because our
Python skills are limited, and to help organise the report. We ran and checked all results and can explain
and modify the code.
