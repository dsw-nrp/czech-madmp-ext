# Reference: Czech maDMP profile 1.0.0

<!-- Generated from spec/fields.yaml by spec/build.py, do not edit. -->

A document is a [DCS 1.3](https://github.com/RDA-DMP-Common/RDA-DMP-Common-Standard/tree/master/examples/JSON/JSON-schema/1.3) document. This page lists what may be added to it. All added fields are
optional; a document without them is still valid.

* Profile: `https://w3id.org/dmp-eosc-cz/madmp/1.0.0`
* Schema: [czech-madmp.schema.json](../schema/czech-madmp.schema.json) (it includes DCS 1.3)
* Stricter schema: [czech-madmp-ready.schema.json](../schema/czech-madmp-ready.schema.json)
* JSON-LD context: [context.jsonld](../schema/context.jsonld); the prefix `cz:` is `https://w3id.org/dmp-eosc-cz/madmp/ns#`

## Czech fields

| Field | Type | Description | Used by | Term | Example |
| --- | --- | --- | --- | --- | --- |
| `dmp.conforms_to` | list of uri | Profiles that the document follows. A document lists a profile only if it is valid against its schema. | every reader (which fields to expect) | `dcterms:conformsTo` | `["https://w3id.org/dmp-eosc-cz/madmp/1.0.0"]` |
| `dmp.policy` | list of [Policy](#policy) | Institutional, funder or national policies and procedures that apply | funder, evaluation | `cz:policy` |  |
| `funding.funder_name` | string | Name of the funder. DCS has only its identifier, and `funder_id` may be a mere name if the funder has none. | CRIS, repository, funder | `foaf:name` | `"Technologická agentura České republiky"` |
| `funding.programme` | [Programme](#programme) | Funding programme | CRIS, funder | `cz:programme` |  |
| `funding.call` | [Call](#call) | Call for proposals | CRIS, funder | `cz:call` |  |
| `dataset.publisher` | [Publisher](#publisher) | Organization responsible for making the dataset available | repository, NMA | `dcterms:publisher` |  |
| `dataset.type_id` | [Identifier](#identifier) | Identifier of the resource type whose label is in DCS `type`, from the COAR Resource Types | repository, NMA | `dcterms:type` | `{"identifier": "http://purl.org/coar/resource_type/c_ddb1", "type": "coar"}` |
| `dataset.subject` | list of [Subject](#subject) | Fields of research, at least one from OECD FORD (Frascati). The labels are repeated in DCS `keyword` for readers that do not know this field. | repository, NMA, CRIS | `dcterms:subject` |  |
| `dataset.time_reference` | list of [TimeReference](#timereference) | Dates in the life of the dataset. DCS has only `issued`. | repository, NMA | `cz:time_reference` |  |
| `dataset.personal_data_processing` | [PersonalDataProcessing](#personaldataprocessing) | Details behind DCS `personal_data` | data protection officer, repository, evaluation | `cz:personal_data_processing` |  |
| `dataset.ethics_review` | list of [EthicsReview](#ethicsreview) | Ethics committee reviews that cover the dataset. DCS has ethical issues only for the whole plan. | ethics committee, funder, repository | `cz:ethics_review` |  |
| `dataset.location_restriction` | [LocationRestriction](#locationrestriction) | Where the data may be stored | repository (whether it may take the data) | `cz:location_restriction` | `"eu"` |
| `dataset.minimum_retention_years` | integer | How many years the dataset is kept at least after the project ends | repository, funder | `cz:minimum_retention_years` | `10` |
| `dataset.deposit` | list of [Deposit](#deposit) | Target repositories and the records there | services that connect plans and repositories of the National Repository Platform | `cz:deposit` |  |

## OSTrails fields

Names, types and meaning come from the [OSTrails application profile](https://github.com/OSTrails/ostrails-madmp-ap), which has the
binding definitions; the texts here are short summaries. OSTrails has no IRIs for its fields. The `cz:` terms are
a stand-in until it does.

| Field | Type | Summary | Term |
| --- | --- | --- | --- |
| `dmp.version` | string | Version of the plan | `schema:version` |
| `dmp.license` | License (DCS) | Licence of the plan itself | `dcterms:license` |
| `dmp.rights` | string | Rights statement of the plan itself | `dcterms:rights` |
| `dmp.data_access` | DataAccess (DCS) | Access to the plan itself | `dcso:dataAccess` |
| `project.acronym` | string | Acronym of the project | `cz:acronym` |
| `cost.unit` | string | Unit of the cost | `cz:unit` |
| `cost.type` | string | Type of the cost | `dcterms:type` |
| `dataset.documentation` | string | Documentation of the dataset | `cz:documentation` |
| `dataset.methodology` | string | How the data are collected or produced | `cz:methodology` |
| `dataset.target_audience` | string | Who the dataset is for | `dcterms:audience` |
| `dataset.naming_convention` | string | How the files are named | `cz:naming_convention` |
| `distribution.conforms_to` | list of uri | Standards and specifications the distribution follows | `dcterms:conformsTo` |
| `distribution.format_justification` | string | Why this format | `cz:format_justification` |
| `distribution.restriction_explanation` | string | Why the access is restricted | `cz:restriction_explanation` |
| `distribution.access_methods` | string | How to get to the data | `cz:access_methods` |

## Objects

### Identifier

An identifier and its type, as everywhere in DCS.

| Property | Type | Required | Description | Term | Example |
| --- | --- | --- | --- | --- | --- |
| `identifier` | string | yes | The identifier | `dcterms:identifier` | `"https://ror.org/03kqpb082"` |
| `type` | string | yes | Type of the identifier, e.g. ror, ico, url, doi, handle, other | `dcso:identifierType` | `"ror"` |

### Policy

A policy or procedure that applies to the project.

| Property | Type | Required | Description | Term | Example |
| --- | --- | --- | --- | --- | --- |
| `title` | string | yes | Name of the policy | `dcterms:title` | `"Research data policy of Example University"` |
| `description` | string |  | What it says about data management | `dcterms:description` |  |
| `url` | uri |  | Where to read it | `dcso:url` | `"https://example.org/policy"` |

### Programme

A funding programme.

| Property | Type | Required | Description | Term | Example |
| --- | --- | --- | --- | --- | --- |
| `title` | string | yes | Name of the programme | `dcterms:title` | `"Environment for Life"` |
| `programme_id` | [Identifier](#identifier) |  | Code or IRI of the programme | `cz:programme_id` |  |

### Call

A call for proposals.

| Property | Type | Required | Description | Term | Example |
| --- | --- | --- | --- | --- | --- |
| `title` | string | yes | Name of the call | `dcterms:title` | `"5th public call"` |
| `call_id` | [Identifier](#identifier) |  | Code or IRI of the call | `cz:call_id` |  |

### Publisher

The organization that makes the dataset available.

| Property | Type | Required | Description | Term | Example |
| --- | --- | --- | --- | --- | --- |
| `name` | string | yes | Name of the organization | `foaf:name` | `"Czech Technical University in Prague"` |
| `publisher_id` | [Identifier](#identifier) |  | Identifier of the organization, preferably a ROR ID | `cz:publisher_id` |  |

### Subject

A field of research or another classification entry.

| Property | Type | Required | Description | Term | Example |
| --- | --- | --- | --- | --- | --- |
| `title` | string | yes | Label of the field | `dcterms:title` | `"Environmental sciences"` |
| `classification_code` | string |  | Code in the scheme | `cz:classification_code` | `"10511"` |
| `uri` | uri |  | IRI of the field | `cz:uri` | `"https://vocabs.ccmm.cz/registry/codelist/SubjectCategory/10000/10500/10511"` |
| `scheme_uri` | uri |  | IRI of the scheme | `cz:scheme_uri` | `"https://vocabs.ccmm.cz/registry/codelist/SubjectCategory/"` |

### TimeReference

A date (`date`) or an interval (`start` and `end`) in the life of the dataset.

| Property | Type | Required | Description | Term | Example |
| --- | --- | --- | --- | --- | --- |
| `date_type` | [DateType](#datetype) | yes | What happened then | `cz:date_type` | `"Collected"` |
| `date` | date |  | The day | `cz:date` | `"2027-06-30"` |
| `start` | date |  | First day of the interval | `dcso:start` | `"2026-04-01"` |
| `end` | date |  | Last day of the interval | `dcso:end` | `"2027-03-31"` |

Exactly one of: `date`, or `start` and `end`.

### PersonalDataProcessing

How the personal data in the dataset are processed.

| Property | Type | Required | Description | Term | Example |
| --- | --- | --- | --- | --- | --- |
| `purpose` | string |  | Purpose of the processing | `dpv:hasPurpose` |  |
| `legal_basis` | [LegalBasis](#legalbasis) |  | Legal basis of the processing | `dpv:hasLegalBasis` | `"public_interest"` |
| `gdpr_category` | [GdprCategory](#gdprcategory) |  | Whether special categories are processed | `cz:gdpr_category` | `"standard"` |
| `special_category` | list of [SpecialCategory](#specialcategory) |  | Which special categories | `cz:special_category` | `["health"]` |
| `special_category_condition` | [SpecialCategoryCondition](#specialcategorycondition) |  | Condition for special categories | `cz:special_category_condition` | `"research"` |
| `identifiability` | [Identifiability](#identifiability) |  | Level of identifiability of the stored data | `cz:identifiability` | `"pseudonymous"` |
| `controller` | list of [Controller](#controller) |  | Data controllers | `dpv:hasDataController` |  |
| `processor` | list of [Processor](#processor) |  | Data processors | `dpv:hasDataProcessor` |  |
| `dpia_required` | Booleanish (DCS) |  | Whether a data protection impact assessment is needed | `cz:dpia_required` | `"yes"` |
| `dpia_performed` | Booleanish (DCS) |  | Whether it was carried out | `cz:dpia_performed` | `"no"` |
| `transfer_outside_eea` | Booleanish (DCS) |  | Whether the data are transferred outside the EU/EEA | `cz:transfer_outside_eea` | `"no"` |
| `safeguard` | list of string |  | Technical and organizational safeguards | `cz:safeguard` |  |

### Controller

A data controller.

| Property | Type | Required | Description | Term | Example |
| --- | --- | --- | --- | --- | --- |
| `name` | string | yes | Name of the controller | `foaf:name` |  |
| `controller_id` | [Identifier](#identifier) |  | Identifier of the controller | `cz:controller_id` |  |

### Processor

A data processor.

| Property | Type | Required | Description | Term | Example |
| --- | --- | --- | --- | --- | --- |
| `name` | string | yes | Name of the processor | `foaf:name` |  |
| `processor_id` | [Identifier](#identifier) |  | Identifier of the processor | `cz:processor_id` |  |

### EthicsReview

A review by an ethics committee that covers the dataset.

| Property | Type | Required | Description | Term | Example |
| --- | --- | --- | --- | --- | --- |
| `committee` | string |  | Name of the ethics committee | `cz:committee` |  |
| `approval_number` | string |  | Number of the approval | `cz:approval_number` | `"EC-2026-001"` |
| `report` | uri |  | Link to the decision | `cz:report` |  |

### Deposit

A deposit of the dataset in a repository; written by the plan, updated by the services that connect plans and repositories.

| Property | Type | Required | Description | Term | Example |
| --- | --- | --- | --- | --- | --- |
| `status` | [DepositStatus](#depositstatus) | yes | State of the deposit | `cz:status` | `"draft"` |
| `repository` | [Repository](#repository) | yes | The target repository | `cz:repository` |  |
| `record_id` | [Identifier](#identifier) |  | Identifier of the draft or published record in the repository | `cz:record_id` |  |
| `record_url` | uri |  | Address of the record | `cz:record_url` | `"https://repository.example.org/records/abc12-3de45"` |

### Repository

A repository; the same description as in DCS `host`, reduced to what identifies it.

| Property | Type | Required | Description | Term | Example |
| --- | --- | --- | --- | --- | --- |
| `title` | string | yes | Name of the repository | `dcterms:title` | `"Example Repository"` |
| `url` | uri |  | Homepage | `dcso:url` | `"https://repository.example.org"` |
| `repository_id` | list of [Identifier](#identifier) |  | Identifiers of the repository, e.g. from re3data or FAIRsharing | `cz:repository_id` |  |

## Values

### DateType

Kind of date, from the DataCite dateType list.

| Value | Meaning | Term |
| --- | --- | --- |
| `Created` | The data were created | `datacite:dateType/Created` |
| `Collected` | The data were collected (usually an interval) | `datacite:dateType/Collected` |
| `Issued` | The dataset was or will be published | `datacite:dateType/Issued` |
| `Available` | The dataset becomes accessible, e.g. at the end of an embargo | `datacite:dateType/Available` |
| `Updated` | The dataset was updated | `datacite:dateType/Updated` |
| `Valid` | The data are valid | `datacite:dateType/Valid` |

### LegalBasis

Lawfulness of processing, GDPR Article 6(1).

| Value | Meaning | Term |
| --- | --- | --- |
| `consent` | Article 6(1)(a): the data subject gave consent | `gdpr:A6-1-a` |
| `contract` | Article 6(1)(b): performance of a contract | `gdpr:A6-1-b` |
| `legal_obligation` | Article 6(1)(c): compliance with a legal obligation | `gdpr:A6-1-c` |
| `vital_interests` | Article 6(1)(d): protection of vital interests | `gdpr:A6-1-d` |
| `public_interest` | Article 6(1)(e): task in the public interest or official authority | `gdpr:A6-1-e` |
| `legitimate_interests` | Article 6(1)(f): legitimate interests | `gdpr:A6-1-f` |

### SpecialCategoryCondition

Condition that allows processing special categories, GDPR Article 9(2).

| Value | Meaning | Term |
| --- | --- | --- |
| `explicit_consent` | Article 9(2)(a) | `gdpr:A9-2-a` |
| `employment_social_security` | Article 9(2)(b) | `gdpr:A9-2-b` |
| `vital_interests` | Article 9(2)(c) | `gdpr:A9-2-c` |
| `not_for_profit_body` | Article 9(2)(d) | `gdpr:A9-2-d` |
| `made_public` | Article 9(2)(e) | `gdpr:A9-2-e` |
| `legal_claims` | Article 9(2)(f) | `gdpr:A9-2-f` |
| `substantial_public_interest` | Article 9(2)(g) | `gdpr:A9-2-g` |
| `health_care` | Article 9(2)(h) | `gdpr:A9-2-h` |
| `public_health` | Article 9(2)(i) | `gdpr:A9-2-i` |
| `research` | Article 9(2)(j): archiving in the public interest, research or statistics | `gdpr:A9-2-j` |

### GdprCategory

Whether the personal data belong to the special categories.

| Value | Meaning | Term |
| --- | --- | --- |
| `standard` | No special categories and no data on criminal convictions |  |
| `special` | Special categories (Article 9) or criminal convictions and offences (Article 10) |  |

### SpecialCategory

Special categories of personal data, GDPR Articles 9(1) and 10.

| Value | Meaning | Term |
| --- | --- | --- |
| `racial_or_ethnic_origin` | Racial or ethnic origin |  |
| `political_opinions` | Political opinions |  |
| `religious_or_philosophical_beliefs` | Religious or philosophical beliefs |  |
| `trade_union_membership` | Trade union membership |  |
| `genetic` | Genetic data |  |
| `biometric` | Biometric data used to identify a person |  |
| `health` | Data concerning health |  |
| `sex_life_or_sexual_orientation` | Sex life or sexual orientation |  |
| `criminal_convictions` | Criminal convictions and offences (Article 10) |  |

### Identifiability

How far persons can be identified in the stored data.

| Value | Meaning | Term |
| --- | --- | --- |
| `anonymous` | Fully anonymized; persons can no longer be identified. `personal_data` stays `yes`, because personal data were collected |  |
| `pseudonymous` | Pseudonymized; identification needs additional information kept apart |  |
| `identifiable` | Persons can be identified |  |

### LocationRestriction

Where the data may be stored.

| Value | Meaning | Term |
| --- | --- | --- |
| `none` | No restriction |  |
| `eu` | The data must stay in the EU |  |
| `country` | The data must stay in the country |  |
| `institution` | The data must stay in the institution |  |

### DepositStatus

State of the deposit in a repository.

| Value | Meaning | Term |
| --- | --- | --- |
| `planned` | The repository is chosen and nothing is there yet |  |
| `draft` | A draft record exists |  |
| `published` | The record is published |  |

## Identifier types

DCS lets a profile choose the values of `type` in its identifiers. Use these for Czech identifiers; they need no
new field. The examples show only the shape.

| Type | Meaning | Where | Example |
| --- | --- | --- | --- |
| `cep` | Project code in the Czech information system on research and development (IS VaVaI, part CEP) | `project.project_id`, `funding.grant_id` | `SS00000000` |
| `riv` | Result code in the Czech information system on research and development (IS VaVaI, part RIV) | `dataset.alternate_identifier`, `dmp.related_identifier`, `dataset.related_identifier` | `RIV/00000000:_____/27:00000000` |
| `ico` | Czech registration number of an organization (IČO), for organizations without a ROR ID | `affiliation_id`, `funder_id`, `publisher_id`, `controller_id`, `processor_id` | `00000000` |

## Ready for a repository

`https://w3id.org/dmp-eosc-cz/madmp/1.0.0/ready` is the same profile with stricter rules. A document that passes has what a repository needs to
prepare a draft record and what [CCMM needs](mapping-ccmm.md). The rules for a dataset do not apply to reused
datasets (`is_reused: true`).

| Object | Rule |
| --- | --- |
| `dmp` | `conforms_to` lists this profile |
| `dmp` | at least one `project`, and each of its `funding` entries has `funder_name` |
| `dataset` | `description`, `issued` and at least one `creator` |
| `dataset` | a `publisher`, unless all the distributions are `closed` (the dataset will not be published) |
| `dataset` | at least one `subject` from FORD with its code and IRI |
| `dataset` | a `time_reference` of the type `Created` |
| `dataset` | `personal_data` and `sensitive_data` are answered (not `unknown`) |
| `dataset` | with personal data, `personal_data_processing` with `legal_basis`, and at least one `controller` unless the stored data are `anonymous` |
| `dataset` | at least one `distribution`; an open one has a `license`, another one has `restriction_explanation` |
| `dataset` | a `deposit` in the state `draft` or `published` has `record_id` |
