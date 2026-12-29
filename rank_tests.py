import sqlite3, sys
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 15
con = sqlite3.connect(sys.argv[1])
rows = con.execute(
    "SELECT name, dur_ms, bat_mw FROM runs ORDER BY dur_ms DESC LIMIT ?", (limit,)
).fetchall()
print("--- a/slowest\n+++ b/slowest")
for name, dur, bat in rows:
    print(f"+{name} {dur}ms {bat}mW")