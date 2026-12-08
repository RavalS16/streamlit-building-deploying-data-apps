
import numpy as np
import pandas as pd

np.random.seed(42)

n = 150

df = pd.DataFrame({
    "student_id": [f"S{i:03d}" for i in range(1, 151)],

    "batch": np.random.choice(
        ["Morning", "Evening", "Weekend"], n
    ),

    "subject": np.random.choice(
        ["Maths", "Science", "English"], n
    ),

    "marks": np.random.normal(62, 15, n)
        .clip(0, 100).astype(int),

    "attendance_pct": np.random.randint(50, 101, n),

    "fees_paid": np.random.choice(
        ["Yes", "No"], n, p=[0.8, 0.2]
    )
})

df.to_csv("coaching_marks.csv", index=False)

print("Dataset created successfully!")
print(df.head())
print("Dataset shape:", df.shape)
