import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

const html = readFileSync(new URL('../site/policy.html', import.meta.url), 'utf8');
const source = html.match(/<script>([\s\S]*?)<\/script>/)?.[1];
assert.ok(source, 'embedded Policy R script exists');
class Element {
  constructor(tag = 'div') {
    this.tag = tag;
    this.children = [];
    this.listeners = {};
    this.parentElement = null;
    this.value = '';
    this.hidden = false;
    this.textContent = '';
    this.className = '';
    this.dataset = {};
  }
  append(...items) {
    for (const item of items) {
      item.parentElement = this;
      this.children.push(item);
    }
  }
  setAttribute() {}
  addEventListener(name, fn) { this.listeners[name]=fn; }
  querySelector(selector) {
    return this.map?.[selector] ?? this.children.find(item =>
      selector === 'select' ? item.tag === 'select'
        : selector === 'strong' ? item.tag === 'strong'
          : selector === 'span' ? item.tag === 'span'
            : `.${item.className}` === selector);
  }
  querySelectorAll(selector) {
    return selector === '.assignments label' ? this.map['.assignments'].children : [];
  }
  insertBefore(item, before) {
    const index = this.children.indexOf(before);
    this.children.splice(index < 0 ? this.children.length : index, 0, item);
    item.parentElement = this;
  }
  set innerHTML(_) {
    this.children = [new Element('strong'), new Element('span')];
    this.children.forEach(item => { item.parentElement = this; });
  }
  fire(name, target) { this.listeners[name]?.({ target }); }
  add(option) {
    this.children.push(option);
    if (!this.value && option.selected) this.value = option.value;
  }
}
const form = new Element();
const groups = {'.assignments':new Element(), '.conditions':new Element(), '#approval-evidence':new Element(), 'output':new Element(), 'fieldset':new Element()};
form.map=groups;
const win = { listeners: {}, addEventListener(name, fn) { this.listeners[name] = fn; } };
const callbacks=[];
const context = {
  document: { getElementById: () => form, createElement: tag => new Element(tag) },
  window: win,
  Option: class {
    constructor(text, value, defaultSelected, selected) {
      this.text = text;
      this.value = value;
      this.defaultSelected = defaultSelected;
      this.selected = selected;
    }
  },
  structuredClone,
  setTimeout: fn => callbacks.push(fn)
};
vm.runInNewContext(source,context);
const selects=[...groups['.assignments'].children,...groups['.conditions'].children].map(label=>label.children.find(x=>x.tag==='select'));
assert.equal(selects.length,6);
const [proposal,approval,...facts]=selects;
const set = (select, value) => { select.value = value; form.fire('change', select); };
const verdict=()=>groups.output.textContent;
const expected = values => values.includes('No') ? 'Ineligible'
  : values.includes('Unknown') ? 'Unknown' : 'Eligible for an attempt';
const actor = () => verdict().split(' · ')[0];
const state = () => verdict().split(' · ')[1].split('.')[0];
const combinations = count => count === 0
  ? [[]]
  : ['Yes', 'No', 'Unknown'].flatMap(value =>
    combinations(count - 1).map(rest => [value, ...rest]));
for (const performer of ['a1', 'a2']) {
  const counts = { Eligible: 0, Ineligible: 0, Unknown: 0 };
  for (const values of combinations(4)) {
    set(approval, performer);
    facts.forEach((fact, index) => set(fact, values[index]));
    assert.equal(actor(), performer);
    assert.equal(state(), expected(values));
    const category = state() === 'Eligible for an attempt' ? 'Eligible' : state();
    counts[category] += 1;
  }
  assert.deepEqual(counts, { Eligible: 1, Ineligible: 65, Unknown: 15 });
}
// Reassignment restores actor-specific facts, while the prior check stays shared.
set(approval, 'a1');
set(facts[0], 'No'); set(facts[1], 'Yes'); set(facts[2], 'Yes'); set(facts[3], 'Yes');
set(approval, 'a2');
assert.deepEqual(facts.map(x=>x.value), ['Unknown','Unknown','Unknown','Yes']);
assert.equal(actor(), 'a2'); assert.equal(state(), 'Unknown');
set(facts[1], 'No'); assert.equal(state(), 'Ineligible');
set(facts[1], 'Unknown'); assert.equal(state(), 'Unknown');
// Proposer changes do not affect approval verdict; reset listener restores both actors.
const beforeProposal = state(); set(proposal, 'a1'); assert.equal(state(), beforeProposal);
form.fire('reset', form);
for (const select of selects) {
  select.value = select.children.find(option => option.defaultSelected).value;
}
callbacks.splice(0).forEach(callback => callback());
assert.equal(approval.value, 'a1');
assert.deepEqual(facts.map(x=>x.value), ['Yes','Yes','Yes','Unknown']);
assert.equal(proposal.value, 'a2');
set(approval, 'a2');
assert.deepEqual(facts.map(x=>x.value), ['Yes','Unknown','Unknown','Unknown']);
assert.equal(state(), 'Unknown');
set(facts[3], 'Yes');
assert.deepEqual(facts.map(x=>x.value), ['Yes','Unknown','Unknown','Yes']);
assert.equal(state(), 'Unknown');
set(proposal, 'a1'); assert.equal(state(), 'Unknown');
assert.match(verdict(), /does not prove execution/);
console.log('Policy calculator: 162 performer combinations, reassignment, shared check, evidence replacement, denial/unknown and proposal independence passed.');
