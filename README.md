# Czech maDMP

*Machine-actionable data management plans for the Czech [National Repository Platform](https://www.eosc.cz/en/projects/national-repository-platform-for-research-data-os-i-nrp/national-repository-platform):
an extension of the [RDA DMP Common Standard](https://github.com/RDA-DMP-Common/RDA-DMP-Common-Standard) (DCS) 1.3, and a
document template that exports it from the [Data Stewardship Wizard](https://ds-wizard.org).*

Česky: [stručný souhrn](docs/souhrn.md)

The profile has three layers. Each document is valid DCS 1.3, and all added fields are optional.

| Layer | Adds |
| --- | --- |
| [RDA DCS 1.3](https://github.com/RDA-DMP-Common/RDA-DMP-Common-Standard) | the base |
| [OSTrails application profile](https://docs.ostrails.eu/en/latest/commons/dmp/application-profile.html) | 15 fields, such as the version and licence of the plan, documentation, methodology |
| Czech profile | 14 fields: funder name, programme and call, publisher, FORD subjects, dates, details of personal data and ethics, deposits in repositories |

```json
{
  "title": "Hourly concentrations of fine particles in ten towns",
  "subject": [{
    "title": "Environmental sciences",
    "classification_code": "10511",
    "uri": "https://vocabs.ccmm.cz/registry/codelist/SubjectCategory/10000/10500/10511",
    "scheme_uri": "https://vocabs.ccmm.cz/registry/codelist/SubjectCategory/"
  }],
  "deposit": [{
    "status": "draft",
    "repository": {"title": "Example Repository", "url": "https://repository.example.org"},
    "record_id": {"identifier": "abc12-3de45", "type": "other"}
  }]
}
```

## Documentation

| | |
| --- | --- |
| [Reference](docs/reference.md) | all added fields, objects and values |
| [Mapping from the knowledge model](docs/mapping-km.md) | which answers fill which field, and what is left out |
| [Mapping to CCMM 2.0](docs/mapping-ccmm.md) | how to prepare a metadata draft for a repository |
| [Design](docs/design.md) | decisions, and lessons for extending DCS |
| [Proposal for the knowledge model](docs/km-proposal.md) | questions that would fill the remaining fields |
| [Examples](examples) | [full](examples/full.json) and [minimal](examples/minimal.json) |

## Use

**Read a document.** Look for the IRI of the profile in `dmp.conforms_to`. Ignore the fields that you do not know.

**Validate a document.** Both schemas are self-contained JSON Schema 2020-12 files:

* [czech-madmp.schema.json](schema/czech-madmp.schema.json): DCS 1.3 and the added fields. Any plan should pass.
* [czech-madmp-ready.schema.json](schema/czech-madmp-ready.schema.json): also what a repository needs, such as a publisher,
  a FORD subject and the legal basis for personal data. A plan passes when it is complete.

**Export from the Wizard.** Import the document template `dmp.eosc.cz.czech-madmp` and create a document in the format
JSON. It needs the knowledge model `dmp.eosc.cz:czech-nrp-km` 1.0.2 or newer and Wizard 5.0 or newer (metamodel 19.0). DCS requires a contact
with an e-mail. If neither a contributor nor the owner of the project has one, the plan is exported too, but it does not
declare any profile, because it is not valid.

## Develop

[spec/fields.yaml](spec/fields.yaml) is the only place where fields are defined. After a change run
([uv](https://docs.astral.sh/uv/) is needed):

```shell
uv run spec/build.py             # generate schemas, context, reference and template constants
uv run spec/build.py --check     # fail if the generated files are not up to date
uv run tests/check.py            # check the examples, the rules and the CCMM draft
uv run tests/check.py FILE.json  # check a document, e.g. an exported one
```

The mapping from the knowledge model is in [src/mapping/madmp.j2](src/mapping/madmp.j2).

## Issues and Contributing

The profile and its document template for DSW are available as open-source via GitHub Repository [dsw-nrp/czech-madmp-ext](https://github.com/dsw-nrp/czech-madmp-ext), you can [report issues](https://github.com/dsw-nrp/czech-madmp-ext/issues) there and fork it for customizations or contributions.

## Maintainers

Responsible for the overall management and development of the profile and the document template.

* **Marek Suchánek**, ORCID: [0000-0001-7525-9218](https://orcid.org/0000-0001-7525-9218), *Czech Technical University in Prague*

## Contributors

* **Jana Martínková**, ORCID: [0000-0001-8575-6533](https://orcid.org/0000-0001-8575-6533), *Czech Technical University in Prague*

## Acknowledgements

| ![](https://dmp.eosc.cz/static/eu-msmt.svg) | This work is supported by the project National Repository Platform for Research Data no. [CZ.02.01.01/00/23_014/0008787](https://www.eosc.cz/en/projects/national-repository-platform-for-research-data-os-i-nrp/national-repository-platform). |
|-------------------------------------|---|

We use AI tools to develop and test this extension and document template.

## License

[Apache License 2.0](LICENSE). The schema of the RDA DMP Common Standard in [spec/dcs-1.3.schema.json](spec/dcs-1.3.schema.json),
also embedded in the generated schemas, is an unchanged copy under [the Unlicense](https://unlicense.org).

## Changelog

### 1.0.0

*Released*: 2026-12-29

* Profile that extends RDA DMP Common Standard 1.3 with 15 fields of the OSTrails application profile and 14 Czech fields
* JSON Schema of the profile, and a stricter one that says when a plan has enough for a repository
* JSON-LD context with an IRI for each field
* Document template that exports the profile as JSON, for the knowledge model `dmp.eosc.cz:czech-nrp-km` 1.0.2
* Documentation: reference of the fields, mapping from the knowledge model and to CCMM 2.0, design, proposal for the knowledge model, and a summary in Czech
* Examples and automatic checks of the profile and the CCMM draft
