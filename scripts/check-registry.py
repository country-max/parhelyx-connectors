"""Validate the public Registry manifest and PyPI ownership marker."""
import json
from pathlib import Path
import urllib.request
import jsonschema

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / 'server.json').read_text())
with urllib.request.urlopen(manifest['$schema'], timeout=30) as response:
    schema = json.load(response)
jsonschema.Draft7Validator(schema, format_checker=jsonschema.FormatChecker()).validate(manifest)
package = manifest['packages'][0]
assert package['identifier'] == 'parhelyx-mcp'
assert package['version'] == manifest['version']
assert manifest['name'] == 'io.github.country-max/parhelyx'
assert 'mcp-name: ' + manifest['name'] in (root / 'mcp-server/README.md').read_text()
assert package['environmentVariables'][0]['isSecret'] is True
assert not any('value' in item or 'default' in item for item in package['environmentVariables'])
assert 'remotes' not in manifest
print('PASS: official schema, package version, ownership marker, local stdio and secret input metadata')
