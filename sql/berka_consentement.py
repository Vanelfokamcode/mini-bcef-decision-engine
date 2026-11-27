import duckdb

con = duckdb.connect()
con.execute("CREATE VIEW disp AS SELECT * FROM read_csv_auto('data/berka/disp.asc', delim=';')")

con.execute("SELECT setseed(0.42)")
con.execute("""
CREATE TABLE holders AS
SELECT account_id, client_id, type, (random() < 0.70) AS optin_email FROM disp
""")

r = con.execute("""
SELECT
  COUNT(*) AS comptes_a_2,
  COUNT(*) FILTER (WHERE tous) AS les_2_d_accord,
  COUNT(*) FILTER (WHERE NOT au_moins_un) AS les_2_refusent,
  COUNT(*) FILTER (WHERE au_moins_un AND NOT tous) AS desaccord,
  COUNT(*) FILTER (WHERE tous) AS regle_tous,
  COUNT(*) FILTER (WHERE au_moins_un) AS regle_un_seul,
  COUNT(*) FILTER (WHERE proprio) AS regle_titulaire
FROM (
  SELECT account_id,
         bool_and(optin_email) AS tous,
         bool_or(optin_email) AS au_moins_un,
         bool_or(optin_email) FILTER (WHERE type = 'OWNER') AS proprio
  FROM holders GROUP BY account_id HAVING COUNT(*) >= 2
)
""").fetchone()

noms = ["Comptes a 2 personnes", "Les 2 d'accord", "Les 2 refusent", "Desaccord",
        "Contactables si TOUS doivent consentir", "Contactables si UN SEUL suffit",
        "Contactables si le TITULAIRE decide"]
for nom, v in zip(noms, r):
    print(f"{nom:42s} {v:>5d}")
