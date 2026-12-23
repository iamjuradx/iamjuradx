// n8n Code node · JavaScript · Run Once for All Items
// Each input item carries two amounts in whole Colombian pesos.
// Keep just the reference and routing outcome in the output.
function classify(invoice, crm) {
  const values = [invoice, crm];
  if (values.some(value => value == null || value === '')) return 'MISSING';
  if (values.some(value => !Number.isSafeInteger(value) || value <= 0)) {
    return 'INVALID';
  }
  return invoice === crm ? 'MATCH' : 'REVIEW';
}

return $input.all().map(({ json }, index) => ({
  json: {
    event_id: json.event_id,
    route: classify(json.invoice_cop, json.crm_cop),
  },
  pairedItem: { item: index },
}));
