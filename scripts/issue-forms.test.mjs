import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';

const read = (name) => readFileSync(new URL('../.github/ISSUE_TEMPLATE/' + name, import.meta.url), 'utf8');

test('the bug form requires version, steps, and both results', () => {
  const form = read('bug_report.yml');
  for (const field of ['version', 'steps', 'expected', 'actual']) {
    assert.match(form, new RegExp('id: ' + field + '\\r?\\n(?:(?!  - type:)[\\s\\S])*?required: true'));
  }
});

test('the feature form, blank issues, and private reporting are available', () => {
  assert.match(read('feature_request.yml'), /^name: Feature request$/m);
  const config = read('config.yml');
  assert.match(config, /^blank_issues_enabled: true$/m);
  assert.match(config, /flisk-sh\/\.github\/blob\/main\/SECURITY\.md/);
});
