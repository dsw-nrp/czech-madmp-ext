"""Draft of a CCMM 2.0 dataset from a dataset of a Czech maDMP (docs/mapping-ccmm.md as code).

It proves that the profile has what CCMM requires. It is not a production converter.
"""

DATACITE = 'https://w3id.org/tib/datacite/vocab/'
ROLE = 'https://vocabs.ccmm.cz/registry/codelist/AgentRole/'
SCHEMES = {
    'orcid': 'https://orcid.org/',
    'ror': 'https://ror.org/',
    'doi': 'https://doi.org/',
    'handle': 'https://hdl.handle.net/',
    'other': 'urn:uuid:',
}
# the access of the most open distribution is the access of the dataset
ACCESS = [
    ('open', 'c_abf2', 'open access'),
    ('restricted', 'c_16ec', 'restricted access'),
    ('shared', 'c_16ec', 'restricted access'),
    ('closed', 'c_14cb', 'metadata only access'),
]


def identifier(item: dict) -> dict:
    scheme = SCHEMES.get(item['type'])
    return {'value': item['identifier'], 'scheme': {'id': scheme} if scheme else {'notation': [item['type']]}}


def text(value: str, language: str) -> dict:
    # CCMM uses the two-letter codes of XML
    return {'@value': value, '@language': {'ces': 'cs', 'eng': 'en', 'slk': 'sk'}.get(language, language)}


def agent(item: dict, id_key: str) -> dict:
    result = {'name': item['name']}
    if id_key in item:
        result['identifier'] = [identifier(item[id_key])]
    if 'affiliation' in item:
        result['affiliation'] = [agent(a, 'affiliation_id') for a in item['affiliation']]
    return result


def attribution(who: dict, role: str, label: str) -> dict:
    return {'attributed_agent': who, 'role': {'id': ROLE + role, 'label': {'en': label}}}


def time(item: dict) -> dict:
    if 'date' in item:
        when = {'date': item['date']}
    else:
        when = {'beginning': {'date': item['start']}, 'end': {'date': item['end']}}
    kind = item['date_type']
    return {'temporal_representation': when, 'date_type': {'id': f'{DATACITE}dateType/{kind}', 'label': {'en': kind}}}


def funding(project: dict, item: dict) -> dict:
    result = {'funder': [agent({'name': item['funder_name'], 'id': item['funder_id']}, 'id')]}
    result['award_title'] = project['title']
    if 'grant_id' in item:
        result['local_identifier'] = item['grant_id']['identifier']
    programme = item.get('programme', {}).get('programme_id', {}).get('identifier', '')
    if programme.startswith('http'):  # CCMM wants an IRI here
        result['funding_program'] = programme
    return result


def access_rights(dataset: dict) -> dict:
    modes = {d['data_access'] for d in dataset['distribution']}
    code, label = next((c, t) for mode, c, t in ACCESS if mode in modes)
    return {'id': f'http://purl.org/coar/access_right/{code}', 'label': {'en': label}}


def to_ccmm(dmp: dict, dataset: dict) -> dict:
    language = dmp['language']
    publisher = attribution(agent(dataset['publisher'], 'publisher_id'), 'Publisher', 'Publisher')
    record = {
        'qualified_attribution': [
            attribution(agent(dmp['contact'], 'contact_id'), 'Contributor/DataManager', 'Data Manager')
        ],
        'date_updated': dmp['modified'][:10],
        'conforms_to_standard': [
            {'id': 'https://model.ccmm.cz/research-data/2.0.0', 'label': [text('Czech Core Metadata Model 2.0.0', 'en')]}
        ],
    }
    if 'deposit' in dataset:
        repository = dataset['deposit'][0]['repository']
        record['original_repository'] = {
            'id': repository['url'],
            'label': [text(repository['title'], language)],
            # the repository knows its own description and publisher, the plan does not
            'description': [text(repository['title'], language)],
            'qualified_attribution': [publisher],
        }
    descriptions = [('Abstract', 'description'), ('Methods', 'methodology'), ('TechnicalInfo', 'documentation')]
    result = {
        'metadata_identification': [record],
        'identifier': [identifier(i) for i in [dataset['dataset_id'], *dataset.get('alternate_identifier', [])]],
        'title': dataset['title'],
        'qualified_attribution': [
            *(attribution(agent(c, 'creator_id'), 'Creator', 'Creator') for c in dataset['creator']),
            publisher,
        ],
        'publication_year': dataset['issued'][:4],
        'time_reference': [time(t) for t in dataset['time_reference']],
        'access_rights': access_rights(dataset),
        'subject': [
            {
                'id': s['uri'],
                'label': {'en': s['title']},
                'classification_code': s['classification_code'],
                'subject_scheme': {'id': s['scheme_uri']},
            }
            for s in dataset['subject']
            if 'classification_code' in s
        ],
        'description': [
            {
                'description_text': text(dataset[key], language),
                'description_type': {'id': f'{DATACITE}descriptionType/{kind}', 'label': {'en': kind}},
            }
            for kind, key in descriptions
            if key in dataset
        ],
        'funding_reference': [funding(p, f) for p in dmp.get('project', []) for f in p.get('funding', [])],
        'related_resource': [
            {
                'identifier': [identifier(r)],
                'resource_relation_type': {
                    'id': f"{DATACITE}relationType/{r['relation_type']}",
                    'label': {'en': r['relation_type']},
                },
            }
            for r in dataset.get('related_identifier', [])
        ],
        'keyword': [text(k, language) for k in dataset.get('keyword', [])],
    }
    if 'type_id' in dataset:
        result['resource_type'] = {'id': dataset['type_id']['identifier'], 'label': {'en': dataset['type']}}
    if 'language' in dataset:
        iri = f"http://publications.europa.eu/resource/authority/language/{dataset['language'].upper()}"
        result['primary_language'] = {'id': iri, 'label': {'en': dataset['language']}}
    # a file distribution needs an address and a size, which exist only after the deposit
    files = [d for d in dataset['distribution'] if {'access_url', 'byte_size', 'license', 'format'} <= d.keys()]
    result['distribution'] = [
        {
            'title': [d['title']],
            'access_url': [d['access_url']],
            'format': {'label': {'en': d['format'][0]}},
            'byte_size': d['byte_size'],
            'licence': {'id': d['license'][0]['license_ref']},
        }
        for d in files
    ]
    return result
