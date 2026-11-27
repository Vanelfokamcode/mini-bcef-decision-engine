import duckdb
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
con = duckdb.connect()

df = con.execute("""
SELECT row_number() OVER () AS rn, age, "default" AS default_credit,
       contact AS contact_channel, campaign, previous, pdays, poutcome
FROM read_csv_auto('data/bank-full.csv', delim=';')
""").fetchdf()
n = len(df)

df["client_id"] = ["CLI_%06d" % i for i in df["rn"]]

def optin(taux, part_vide=0.03):
    s = pd.Series(rng.random(n) < taux, dtype="boolean")
    s[rng.random(n) < part_vide] = pd.NA
    return s

df["optin_email"] = optin(0.70)
df["optin_push"] = optin(0.45)
df["optin_sms"] = optin(0.30)

df["kyc_status"] = rng.choice(["VALID", "EXPIRED", "UNKNOWN"], size=n, p=[0.93, 0.05, 0.02])

ref = pd.Timestamp("2026-12-01")
jours = df["pdays"].where(df["pdays"] >= 0)
df["last_contact_date"] = ref - pd.to_timedelta(jours, unit="D")

con.register("enrichi", df)
con.execute("""
COPY (
  SELECT client_id, age, default_credit, contact_channel, campaign, previous, pdays, poutcome,
         optin_email, optin_push, optin_sms, kyc_status,
         CAST(last_contact_date AS DATE) AS last_contact_date
  FROM enrichi
) TO 'data/clients_enrichis.csv' (HEADER, DELIMITER ',')
""")

print("Lignes ecrites :", n)
print(con.execute("SELECT kyc_status, COUNT(*) FROM enrichi GROUP BY 1 ORDER BY 2 DESC").fetchall())
print("optin_email vrai / faux / vide :",
      int((df.optin_email == True).sum()), int((df.optin_email == False).sum()), int(df.optin_email.isna().sum()))
