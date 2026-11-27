import duckdb

con = duckdb.connect()
con.execute("CREATE VIEW bank AS SELECT * FROM read_csv_auto('data/bank-full.csv', delim=';')")

print("== Incoherence pdays / poutcome ==")
print(con.execute("SELECT COUNT(*) FROM bank WHERE (pdays = -1) <> (poutcome = 'unknown')").fetchall())

print("== Incoherence pdays / previous ==")
print(con.execute("SELECT COUNT(*) FROM bank WHERE (pdays = -1) <> (previous = 0)").fetchall())

print("== Contacts pendant la campagne (campaign) ==")
print(con.execute("SELECT MIN(campaign), AVG(campaign), MAX(campaign), COUNT(*) FILTER (WHERE campaign >= 3) FROM bank").fetchall())

print("== Age min / max ==")
print(con.execute("SELECT MIN(age), MAX(age) FROM bank").fetchall())

print("== Soldes negatifs ==")
print(con.execute("SELECT COUNT(*) FROM bank WHERE balance < 0").fetchall())

print("== Canaux ==")
print(con.execute("SELECT contact, COUNT(*) FROM bank GROUP BY contact ORDER BY 2 DESC").fetchall())

print("== Clients avec credit en defaut ==")
print(con.execute("SELECT COUNT(*) FROM bank WHERE \"default\" = true").fetchall())
