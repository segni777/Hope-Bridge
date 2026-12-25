import csv,sqlite3,json
from pathlib import Path
db=sqlite3.connect(':memory:')
def query(sql): return db.execute(sql).fetchall()
for name in ['ledger','budget','claims']:
    with open('data/'+name+'.csv') as f:
        rows=csv.reader(f)
        cols=next(rows)
        db.execute(f"create table {name} ("+",".join(k+" "+("TEXT" if k in ['award','program','id','account'] else "INTEGER") for k in cols)+")")
        db.executemany(f"insert into {name} values ("+','.join('?' for k in cols)+")",rows)
db.executescript(Path('close.sql').read_text())
assert not query('select id from postings group by id having count(*)>1')
for t in ['budget','claims']:
    assert not query(f'select award,period from {t} group by award,period having count(*)>1')
assert not query('select * from monthly where (period<=9 and actual is null) or filed>eligible_cost or paid>filed')
out={}
for name,sql in dict(bridge='select * from bridge order by award',monthly='select * from monthly order by award,period').items():
    c=db.execute(sql)
    out[name]=c.fetchall()
    with open(name+'.csv','w') as f:
        w=csv.writer(f)
        w.writerow([i[0] for i in c.description])
        w.writerows(out[name])
assert sum(r[4] for r in out['bridge'])==query('select sum(amount) from postings')[0][0]
assert sum(r[7]+r[8] for r in out['bridge'])==query('select sum(submitted) from claims')[0][0]
assert all(r[4]==sum(r[5:9]) for r in out['bridge'])
print('Repeated rows removed:',query('select (select count(*) from ledger)-count(*) from postings'))
print(*out['bridge'],sep='\n')
Path('close.json').write_text(json.dumps(out))
