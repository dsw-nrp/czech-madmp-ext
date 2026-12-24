# Proposal: changes of the Czech NRP Knowledge Model

The profile has fields that the knowledge model `dmp.eosc.cz:czech-nrp-km` 1.0.2 cannot fill, or can fill only by guessing
from a label. This page proposes the changes. Nothing here has been changed in the knowledge model. The names of
`json.key` are suggestions.

## 1. Repository and record of a dataset (highest priority)

It connects the plan with the repositories of the National Repository Platform and fills `dataset.deposit`. Today the plan has only a
data storage infrastructure for a distribution, which can also be a disk at the institution.

Add to the list `datasets`, which gets the annotation `nrp.datasets`:

| Question | Type | `json.key` | Annotation `nrp.dataset` | Fills |
| --- | --- | --- | --- | --- |
| In which repository will the dataset be deposited? | integration (catalogue of repositories) | `repository` | `repository` | `deposit.repository` |
| Record in the repository | URL | `repositoryRecord` | `record` | `deposit.record_url`, and `record_id` (type `url`) until there is a persistent identifier |
| Persistent identifier of the published record | value | `repositoryPid` | `pid` | `deposit.record_id` |

The last two are written by the service that connects the plan with the repository, not by the researcher. The existing
questions `name` and `description` get the annotations `title` and `description`.

The state of the deposit follows from the answers: a repository only is `planned`, with a record it is `draft`, with a
persistent identifier it is `published`.

## 2. Programme, call and codes of projects

| Place | Question | Type | `json.key` | Fills |
| --- | --- | --- | --- | --- |
| `projects.fundings` | Funding programme | value | `programme` | `funding.programme.title` |
| `projects.fundings` | Code of the programme | value | `programmeCode` | `funding.programme.programme_id` |
| `projects.fundings` | Call | value | `call` | `funding.call.title` |
| `projects.fundings` | Code of the call | value | `callCode` | `funding.call.call_id` |
| `projects` | Is the project ID a code in IS VaVaI (CEP)? | options yes/no | `isCepCode` | `project_id.type` = `cep` |

Without the last question the template writes the type `other`, because the form of a code does not prove where it comes
from. An integration with the public data of IS VaVaI would replace all five questions by one; we have not checked
whether a suitable service exists.

## 3. Results in RIV

The list `datasets.identifiers` takes its types from FAIRsharing. Add a way to choose *RIV code*, for example an answer
before the integration question. It fills `alternate_identifier` with the type `riv`.

## 4. Codes for choices

The template recognizes these choices by their English label, so a correction of a label or a translation breaks the
export without a warning. Each choice should get `json.value`:

| `json.key` | Choices | Used for |
| --- | --- | --- |
| `roles` | 19 | `contributor.role`, and the choice of `contact` |
| `whichSpecial` | 7 | `personal_data_processing.special_category` |
| `safeguardsDescription` | 12 | `personal_data_processing.safeguard` |
| `allocation` | 15 | `cost.type` |
| `type` of a storage | 5 | `host.storage_type` |
| `monitoringIntegrityAfterCollection` | 2 | `data_quality_assurance` |

In `whichSpecial`, split *Political opinions, religious or ideological convictions or trade union membership* into three
choices. They are three categories in Article 9 of the GDPR, and the profile cannot tell which one was meant.

## 5. The plan itself

| Question | Type | `json.key` | Fills |
| --- | --- | --- | --- |
| Will the plan be public? | options (open, restricted, closed) | `planAccess` | `dmp.data_access` |
| Licence of the plan | integration (licences) | `planLicense` | `dmp.license` |
| Other rights to the plan | value | `planRights` | `dmp.rights` |

## 6. Smaller changes

| Place | Change | Fills |
| --- | --- | --- |
| `datasets` or `collections` | Text question about the methodology; today the plan says only whether the documentation includes it | `methodology` |
| `datasets.qualifiedReferences.relationship` | Choose from the DataCite relation types instead of free text; the template uses `References` if it does not recognize the text | `related_identifier.relation_type` |
| `dataProcessingAgreements.processor` | ROR integration, as for controllers | `processor.processor_id` |
| `datasets.keywords` | Say in the question that at least one keyword has to be from FORD, because CCMM requires it | `subject` |
| `datasets` | Question about the area that the data cover | CCMM `location`; needs a new field in the profile |
| `projects.costs` | Unit, if other units than money are needed (such as person-months) | `cost.unit` |

## Order

Parts 1 and 4 bring the most and do not add work for researchers: 1 is needed for the integration with repositories and
4 changes only annotations (except for the split choice). Parts 2 and 3 matter for reporting to IS VaVaI. The rest can wait.
