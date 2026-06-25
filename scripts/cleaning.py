# %%
import pandas as pd
import os

os.makedirs("data/cleaned", exist_ok=True)

# %%
# aduzna 
df = pd.read_csv("data/raw/adzuna_jobs_raw.csv")
print("ADZUNA RAW")
print(df.shape)
print(df.head())

# %%
print(df.isnull().sum())

# %%
# Remove duplicates
df = df.drop_duplicates()

# standardize text
df["country"] = df["country"].str.strip().str.lower()
df["title"] = df["title"].str.strip()
df["company"] = df["company"].str.strip()

# %%
# fix salary columns
df["salary_min"] = pd.to_numeric(df["salary_min"], errors="coerce")
df["salary_max"] = pd.to_numeric(df["salary_max"], errors="coerce")
df["salary_min"] = df.groupby("country")["salary_min"].transform(lambda x: x.fillna(x.median()))
df["salary_max"] = df.groupby("country")["salary_max"].transform(lambda x: x.fillna(x.median()))

# %%
df["created"] = pd.to_datetime(df["created"], errors="coerce")

# %%
df = df.dropna(subset=["title", "description"])

# %%
# need/filter germany and Netherlands only
df = df[df["country"].isin(["germany", "netherlands"])]
print(f"After cleaning: {df.shape}")
df.to_csv("data/cleaned/adzuna_cleaned.csv", index=False)
print("✓ adzuna_cleaned.csv saved")

# %%
#  EUROSTAT 
df_euro = pd.read_csv("data/raw/eurostat.csv")
print("\nEUROSTAT RAW")
print(df_euro.shape)
print(df_euro.head())

# %%
print(df_euro.isnull().sum())

# %%
# Standardize column names
df_euro.columns = df_euro.columns.str.strip().str.lower().str.replace(" ", "_")
df_euro = df_euro.ffill()
print(f"After cleaning: {df_euro.shape}")
df_euro.to_csv("data/cleaned/eurostat_cleaned.csv", index=False)
print("✓ eurostat_cleaned.csv saved")

# %%
#ESCO JOBS 
df_occ = pd.read_csv("data/raw/occupations_en.csv")
print("\nESCO OCCUPATIONS RAW")
print(df_occ.shape)
print(df_occ.columns.tolist())

# %%
keep_cols = [col for col in df_occ.columns if any(
    x in col.lower() for x in ["label", "title", "description", "uri", "preferred"]
)]
df_occ = df_occ[keep_cols].drop_duplicates().dropna(subset=[keep_cols[0]])
print(f"After cleaning: {df_occ.shape}")
df_occ.to_csv("data/cleaned/occupations_cleaned.csv", index=False)
print(" occupations_cleaned.csv saved")

# %%
# ── ESCO SKILLS ─────────────────────────────────────────────
df_skills = pd.read_csv("data/raw/skills_en.csv")
print("\nESCO SKILLS RAW")
print(df_skills.shape)
print(df_skills.columns.tolist())

# %%
keep_cols_s = [col for col in df_skills.columns if any(
    x in col.lower() for x in ["label", "title", "description", "uri", "type", "preferred"]
)]
df_skills = df_skills[keep_cols_s].drop_duplicates().dropna(subset=[keep_cols_s[0]])
print(f"After cleaning: {df_skills.shape}")
df_skills.to_csv("data/cleaned/skills_cleaned.csv", index=False)
print("✓ skills_cleaned.csv saved")

# %%
print("\n all datasets cleand and saved to data/cleaned/")