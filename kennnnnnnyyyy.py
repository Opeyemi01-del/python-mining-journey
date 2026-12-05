import pandas as pd

scores = pd.DataFrame({
    "name": ["ada","ada","bolu","ken","lee"],
    "scores":[60,65,68,56,62.5]
})

grades = pd.DataFrame({
    "name": ["ada","ada","bolu","mia"],
    "grade": ["B","A1","C","A2"]
})

merged_scores = scores.merge(grades, on="name", how="outer", indicator=True, validate="many_to_many")
print("merged rows:", len(merged_scores))

unmatched = merged_scores[merged_scores["_merge"] != "both"]
print(unmatched)

print("duplicate score names:")
print(scores[scores["name"].duplicated(keep=False)])

print("duplicate grade names:")
print(grades[grades["name"].duplicated(keep=False)])


print(scores["name"].value_counts())

print("Original score total:", scores["scores"].sum())
print("merged score total:", merged_scores["scores"].sum())

ada_total =merged_scores.loc[merged_scores["name"] == "ada", "scores"].sum()
print("ada merged score total:", ada_total)

print(scores.groupby("name").sum())

print(scores.groupby("name")["scores"].mean())

score_summary = scores.groupby("name")["scores"].agg(["mean","count","sum","max"]).sort_values("mean", ascending=False)

passing_means = score_summary[score_summary["mean"]>=60]
print(passing_means)


top_student = score_summary.tail(1)
print(top_student)

passing_means.reset_index().to_csv("passing_means.csv", index=False)

loaded_scores = pd.read_csv("passing_means.csv")
print(loaded_scores.shape)
print(loaded_scores.dtypes)
print(loaded_scores.describe())


print(loaded_scores["mean"].median())


score_range =loaded_scores["mean"].max() - loaded_scores["mean"].min()
print("range:", score_range)

print(loaded_scores["mean"].std())
print(loaded_scores["mean"].var())
print(loaded_scores["mean"].var(ddof=0))
print(loaded_scores["mean"].std(ddof=0))
print(loaded_scores["mean"].quantile(0.25))
print(loaded_scores["mean"].quantile(0.75))
print(loaded_scores["mean"].quantile(0.75) - loaded_scores["mean"].quantile(0.25))
print(loaded_scores["mean"].quantile([0.25,0.5,0.75]))

score_summary = score_summary.loc[["bolu","lee","ada","ken"]]

score_summary["rank"] = score_summary["mean"].rank(ascending=False, method="first")
print(score_summary)

scores["student_mean"] = scores.groupby("name")["scores"].transform("mean")
print(scores)

scores["above_mean_scores"] = scores["scores"] > scores["student_mean"]
print(scores)
