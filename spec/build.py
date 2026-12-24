#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Generate the schemas, the JSON-LD context and the tables from fields.yaml.

    uv run spec/build.py            write the files
    uv run spec/build.py --check    fail if a file is not up to date
"""

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).parent.parent
SPEC = yaml.safe_load((ROOT / 'spec/fields.yaml').read_text())
DCS = json.loads((ROOT / 'spec' / SPEC['dcs']['schema']).read_text())
DCS_IRI = SPEC['dcs']['iri']
VERSION, BASE = SPEC['version'], SPEC['base']
PROFILE = BASE + VERSION
LAYERS = {'ostrails': 'OSTrails', 'czech': 'Czech'}
SCALARS = {
    'string': {'type': 'string', 'minLength': 1},
    'text': {'type': 'string', 'minLength': 1},
    'uri': {'type': 'string', 'format': 'uri'},
    'date': {'type': 'string', 'format': 'date'},
    'integer': {'type': 'integer', 'minimum': 0},
}
# Terms of DCS properties, from the DCS Ontology 4.0.0 and the vocabularies it builds on. A property that is
# not here gets a term of our namespace through @vocab, so nothing is lost in RDF.
TERMS = {
    'title': 'dcterms:title', 'description': 'dcterms:description', 'identifier': 'dcterms:identifier',
    'issued': 'dcterms:issued', 'format': 'dcterms:format', 'creator': 'dcterms:creator',
    'related_identifier': 'dcterms:relation', 'keyword': 'dcat:keyword', 'access_url': 'dcat:accessURL',
    'download_url': 'dcat:downloadURL', 'byte_size': 'dcat:byteSize', 'name': 'foaf:name', 'mbox': 'foaf:mbox',
    'contact': 'dcso:hasContact', 'contact_id': 'dcso:hasContactId', 'contributor': 'dcso:hasContributor',
    'contributor_id': 'dcso:hasContributorId', 'cost': 'dcso:hasCost', 'dmp_id': 'dcso:hasDMPId',
    'dataset': 'dcso:hasDataset', 'dataset_id': 'dcso:hasDatasetId', 'distribution': 'dcso:hasDistribution',
    'funder_id': 'dcso:hasFunderId', 'funding': 'dcso:hasFunding', 'grant_id': 'dcso:hasGrantId',
    'host': 'dcso:hasHost', 'license': 'dcso:hasLicense', 'metadata': 'dcso:hasMetadata',
    'metadata_standard_id': 'dcso:hasMetadataStandardId', 'project': 'dcso:hasProject',
    'security_and_privacy': 'dcso:hasSecurityPrivacy', 'technical_resource': 'dcso:hasTechnicalResource',
    'ethical_issues_description': 'dcso:ethicalIssueDescription',
    **{name: 'dcso:' + re.sub('_(.)', lambda m: m[1].upper(), name) for name in (
        'availability', 'available_until', 'backup_frequency', 'backup_type', 'certified_with', 'created',
        'currency_code', 'data_access', 'data_quality_assurance', 'end', 'ethical_issues_exist',
        'ethical_issues_report', 'funding_status', 'geo_location', 'language', 'license_ref', 'modified',
        'personal_data', 'pid_system', 'preservation_statement', 'role', 'sensitive_data', 'start', 'start_date',
        'storage_type', 'support_versioning', 'url', 'value',
    )},
}
DCS_IDENTIFIERS = (
    'affiliation_id', 'alternate_identifier', 'contact_id', 'contributor_id', 'creator_id', 'dataset_id', 'dmp_id',
    'funder_id', 'grant_id', 'host_id', 'metadata_standard_id', 'project_id', 'related_identifier',
    'technical_resource_id',
)
IDENTIFIER = {'type': 'dcso:identifierType'}


def item_type(name: str) -> tuple[str, bool]:
    return (name[1:-1], True) if name.startswith('[') else (name, False)


def type_schema(name: str) -> dict:
    name, is_list = item_type(name)
    if name in SCALARS:
        schema = SCALARS[name]
    elif name == 'DcsLicense':
        schema = {'$ref': f'{DCS_IRI}#/$defs/License'}
    elif name in SPEC['enums'] and 'dcs' in SPEC['enums'][name]:
        schema = {'$ref': f'{DCS_IRI}#/$defs/{name}'}
    else:
        assert name in SPEC['enums'] or name in SPEC['objects'], name
        schema = {'$ref': f'{PROFILE}#/$defs/{name}'}
    return {'type': 'array', 'items': schema} if is_list else dict(schema)


def property_schema(prop: dict) -> dict:
    schema = {'description': prop['text'], **type_schema(prop['type'])}
    if 'example' in prop:
        schema['examples'] = [prop['example']]
    return schema


def nest(location: str, schema: dict) -> dict:
    """The schema of the whole document that puts `schema` on the objects at `location`."""
    for step in reversed(location.split('.')):
        if step.endswith('[]'):
            schema = {'items': schema}
        schema = {'properties': {step.removesuffix('[]'): schema}}
    return schema


def layer_schema(layer: str) -> dict:
    parts = []
    for place, location in SPEC['locations'].items():
        fields = [f for f in SPEC['fields'] if f['at'] == place and f['layer'] == layer]
        if fields:
            props = {f['name']: property_schema(f) for f in fields}
            if layer == 'ostrails':  # OSTrails allows empty strings, so this schema must not be stricter
                for schema in props.values():
                    schema.pop('minLength', None)
            parts.append(nest(location, {'properties': props}))
    return {'title': f'{LAYERS[layer]} fields', 'allOf': parts}


def definitions() -> dict:
    defs = {}
    for name, enum in SPEC['enums'].items():
        if 'values' in enum:
            defs[name] = {'description': enum['description'], 'type': 'string', 'enum': list(enum['values'])}
    for name, obj in SPEC['objects'].items():
        props = obj['properties']
        defs[name] = {
            'description': obj['description'],
            'type': 'object',
            'properties': {k: property_schema(p) for k, p in props.items()},
        }
        if required := [k for k, p in props.items() if p.get('required')]:
            defs[name]['required'] = required
        if groups := obj.get('one_of'):
            defs[name]['oneOf'] = [{'required': g} for g in groups]
    return defs


def main_schema() -> dict:
    return {
        '$schema': 'https://json-schema.org/draft/2020-12/schema',
        '$id': PROFILE,
        'title': f'{SPEC["title"]} {VERSION}',
        'description': 'The RDA DMP Common Standard 1.3 with the optional fields of the OSTrails application '
        'profile and of the Czech maDMP profile. Generated from spec/fields.yaml, do not edit.',
        'allOf': [{'$ref': DCS_IRI}, {'$ref': '#/$defs/ostrails'}, {'$ref': '#/$defs/czech'}],
        '$defs': {
            'ostrails': layer_schema('ostrails'),
            'czech': layer_schema('czech'),
            **definitions(),
            # the unchanged standard, so that a validator needs only this file
            'dcs': DCS,
        },
    }


def ready_schema(main: dict) -> dict:
    rules = json.loads(json.dumps(SPEC['ready']).replace('{profile}', PROFILE))
    parts = []
    for rule in rules:
        schema = rule['schema']
        if rule['for'] == 'dataset':
            reused = {'required': ['is_reused'], 'properties': {'is_reused': {'const': True}}}
            schema = {'if': {'not': reused}, 'then': schema}
        parts.append({'description': rule['text'], **nest(SPEC['locations'][rule['for']], schema)})
    return {
        '$schema': main['$schema'],
        '$id': f'{PROFILE}/ready',
        'title': f'{SPEC["title"]} {VERSION}, ready for a repository',
        'description': 'The Czech maDMP profile with the fields that a repository or a draft of CCMM metadata '
        'needs. Generated from spec/fields.yaml, do not edit.',
        'allOf': [{'$ref': PROFILE}, *parts],
        '$defs': {'profile': main},
    }


def term(name: str, prop: dict) -> dict | str:
    iri = prop.get('iri') or TERMS.get(name) or f'cz:{name}'
    kind = item_type(prop['type'])[0]
    values = SPEC['enums'].get(kind, {}).get('values', {})
    if any('iri' in v for v in values.values()):
        return {'@id': iri, '@type': '@vocab', '@context': {k: v['iri'] for k, v in values.items()}}
    if kind == 'uri':
        return {'@id': iri, '@type': '@id'}
    if kind == 'date':
        return {'@id': iri, '@type': 'xsd:date'}
    if kind == 'Identifier':
        return {'@id': iri, '@context': IDENTIFIER}
    if kind in SPEC['objects']:
        props = SPEC['objects'][kind]['properties']
        return {'@id': iri, '@context': {k: term(k, p) for k, p in props.items()}}
    return iri


def context() -> dict:
    """Terms are scoped to their object, because DCS uses names such as `type` with several meanings."""
    fields = {
        place: {f['name']: term(f['name'], f) for f in SPEC['fields'] if f['at'] == place}
        for place in SPEC['locations']
    }
    fields['dataset']['type'] = 'dcso:datasetType'
    # the plan (OSTrails) and a distribution (DCS) both have `license`
    fields['distribution']['license'] = TERMS['license']
    terms = {**TERMS, 'dmp': '@graph', **fields.pop('dmp')}
    for name in DCS_IDENTIFIERS:
        terms[name] = {'@id': TERMS.get(name, f'cz:{name}'), '@context': IDENTIFIER}
    for place, inner in fields.items():
        terms[place] = {'@id': TERMS[place], '@context': inner}
    return {
        '@context': {
            '@version': 1.1,
            '@vocab': f'{BASE}ns#',
            'cz': f'{BASE}ns#',
            'xsd': 'http://www.w3.org/2001/XMLSchema#',
            **SPEC['prefixes'],
            **dict(sorted(terms.items())),
        }
    }


def table(head: list[str], rows: list[list[str]]) -> str:
    lines = [head, ['---'] * len(head), *rows]
    return '\n'.join('| ' + ' | '.join(str(c).replace('|', '\\|') for c in line) + ' |' for line in lines) + '\n'


def type_text(name: str) -> str:
    name, is_list = item_type(name)
    name = {'text': 'string', 'DcsLicense': 'License (DCS)'}.get(name, name)
    if name in SPEC['objects'] or 'values' in SPEC['enums'].get(name, {}):
        name = f'[{name}](#{name.lower()})'
    elif name in SPEC['enums']:
        name += ' (DCS)'
    return f'list of {name}' if is_list else name


def iri_text(name: str, prop: dict) -> str:
    return f"`{prop.get('iri') or TERMS.get(name) or f'cz:{name}'}`"


def example(prop: dict) -> str:
    return f"`{json.dumps(prop['example'], ensure_ascii=False)}`" if 'example' in prop else ''


def fields_of(layer: str) -> list[dict]:
    return [f for f in SPEC['fields'] if f['layer'] == layer]


def path_text(field: dict) -> str:
    return f"`{field['at']}.{field['name']}`"


def reference() -> str:
    out = [
        f"""# Reference: {SPEC['title']} {VERSION}

<!-- Generated from spec/fields.yaml by spec/build.py, do not edit. -->

A document is a [DCS 1.3]({DCS_IRI}) document. This page lists what may be added to it. All added fields are
optional; a document without them is still valid.

* Profile: `{PROFILE}`
* Schema: [czech-madmp.schema.json](../schema/czech-madmp.schema.json) (it includes DCS 1.3)
* Stricter schema: [czech-madmp-ready.schema.json](../schema/czech-madmp-ready.schema.json)
* JSON-LD context: [context.jsonld](../schema/context.jsonld); the prefix `cz:` is `{BASE}ns#`

## Czech fields
""",
        table(
            ['Field', 'Type', 'Description', 'Used by', 'Term', 'Example'],
            [
                [path_text(f), type_text(f['type']), f['text'], f['consumer'], iri_text(f['name'], f), example(f)]
                for f in fields_of('czech')
            ],
        ),
        f"""## OSTrails fields

Names, types and meaning come from the [OSTrails application profile]({SPEC['ostrails']['iri']}), which has the
binding definitions; the texts here are short summaries. OSTrails has no IRIs for its fields. The `cz:` terms are
a stand-in until it does.
""",
        table(
            ['Field', 'Type', 'Summary', 'Term'],
            [[path_text(f), type_text(f['type']), f['text'], iri_text(f['name'], f)] for f in fields_of('ostrails')],
        ),
        '## Objects\n',
    ]
    for name, obj in SPEC['objects'].items():
        out.append(f"### {name}\n\n{obj['description']}.\n")
        out.append(
            table(
                ['Property', 'Type', 'Required', 'Description', 'Term', 'Example'],
                [
                    [f'`{k}`', type_text(p['type']), 'yes' if p.get('required') else '', p['text'], iri_text(k, p),
                     example(p)]
                    for k, p in obj['properties'].items()
                ],
            )
        )
        if groups := obj.get('one_of'):
            out.append(f"Exactly one of: {', or '.join(' and '.join(f'`{x}`' for x in g) for g in groups)}.\n")
    out.append('## Values\n')
    for name, enum in SPEC['enums'].items():
        if 'values' in enum:
            out.append(f"### {name}\n\n{enum['description']}.\n")
            out.append(
                table(
                    ['Value', 'Meaning', 'Term'],
                    [[f'`{k}`', v['text'], f"`{v['iri']}`" if 'iri' in v else ''] for k, v in enum['values'].items()],
                )
            )
    out += [
        """## Identifier types

DCS lets a profile choose the values of `type` in its identifiers. Use these for Czech identifiers; they need no
new field. The examples show only the shape.
""",
        table(
            ['Type', 'Meaning', 'Where', 'Example'],
            [
                [f'`{k}`', v['text'], ', '.join(f'`{x}`' for x in v['where'].split(', ')), f"`{v['example']}`"]
                for k, v in SPEC['identifier_types'].items()
            ],
        ),
        f"""## Ready for a repository

`{PROFILE}/ready` is the same profile with stricter rules. A document that passes has what a repository needs to
prepare a draft record and what [CCMM needs](mapping-ccmm.md). The rules for a dataset do not apply to reused
datasets (`is_reused: true`).
""",
        table(['Object', 'Rule'], [[f"`{r['for']}`", r['text']] for r in SPEC['ready']]),
    ]
    return '\n'.join(out)


def mapping_km() -> str:
    km = SPEC['km']
    filled, gaps = [], []
    for f in SPEC['fields']:
        entries = [(path_text(f), f['km'])]
        for k, p in SPEC['objects'].get(item_type(f['type'])[0], {}).get('properties', {}).items():
            if 'km' in p:
                entries.append((f"`{f['at']}.{f['name']}.{k}`", p['km']))
        for path, source in entries:
            rows = gaps if source.startswith('gap: ') else filled
            rows.append([path, LAYERS[f['layer']], source.removeprefix('gap: ')])
    return '\n'.join(
        [
            f"""# Mapping: Czech NRP Knowledge Model → {SPEC['title']}

<!-- Generated from spec/fields.yaml by spec/build.py, do not edit. -->

The document template in this repository fills the profile from the knowledge model `{km['id']}` ({km['version']}).
It finds the answers by their `json.key` annotations. The names below are these keys; `…` stands for the questions
between them. An unanswered question leaves the field out: it never becomes an empty value.

## DCS fields
""",
            table(['Field', 'Knowledge model'], [[f'`{a}`', b] for a, b in km['dcs'].items()]),
            '## Added fields\n',
            table(['Field', 'Layer', 'Knowledge model'], filled),
            """## Fields that the knowledge model cannot fill

The profile defines them and the template leaves them out. The [proposal](km-proposal.md) suggests the questions.
""",
            table(['Field', 'Layer', 'Missing in the knowledge model'], gaps),
            """## Knowledge model content that is not in the profile

The profile takes structured facts that some reader of the document uses. The rest stays in the plan and in its
human-readable documents.
""",
            table(['Content', 'Why not'], [[a, b] for a, b in km['left_out'].items()]),
        ]
    )


def constants() -> str:
    """What the document template needs to know from the specification."""
    values = {
        'context': f'{PROFILE}/context.jsonld',
        'czech': PROFILE,
        'ostrails': SPEC['ostrails']['iri'],
        'dcs': DCS_IRI,
    }
    lines = ''.join(f'  "{k}": "{v}",\n' for k, v in values.items())
    return (
        '{#- Generated from spec/fields.yaml by spec/build.py, do not edit. -#}\n'
        f'{{%- set profile = {{\n{lines}}} -%}}\n'
    )


def main() -> None:
    schema = main_schema()
    files = {
        'schema/czech-madmp.schema.json': schema,
        'schema/czech-madmp-ready.schema.json': ready_schema(schema),
        'schema/context.jsonld': context(),
        'docs/reference.md': reference(),
        'docs/mapping-km.md': mapping_km(),
        'src/profile.j2': constants(),
    }
    stale = []
    for name, content in files.items():
        text = content if isinstance(content, str) else json.dumps(content, indent=2, ensure_ascii=False) + '\n'
        path = ROOT / name
        if not path.exists() or path.read_text() != text:
            stale.append(name)
            if '--check' not in sys.argv:
                path.write_text(text)
    if stale and '--check' in sys.argv:
        sys.exit(f'Not up to date, run spec/build.py: {", ".join(stale)}')
    print(f'{len(files)} files, {len(stale)} written')


if __name__ == '__main__':
    main()
