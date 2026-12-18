import fs from 'node:fs';
import assert from 'node:assert/strict';
const w = JSON.parse(fs.readFileSync(new URL('../n8n-template/parhelyx-ai-agent-workflow.json', import.meta.url), 'utf8'));
assert.equal(w.active, false);
assert.deepEqual(w.pinData, {});
const names = new Set(w.nodes.map(n => n.name));
assert.equal(names.size, w.nodes.length);
for (const n of w.nodes) assert.equal(n.credentials, undefined, 'export must not contain credential references');
for (const [source, outputs] of Object.entries(w.connections)) {
  assert(names.has(source));
  for (const ports of Object.values(outputs)) for (const targets of ports) for (const t of targets) assert(names.has(t.node));
}
const tool = w.nodes.find(n => n.name === 'Parhelyx Scrape');
assert.equal(tool.parameters.url, 'https://parhelyx.com/v1/scrape');
assert.equal(tool.retryOnFail, false);
assert.equal(tool.parameters.options.redirect.redirect.followRedirects, false);
const expression = tool.parameters.jsonBody;
assert(expression.startsWith('={{') && expression.endsWith('}}'));
// Exercise the real JavaScript body expression with hostile quoting; no service calls.
const evaluate = new Function('$fromAI', `return (${expression.slice(3, -2)});`);
for (const url of ['https://example.com', 'https://example.com/?q="x"&line=\n', 'https://example.com/\\path']) {
  const body = JSON.parse(evaluate(() => url));
  assert.equal(body.url, url);
  assert.deepEqual(body.formats, ['markdown']);
  assert.deepEqual(Object.keys(body).sort(), ['formats', 'url']);
}
assert.equal(w.nodes.find(n => n.type.endsWith('.chatTrigger')).parameters.public, false);
console.log('PASS: graph, credential-free export, private/inactive defaults, request expression and quote handling. Runtime import/chat remains separate.');
