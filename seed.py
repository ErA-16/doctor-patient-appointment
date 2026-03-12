import pandas as pd
from database import engine

df_doc = pd.read_csv("doctors.csv")
df_patient = pd.read_csv("patients.csv")

df_doc.to_sql("doctors", con=engine, if_exists="append", index=False)
df_patient.to_sql("patients", con=engine, if_exists="append", index=False)