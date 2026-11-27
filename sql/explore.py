import duckdb

con = duckdb.connect()
con.execute("CREATE VIEW bank AS SELECT * FROM read_csv_auto('data/bank-full.csv', delim=';')")

print("== Nombre de lignes ==")
print(con.execute("SELECT COUNT(*) FROM bank").fetchall())

print("== Colonnes et types ==")
print(con.execute("DESCRIBE bank").fetchdf())

print("== Valeurs 'unknown' par colonne texte ==")
for col in ["job", "education", "contact", "poutcome"]:
    n = con.execute(f"SELECT COUNT(*) FROM bank WHERE {col} = 'unknown'").fetchone()[0]
    print(col, n)

print("== Doublons exacts ==")
print(con.execute("SELECT (SELECT COUNT(*) FROM bank) - (SELECT COUNT(*) FROM (SELECT DISTINCT * FROM bank))").fetchall())

print("== Jamais contactes avant (pdays = -1) ==")
print(con.execute("SELECT COUNT(*) FROM bank WHERE pdays = -1").fetchall())

print("== Taux de souscription (y) ==")
print(con.execute("SELECT y, COUNT(*) FROM bank GROUP BY y").fetchall())
