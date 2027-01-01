# Student Success Analytics

A practice notebook that cleans a student dataset, charts it, and trains a random forest to predict who graduates.

**The data is generated, not real.** The first cells of the notebook create 1,000 random students. No real student records are used, and the names are picked at random from two short lists.

![Top five feature importances from the random forest](key_insight_chart.jpg)

## What the Result Means

The notebook also decides who graduates, using this formula:

`score = (gpa / 4) * 0.6 + (attendance_rate / 100) * 0.4`, and a student graduates when the score is above 0.65.

So GPA and attendance come out on top because the formula uses them. The model found the rule that made the data. This says nothing about what helps real students graduate.

What the project does show is the workflow: dropping the name columns, filling 45 missing GPA values with the median of each major, plotting, splitting train and test, and reading feature importances. The model is right for 97.5% of the 200 test students, and it catches 43 of the 46 who do not graduate. That is expected when the answer comes from a formula. Most students graduate, so always guessing "yes" would already be right for 77% of the same 200, and it would catch none of the 46.

## How to Run

Made with Python 3.12.

```bash
git clone https://github.com/Dawngend/Student-Success-Analytics.git
cd Student-Success-Analytics
pip install -r requirements.txt
jupyter notebook notebooks/student-success-analytics.ipynb
```

Running the notebook creates the data again with a fixed seed and saves it as `notebooks/student_records.csv`. A copy is in `data/student_records.csv`.

## Files

- `notebooks/student-success-analytics.ipynb`: the whole project, from making the data to the final chart
- `data/student_records.csv`: the generated data
- `key_insight_chart.jpg`: the final chart
