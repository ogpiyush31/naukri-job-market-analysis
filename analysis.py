

import pandas as pd

df = pd.read_csv("naukri_com-job_sample.csv")
print(f"Total postings loaded: {len(df)}\n")



it_mask = (
    df["skills"].str.contains("IT Software", case=False, na=False)
    | df["jobtitle"].str.contains("data|analyst|developer|engineer|python|sql", case=False, na=False)
)
it_df = df[it_mask].copy()
it_df["text"] = (it_df["jobtitle"].fillna("") + " " + it_df["jobdescription"].fillna("")).str.lower()

skill_patterns = {
    "Python": r"\bpython\b",
    "SQL": r"\bsql\b",
    "Java": r"\bjava\b(?!script)",
    "Excel": r"\bexcel\b",
    "Power BI": r"power\s*bi",
    "Tableau": r"\btableau\b",
    "Machine Learning": r"machine learning|\bml\b",
    "AWS": r"\baws\b",
    "Hadoop": r"\bhadoop\b",
    "Spark": r"\bspark\b",
}

print("=== Skill mention frequency across IT/data-relevant postings ===")
print(f"(base: {len(it_df)} postings)\n")
results = {}
for skill, pattern in skill_patterns.items():
    count = it_df["text"].str.contains(pattern, regex=True, na=False).sum()
    results[skill] = count

for skill, count in sorted(results.items(), key=lambda x: -x[1]):
    pct = round(count / len(it_df) * 100, 1)
    print(f"{skill:18s}: {count:5d} postings ({pct}%)")




da_mask = df["jobtitle"].str.contains("data analyst|data scientist|business analyst", case=False, na=False)
da_df = df[da_mask]

da_disclosed = da_df[~da_df["payrate"].str.contains("Not Disclosed", case=False, na=True)]
all_disclosed = df[~df["payrate"].str.contains("Not Disclosed", case=False, na=True)]

print(f"\n=== Salary disclosure rate ===")
print(f"Data/Business Analyst postings: {len(da_df)}")
print(f"  -> with disclosed salary: {len(da_disclosed)} ({round(len(da_disclosed)/len(da_df)*100, 1)}%)")
print(f"All postings: {len(df)}")
print(f"  -> with disclosed salary: {len(all_disclosed)} ({round(len(all_disclosed)/len(df)*100, 1)}%)")



print(f"\n=== Top experience brackets requested for analyst roles ===")
print(da_df["experience"].value_counts().head(10))


print(f"\n=== Top hiring locations (all postings) ===")
loc = df["joblocation_address"].dropna().str.split(",").str[0].str.strip()
print(loc.value_counts().head(10))
