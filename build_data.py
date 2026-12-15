# 사용법: python build_data.py 주차실적.xlsx 관리.xlsx   → data.js 생성
import sys, re, json, pandas as pd
wk, mg = sys.argv[1], sys.argv[2]
cfg = dict(pd.read_excel(mg, '설정', dtype=str).values.tolist())
N = int(cfg['주차번호'])
df = pd.read_excel(wk)
num = lambda c: pd.to_numeric(df[c], errors='coerce').fillna(0).astype(int)
nov = pd.read_excel(mg, '11월실적', dtype={'설계사조직코드': str}).set_index('설계사조직코드')
people, miss = [], 0
code = df.iloc[:, 5].astype(str)
w = num(f'실적_{N}주차'); pw = num(f'상품_{N}주차')
mo = sum(num(f'실적_{i}주차') for i in range(1, N + 1)); pm = sum(num(f'상품_{i}주차') for i in range(1, N + 1))
for i in range(len(df)):
    k = code[i]; has = k in nov.index; miss += not has
    people.append(dict(m=df.iloc[i, 17], n=df.iloc[i, 6], b=df.iloc[i, 8], c=df.iloc[i, 10],
        w=int(w[i]), mo=int(mo[i]), pw=int(pw[i]), pm=int(pm[i]),
        n11=int(nov.loc[k].iloc[1]) if has else 0, p11=int(nov.loc[k].iloc[2]) if has else 0))
plans = {}
for _, r in pd.read_excel(mg, '시상안').iterrows():
    if pd.isna(r.iloc[0]): continue
    pl = plans.setdefault(r.iloc[0], dict(img='', items=[]))
    if isinstance(r.iloc[11], str) and r.iloc[11].strip(): pl['img'] = r.iloc[11].strip()
    tiers = {int(re.sub(r'\D', '', c)): float(r[c]) for c in df_cols} if False else {}
    for c in ['10만', '20만', '30만', '40만', '50만']:
        if not pd.isna(r[c]): tiers[int(c[:-1])] = float(r[c])
    pl['items'].append(dict(name=r.iloc[1], type=r.iloc[2], basis=r.iloc[3],
        req=r.iloc[4] if isinstance(r.iloc[4], str) else '', pct=0 if pd.isna(r.iloc[5]) else float(r.iloc[5]), tiers=tiers))
D = dict(week=cfg['주차'], target=float(cfg['목표(만원)']), basis=cfg['달성기준'], issue=cfg['영업이슈'], people=people, plans=plans)
open('data.js', 'w', encoding='utf-8').write('window.DATA = ' + json.dumps(D, ensure_ascii=False) + ';\n')
print(len(people), '명 /', miss, '명은 11월 실적 없음(0 처리) / 시상안 회사', list(plans))
