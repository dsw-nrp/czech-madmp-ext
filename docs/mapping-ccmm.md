# Mapping: Czech maDMP profile → CCMM 2.0

A plan with the profile holds what is needed to prepare a draft of a
[CCMM 2.0](https://github.com/techlib/CCMM) metadata record for each dataset. A repository, or a service that connects
plans and repositories, creates the draft; the author completes it and the repository adds what only it knows.

This page is also code: [tests/ccmm.py](../tests/ccmm.py) builds the draft from [examples/full.json](../examples/full.json)
and the test validates it against the CCMM JSON schema. It is an illustration, not a production converter.

Names without a prefix are fields of `dmp.dataset[]`. **Bold** CCMM properties are required by CCMM.

## Dataset

| CCMM 2.0 | Czech maDMP profile | Layer | Note |
| --- | --- | --- | --- |
| **`title`** | `title` | DCS | |
| **`identifier`** | `dataset_id`, `alternate_identifier` | DCS | The `type` of DCS becomes the identifier scheme. A local `urn:uuid:` identifier is to be replaced by the PID from the repository. |
| **`description`** | `description` (Abstract), `methodology` (Methods), `documentation` (TechnicalInfo) | DCS, OSTrails | The language comes from `dmp.language`. |
| **`qualified_attribution`** | `creator` (role Creator), `publisher` (role Publisher) | DCS, Czech | DCS has no publisher. CCMM needs both roles. |
| **`publication_year`** | year of `issued` | DCS | |
| **`time_reference`** | `time_reference` | Czech | CCMM needs at least the date `Created`. DCS has only `issued`. |
| **`access_rights`** | `distribution.data_access` | DCS | The most open distribution decides: `open` → open access, `restricted` (`shared` before DCS 1.3) → restricted access, `closed` → metadata only access (COAR). With the date `Available` in the future it is embargoed access. |
| **`subject`** | `subject` | Czech | CCMM needs at least one FORD field. DCS has only words in `keyword`. |
| `keyword` | `keyword` | DCS | |
| `resource_type` | `type_id`, `type` | Czech, DCS | |
| `primary_language` | `language` | DCS | |
| `funding_reference` | `dmp.project.funding` | DCS, Czech | See below. |
| `related_resource` | `related_identifier` | DCS | Relation types of both are those of DataCite. |
| `distribution` | `distribution` | DCS | See below. |

## Metadata record (`metadata_identification`)

| CCMM 2.0 | Czech maDMP profile | Layer | Note |
| --- | --- | --- | --- |
| **`date_updated`** | `dmp.modified` | DCS | |
| **`conforms_to_standard`** | (constant) | | `https://model.ccmm.cz/research-data/2.0.0` |
| **`qualified_attribution`** | `dmp.contact` (role Data Manager) | DCS | |
| **`original_repository`** | `deposit.repository` | Czech | The plan knows the name and address. The repository adds its description and publisher. |

## Funding (`funding_reference`)

| CCMM 2.0 | Czech maDMP profile | Layer | Note |
| --- | --- | --- | --- |
| **`funder`** | `funding.funder_name`, `funder_id` | Czech, DCS | DCS has only the identifier. |
| `local_identifier` | `funding.grant_id` | DCS | |
| `award_title` | `project.title` | DCS | |
| `funding_program` | `funding.programme.programme_id` | Czech | CCMM wants an IRI here, so a code alone is not enough. |

## Downloadable distribution

| CCMM 2.0 | Czech maDMP profile | Layer | Note |
| --- | --- | --- | --- |
| **`title`** | `distribution.title` | DCS | |
| **`access_url`** | `distribution.access_url` | DCS | Usually exists only after the deposit. |
| **`format`** | `distribution.format` | DCS | Text in a plan, a code list entry in CCMM. |
| **`byte_size`** | `distribution.byte_size` | DCS | An estimate in a plan, the repository knows the real size. |
| **`licence`** | `distribution.license.license_ref` | DCS | |
| `conforms_to` | `distribution.conforms_to` | OSTrails | |

A draft therefore usually has no distributions until the files are uploaded. CCMM allows it.

## What CCMM has and the profile does not

| CCMM 2.0 | Why it is not in the profile |
| --- | --- |
| `location` | The knowledge model does not ask about it. The [proposal](km-proposal.md) suggests a question; the field would come with it. |
| `version`, `alternate_title`, `other_language` | Properties of a finished dataset. The author fills them in the repository. |
| Checksums and media types of files | The repository computes them from the files. |
| `generated_by` | Detailed provenance. The plan has only its parts: `technical_resource`, `methodology` and dates. |
| `validation_result` | Made by the catalogue when it validates the record. |
