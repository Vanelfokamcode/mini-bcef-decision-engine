import duckdb

con = duckdb.connect()
for t in ["account", "client", "disp"]:
    con.execute(f"CREATE VIEW {t} AS SELECT * FROM read_csv_auto('data/berka/{t}.asc', delim=';')")

for t in ["account", "client", "disp"]:
    print("==", t, "==", con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0], "lignes")
    print(con.execute(f"DESCRIBE {t}").fetchdf()[["column_name", "column_type"]])

print("== Types de liens client-compte ==")
print(con.execute("SELECT type, COUNT(*) FROM disp GROUP BY 1").fetchall())

print("== Nombre de personnes par compte ==")
print(con.execute("""SELECT n, COUNT(*) FROM (SELECT account_id, COUNT(*) AS n FROM disp GROUP BY 1)
                     GROUP BY 1 ORDER BY 1""").fetchall())

print("== Nombre de comptes par personne ==")
print(con.execute("""SELECT n, COUNT(*) FROM (SELECT client_id, COUNT(*) AS n FROM disp GROUP BY 1)
                     GROUP BY 1 ORDER BY 1""").fetchall())
