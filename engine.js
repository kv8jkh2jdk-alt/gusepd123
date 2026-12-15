// 안내문 생성 엔진 (시상안 규칙 → 문구). 수정 불필요
function buildMessage(D, p) {
  const plan = D.plans[p.c];
  if (!plan) return null;
  const tgt = D.target * 10000, wl = (D.week.match(/\d+주차/) || [''])[0];
  const val = { '주차': p.w, '월': p.mo, '주차상품': p.pw, '월상품': p.pm, '11월': p.n11 };
  const pick = (t, v) => { let r = 0, k0 = 0; Object.keys(t).map(Number).sort((a, b) => a - b).forEach(k => { if (v >= k * 10000) { r = t[k]; k0 = k; } }); return [r, k0]; };
  let total = 0; const lines = [];
  plan.items.forEach(it => {
    let amt = 0, label = it.name;
    const S = it.basis === '11월' ? p.n11 : Math.max(val[it.basis] || 0, tgt);
    if (it.req === '11월상품' && p.p11 < tgt) amt = 0;
    else if (it.type === '비율') amt = Math.round(S / 10000 * it.pct / 100);
    else { const [a, k] = pick(it.tiers, S); amt = a; if (it.type === '연속' && k) label += ` (${k}만구간)`; }
    total += amt;
    lines.push(`${label} - ${amt > 0 ? amt + '만' : '대상 아님'}`);
  });
  const base = D.basis === '월' ? p.mo : p.w, gap = Math.max(0, tgt - base), f = n => n.toLocaleString('ko-KR');
  return `♥ ${p.n} 팀장님 ♥\n\n팀장님 ~\n${D.week} 시상안내드리겠습니다~^^\n\n${wl} 달성금액 : ${f(base)}\n${wl} 부족금액 : ${f(gap)}\n\n` +
    (gap > 0 ? `${D.week} ${D.target}만 달성시 !` : `${D.week} ${D.target}만 달성 완료 !`) + `\n\n${lines.join('\n')}\n\n최대 총 시상금 - ${total}만`;
}
if (typeof module !== 'undefined') module.exports = buildMessage;
