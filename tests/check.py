#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["jsonschema[format]>=4.23", "rdflib>=7"]
# ///
"""Check the examples, or the given documents, against all the schemas and the JSON-LD context.

    uv run tests/check.py                 the examples and the rules of the schemas
    uv run tests/check.py FILE...         documents, e.g. from the document template

OSTrails and CCMM schemas are downloaded once to .cache/ (pinned commits); without a network
these two checks are reported as skipped.
"""

import copy
import json
import sys
import urllib.request
from pathlib import Path

import rdflib
from jsonschema import Draft202012Validator, FormatChecker

sys.path.insert(0, str(Path(__file__).parent))
from ccmm import to_ccmm  # noqa: E402

ROOT = Path(__file__).parent.parent
EXTERNAL = {
    'ostrails': 'https://raw.githubusercontent.com/OSTrails/ostrails-madmp-ap/'
    'e4e7001b6617e574c85380108060411b66043457/ostrails-ap.json',
    'ccmm': 'https://raw.githubusercontent.com/techlib/CCMM/'
    '5116ef95fd98ca36185168781940546ac909b558/dataset/schema.json',
}
problems = 0


def load(path: str | Path) -> dict:
    return json.loads((ROOT / path).read_text())


def validator(schema: dict) -> Draft202012Validator:
    return Draft202012Validator(schema, format_checker=FormatChecker())


def external(name: str) -> Draft202012Validator | None:
    path = ROOT / '.cache' / f'{name}.json'
    if not path.exists():
        try:
            data = urllib.request.urlopen(EXTERNAL[name], timeout=30).read()
        except OSError as error:
            print(f'SKIP {name}: {error}')
            return None
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(data)
    return validator(json.loads(path.read_text()))


def report(ok: bool, what: str, details: list[str] = ()) -> None:
    global problems
    problems += not ok
    print('ok  ' if ok else 'FAIL', what)
    for line in list(details)[:15]:
        print('       ', line)


def validate(what: str, schema: Draft202012Validator | None, document: dict) -> None:
    if schema:
        errors = [f'{e.json_path}: {e.message[:160]}' for e in schema.iter_errors(document)]
        report(not errors, what, errors)


def empty_values(value: object, path: str = '$') -> list[str]:
    if isinstance(value, dict):
        found = [x for k, v in value.items() for x in empty_values(v, f'{path}.{k}')]
        return found or ([] if value else [path])
    if isinstance(value, list):
        return [x for i, v in enumerate(value) for x in empty_values(v, f'{path}[{i}]')]
    return [path] if value in ('', None) else []


def leaves(value: object) -> int:
    if isinstance(value, dict):
        return sum(leaves(v) for k, v in value.items() if k != '@context')
    if isinstance(value, list):
        return sum(leaves(v) for v in value)
    return 1


def triples(document: dict) -> rdflib.Graph:
    local = {**document, '@context': load('schema/context.jsonld')['@context']}
    return rdflib.Graph().parse(data=json.dumps(local), format='json-ld')


def check_document(name: str, document: dict) -> None:
    validate(f'{name}: DCS 1.3', DCS, document)
    validate(f'{name}: Czech profile', CZECH, document)
    declared = document['dmp'].get('conforms_to', [])
    if OSTRAILS and OSTRAILS.schema['$id'] in declared:
        validate(f'{name}: OSTrails profile, as declared', OSTRAILS, document)
    report(not (found := empty_values(document)), f'{name}: no empty values', found)
    graph = triples(document)
    literals = sum(not isinstance(o, rdflib.BNode) for _, _, o in graph)
    # equal values of one property of one object are one triple, so the lists may only shrink
    lost = [str(p) for p in set(graph.predicates()) if not str(p).startswith('http')]
    report(literals > 0 and not lost, f'{name}: JSON-LD, {literals} values of {leaves(document)}', lost)


def check_rules() -> None:
    """Each case breaks one rule of the schemas."""
    base = load('examples/full.json')

    def broken(change) -> dict:
        document = copy.deepcopy(base)
        change(document['dmp'])
        return document

    czech = {
        'DCS is still checked': lambda d: d.pop('contact'),
        'unknown legal basis': lambda d: d['dataset'][1]['personal_data_processing'].update(legal_basis='because'),
        'date together with an interval': lambda d: d['dataset'][0]['time_reference'][0].update(date='2027-01-01'),
        'deposit without a repository': lambda d: d['dataset'][0]['deposit'][0].pop('repository'),
        'subject that is a string': lambda d: d['dataset'][0].update(subject=['Hydrology']),
        'funder name that is empty': lambda d: d['project'][0]['funding'][0].update(funder_name=''),
    }
    ready = {
        'profile not declared': lambda d: d.pop('conforms_to'),
        'no publisher': lambda d: d['dataset'][0].pop('publisher'),
        'no FORD subject': lambda d: [s.pop('scheme_uri') for s in d['dataset'][0]['subject']],
        'no date of creation': lambda d: d['dataset'][0].update(
            time_reference=[t for t in d['dataset'][0]['time_reference'] if t['date_type'] != 'Created']),
        'personal data without a controller': lambda d: d['dataset'][1]['personal_data_processing'].pop('controller'),
        'open distribution without a licence': lambda d: d['dataset'][0]['distribution'][0].pop('license'),
        'restricted distribution without a reason':
            lambda d: d['dataset'][1]['distribution'][0].pop('restriction_explanation'),
        'draft deposit without a record': lambda d: d['dataset'][0]['deposit'][0].pop('record_id'),
        'unknown personal data': lambda d: d['dataset'][0].update(personal_data='unknown'),
    }
    def unpublished(d):
        d['dataset'][1].pop('publisher')
        d['dataset'][1]['distribution'][0].update(data_access='closed')

    report(READY.is_valid(broken(unpublished)), 'accepted by the ready schema: closed dataset without a publisher')
    for rule, change in czech.items():
        report(not CZECH.is_valid(broken(change)), f'rejected: {rule}')
    for rule, change in ready.items():
        document = broken(change)
        report(CZECH.is_valid(document) and not READY.is_valid(document), f'rejected only by the ready schema: {rule}')


def check_context() -> None:
    graph = triples(load('examples/full.json'))
    iri = rdflib.URIRef
    for what, triple in {
        'legal basis is a GDPR concept':
            (None, iri('https://w3id.org/dpv#hasLegalBasis'), iri('https://w3id.org/dpv/legal/eu/gdpr#A6-1-e')),
        'date type is a DataCite concept':
            (None, None, iri('https://w3id.org/tib/datacite/vocab/dateType/Collected')),
        'type of a dataset is not the type of an identifier':
            (None, iri('https://w3id.org/dcso/ns/core#datasetType'), rdflib.Literal('dataset')),
    }.items():
        report(triple in graph, f'context: {what}')


DCS = validator(load('spec/dcs-1.3.schema.json'))
CZECH = validator(load('schema/czech-madmp.schema.json'))
READY = validator(load('schema/czech-madmp-ready.schema.json'))
OSTRAILS = external('ostrails')

if files := sys.argv[1:]:
    for file in files:
        document = json.loads(Path(file).read_text())
        check_document(Path(file).stem, document)
        errors = sorted({f'{e.json_path}: {e.message[:110]}' for e in READY.iter_errors(document)})
        print('info', f'{Path(file).stem}: {"ready" if not errors else f"not ready, {len(errors)} reasons"}')
        for line in errors[:8]:
            print('       ', line)
else:
    for schema in (DCS, CZECH, READY):
        Draft202012Validator.check_schema(schema.schema)
    examples = {p.stem: json.loads(p.read_text()) for p in sorted((ROOT / 'examples').glob('*.json'))}
    for name, document in examples.items():
        check_document(name, document)
    validate('full: ready', READY, examples['full'])
    report(not READY.is_valid(examples['minimal']), 'minimal: not ready')
    check_rules()
    check_context()
    # the access `restricted` is the only thing that today's OSTrails schema does not take
    shared = json.loads(json.dumps(examples['full']).replace('"restricted"', '"shared"'))
    validate('full, with `shared` instead of `restricted`: OSTrails profile', OSTRAILS, shared)
    ccmm = external('ccmm')
    for dataset in examples['full']['dmp']['dataset']:
        if not dataset.get('is_reused'):
            validate(f'CCMM draft of "{dataset["title"]}"', ccmm, to_ccmm(examples['full']['dmp'], dataset))

sys.exit(f'{problems} problems' if problems else 0)
