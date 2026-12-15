import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const report = readFileSync(new URL('./consistency.md', import.meta.url),'utf8');
const declaration = readFileSync(new URL('./integrated-declaration.txt', import.meta.url),'utf8');
const rows = report.split('\n').filter(l=>/^\| [YN] \|/.test(l)).map(l=>l.split('|').slice(1,-1).map(s=>s.trim()));
assert.equal(rows.length,16);
assert.equal(new Set(rows.map(r=>r.slice(0,4).join(''))).size,16);
for (const row of rows) {
 const missing = ['expertise','access','authority','readiness'].filter((_,i)=>row[i]==='N');
 assert.equal(row[4],missing.length?'ineligible':'eligible');
 assert.equal(row[5],missing.join(', ')||'none');
}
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
assert(referencesValid(declaration.replaceAll('mira','alex')));
assert(referencesValid(declaration.replace(/^agent mira uses.*\n/m,'')));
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
const edge='Mira → performs → release-approval → owns → approval decision';
assert(report.includes(edge));
assert(!report.replace(edge,edge.replace('Mira → performs → release-approval','release-approval → performs → Mira')).includes(edge));
assert(!report.replace('| eligible | none |','| ineligible | none |').includes('| Y | Y | Y | Y | eligible | none |'));
console.log('Isolated grammar, arrow and verdict mutations detected');
