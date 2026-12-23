const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const { strict: assert } = require('node:assert');
const { test } = require('node:test');

// Execute the same local node body with a synthetic n8n input.
const run = new Function('$input', readFileSync(join(__dirname, 'route-n8n.js'), 'utf8'));
const cases = [
  [100, 100, 'MATCH'],
  [100, 101, 'REVIEW'],
  [null, 100, 'MISSING'],
  ['100', 100, 'INVALID'],
  [0, 0, 'INVALID'],
  [100.1, 100, 'INVALID'],
];
const items = cases.map(([invoice_cop, crm_cop], i) => ({
  json: { event_id: 'A' + i, invoice_cop, crm_cop },
}));
const results = run({ all: () => items });
assert.equal(results.length, cases.length);
cases.forEach(([invoice, crm, route], i) => {
  test(JSON.stringify([invoice, crm]) + ' -> ' + route, () => {
    assert.deepEqual(results[i], {
      json: { event_id: 'A' + i, route }, pairedItem: { item: i },
    });
  });
});
