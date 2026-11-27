import duckdb

con = duckdb.connect()
con.execute("CREATE VIEW c AS SELECT * FROM read_csv_auto('data/clients_enrichis.csv')")

r = con.execute("""
SELECT
  COUNT(*) AS total,
  COUNT(*) FILTER (WHERE age >= 18) AS apres_age,
  COUNT(*) FILTER (WHERE age >= 18 AND default_credit = false) AS apres_risque,
  COUNT(*) FILTER (WHERE age >= 18 AND default_credit = false
                   AND kyc_status = 'VALID') AS apres_kyc,
  COUNT(*) FILTER (WHERE age >= 18 AND default_credit = false
                   AND kyc_status = 'VALID'
                   AND (COALESCE(optin_email, false) OR COALESCE(optin_push, false)
                        OR COALESCE(optin_sms, false))) AS apres_consentement,
  COUNT(*) FILTER (WHERE age >= 18 AND default_credit = false
                   AND kyc_status = 'VALID'
                   AND (COALESCE(optin_email, false) OR COALESCE(optin_push, false)
                        OR COALESCE(optin_sms, false))
                   AND campaign <= 2) AS apres_pression
FROM c
""").fetchone()

noms = ["Total", "Age >= 18", "Pas en defaut", "KYC valide", "Au moins un consentement", "Pression <= 2 contacts"]
for nom, v in zip(noms, r):
    print(f"{nom:28s} {v:>7d}  ({v / r[0] * 100:5.1f} %)")
