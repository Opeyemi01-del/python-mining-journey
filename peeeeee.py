import pandas as pd


students = pd.read_csv("students.csv")

print(students.isna())
print("missing data counts:", students.isna().sum())

print(students["name"])


print(students[students["score"] >= 60])

clean_score = students.dropna(subset=["score"])
print(clean_score)

print(clean_score.sort_values("score", ascending=True))

print(clean_score[
    (clean_score["score"] > 60) & (clean_score["score"] < 80)
])

print("Rows:", len(clean_score))
print("Mean score:", clean_score["score"].mean())

filled_score = students.copy()
filled_score["score"] = filled_score["score"].fillna(filled_score["score"].mean())
print(filled_score)

# Filling missing scores with the average is a simple demonstration.
# For summaries, it is usually better to use rows that have no missing score.
clean_score = clean_score.copy()
clean_score["status"] = clean_score["score"].apply(
    lambda score: "Pass" if score >= 60 else "Fail"
)

summary_by_status = clean_score.groupby("status")["score"].agg(
    ["count", "min", "max", "mean"]
)

print("\nSummary by status:")
print(summary_by_status)
summary_by_status.to_csv("student_status_summary.csv")

student_details = pd.read_csv("student_details.csv")
merged_students = students.merge(
    student_details,
    on="name",
    how="left",
)

print("\nMerged student data:")
print(merged_students)

class_summary = merged_students.groupby("class")["score"].agg(
    ["count", "mean"]
)
print("\nSummary by class:")
print(class_summary)
class_summary.to_csv("student_class_summary.csv")