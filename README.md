
# Industrial Analytics & Predictive Maintenance

I built this project to explore how data analytics and machine learning can be used to understand equipment failures in manufacturing. I also wanted to gain hands on experience with Excel, SQL, and Power BI alongside my background in Python and statistics.

## Dataset

I used the AI4I 2020 Predictive Maintenance Dataset from the UCI Machine Learning Repository. It contains 10,000 simulated industrial observations, including temperature, rotational speed, torque, tool wear, and equipment failure records.

**Source:** S. Matzka (2020), [AI4I 2020 Predictive Maintenance Dataset](https://doi.org/10.24432/C5HS5C), UCI Machine Learning Repository.

**License:** CC BY 4.0

## Data Analysis

I started by exploring and validating the data in Excel, using formulas, PivotTables, and charts to compare failure rates across different operating conditions. I then imported the data into a SQLite database and used SQL to verify my findings and perform additional analysis.

Some interesting findings:

- 339 out of 10,000 observations experienced equipment failure.
- Failure rates were 6.4 times higher at 200–249 minutes of tool wear compared to below 200 minutes.
- Failed observations had approximately 26.6% higher average torque.
- Low-category products had the highest overall failure rate.

## Power BI Dashboard

I created an interactive dashboard to visualize equipment reliability and compare failure rates across product types and tool wear intervals.

![Power BI Dashboard](results/dashboard.png)

## Predictive Modeling

Using Python and scikit-learn, I trained logistic regression and random forest models to classify equipment failures. I used an 80/20 stratified train-test split and compared both models against a baseline classifier.

| Model | Accuracy | Precision | Recall | F1 Score |
|---|---:|---:|---:|---:|
| Baseline | 96.60% | 0.00% | 0.00% | 0.0000 |
| Logistic Regression | 82.45% | 14.18% | 82.35% | 0.2419 |
| Random Forest | 97.95% | 72.13% | 64.71% | 0.6822 |

![Model Comparison](results/model_comparison.png)

The random forest achieved the highest F1 score. However, logistic regression identified more actual failures while producing significantly more false positives. This highlighted the importance of considering precision and recall rather than accuracy alone.

## Tools Used

Excel, SQL, SQLite, Power BI, Python, Pandas, scikit-learn, and Matplotlib.

## Running the Project

```bash
pip install -r requirements.txt
python database.py
python run_queries.py
python predictive_model.py
```

The dataset is simulated, so the results should not be treated as validated predictions of real-world equipment failures.

## Author

Aaron Schmid  
Carnegie Mellon University  
Statistics & Machine Learning
