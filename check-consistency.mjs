import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const report = readFileSync(new URL('./consistency.md', import.meta.url),'utf8');
const declaration = readFileSync(new URL('./integrated-declaration.txt', import.meta.url),'utf8');
const matrix = report.split('## Eligibility matrix')[1].split('\n## ')[0];
const rows = matrix.split('\n').filter(l=>/^\| [YN]{4} \|/.test(l)).map(l=>l.split('|').slice(1,-1).map(s=>s.trim()));
assert.equal(rows.length,16);
assert.deepEqual(rows.map(r=>r[0]), ['YYYY','YYYN','YYNY','YYNN','YNYY','YNYN','YNNY','YNNN','NYYY','NYYN','NYNY','NYNN','NNYY','NNYN','NNNY','NNNN']);
for (const row of rows) {
 const missing = ['expertise','access','authority','readiness'].filter((_,i)=>row[0][i]==='N');
 const [eligibility, reason] = row[1].split(' · ');
 assert.equal(eligibility,missing.length?'ineligible':'eligible');
 assert.equal(reason,missing.join(', ')||'none');
}
assert.match(matrix, /Y means yes and N means no\. When evidence is absent, the condition is unknown/);
const pairs = report.split('\n').filter(l=>/^\| (Role|Agent|Skill|Tool|Procedure) \/ /.test(l));
assert.equal(pairs.length,15);
assert.equal(new Set(pairs.map(l=>l.split('|')[1].trim())).size,15);
function referencesValid(source) {
 const ids = type=>new Set(source.split('\n').filter(l=>l.startsWith(type+' ') && (type!=='agent' || l.includes(' kind '))).map(l=>l.split(' ')[1]));
 const agents=ids('agent'), skills=ids('skill'), tools=ids('tool'), roles=ids('role');
 return source.split('\n').filter(Boolean).every(l=>{
  let m=l.match(/^agent (\S+) (performs|can-apply|has-access|uses) (\S+)/);
  if (!m) return true;
  if (!agents.has(m[1])) return false;
  if (m[2]==='performs') return roles.has(m[3]);
  if (m[2]==='can-apply') return skills.has(m[3]);
  if (m[2]==='has-access') return tools.has(m[3]);
  const skill=l.match(/ enabled-by (\S+) because /);
  return tools.has(m[3]) && !!skill && skills.has(skill[1]);
 });
}
assert(referencesValid(declaration));
assert(!referencesValid(declaration.replace('enabled-by source-analysis','enabled-by approval-recorder')));
assert(referencesValid(declaration.split('\n').reverse().join('\n')));
assert(referencesValid(declaration.replaceAll('a1','x1')));
assert(referencesValid(declaration.replace(/^agent a1 uses.*\n/m,'')));
console.log('16 rows, 15 pairs, reference resolution, wrong type, reorder, rename and omission passed');
const protocol=readFileSync(new URL('./README.md',import.meta.url),'utf8');
const production='EnablingReference = "agent", AgentId, "uses", ToolRef, "enabled-by", SkillRef, "because", Explanation ;';
assert(protocol.includes(production));
const mutatedGrammar=protocol.replace(production,production.replace('SkillRef','ToolRef'));
function enablingReferenceValid(grammar, input) {
 const rule=grammar.match(/EnablingReference = [^\n]+/)[0];
 const type=rule.match(/"enabled-by", (\w+),/)[1];
 const id=input.match(/ enabled-by (\S+) because /)[1];
 const declarations={SkillRef:'skill',ToolRef:'tool'};
 return input.split('\n').some(line=>line.startsWith(declarations[type]+' '+id+' '));
}
assert(enablingReferenceValid(protocol,declaration));
assert(!enablingReferenceValid(mutatedGrammar,declaration));
assert(!enablingReferenceValid(protocol,declaration.replace('enabled-by source-analysis','enabled-by missing-skill')));
const map = report.split('## Policy R declaration map')[1].split('## Eligibility matrix')[0];
for (const [, agent, role] of declaration.matchAll(/^agent (a[12]) performs (\S+)$/gm)) {
  const [, outcome, boundary] = declaration.match(new RegExp('^role '+role+' owns "([^"]+)" within "([^"]+)"$', 'm'));
  assert(map.includes(`**Role performed:** \`${role}\``), role);
  assert(map.includes(`**Role owns:** ${outcome} within ${boundary}`), `${outcome} within ${boundary}`);
}
assert(map.includes('**Access:** a1 can use `approval-recorder`'));
assert(map.includes('**Unknown:** access to `approval-recorder`'));
assert(map.includes('**Required order:** `check-source`, then `record-decision`'));
assert(map.includes('**Completion:** both steps occur in order and the decision is recorded.'));
const track = (input, agent) => input.split(`### Agent ${agent} ·`)[1]?.split('### ')[0] || '';
function relationshipsValid(input) {
 const policy = input.split('### Policy R ·')[1] || '';
 for (const [, agent, role] of declaration.matchAll(/^agent (a[12]) performs (\S+)$/gm)) {
  const [, outcome, boundary] = declaration.match(new RegExp('^role '+role+' owns "([^"]+)" within "([^"]+)"$', 'm'));
  const section = track(input, agent);
  if (!section.includes(`**Role performed:** \`${role}\``) || !section.includes(`**Role owns:** ${outcome} within ${boundary}`)) return false;
 }
 return policy.includes('Applies `approval-review` to the `release-approval` role') && policy.includes('**Required order:** `check-source`, then `record-decision`') && policy.includes('**Completion:** both steps occur in order and the decision is recorded.');
}
assert(relationshipsValid(map));
const swapped = map.replace(/\*\*Role performed:\*\* `(article-proposal|release-approval)`/g, (_, role) => role === 'article-proposal' ? '**Role performed:** `release-approval`' : '**Role performed:** `article-proposal`');
assert(!relationshipsValid(swapped));
assert(!relationshipsValid(map.replace('within editorial review','')));
assert(!relationshipsValid(map.replace('Applies `approval-review` to the `release-approval` role.','No policy link.')));
console.log('Isolated grammar, arrow and verdict mutations detected');
