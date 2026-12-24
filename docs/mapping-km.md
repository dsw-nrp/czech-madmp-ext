# Mapping: Czech NRP Knowledge Model → Czech maDMP profile

<!-- Generated from spec/fields.yaml by spec/build.py, do not edit. -->

The document template in this repository fills the profile from the knowledge model `dmp.eosc.cz:czech-nrp-km` (1.0.2).
It finds the answers by their `json.key` annotations. The names below are these keys; `…` stands for the questions
between them. An unanswered question leaves the field out: it never becomes an empty value.

## DCS fields

| Field | Knowledge model |
| --- | --- |
| `dmp.dmp_id` | (not a question) address of the project in the wizard |
| `dmp.title, created, modified, description` | (not a question) name, dates and description of the project |
| `dmp.language` | (not a question) language of the project, English if it has none |
| `dmp.contact` | contributor with the role Contact Person and an e-mail, else the first one with an e-mail, else the user who created the project |
| `dmp.contributor` | contributors: name, email, orcid, affiliation, roles (by label, the choices have no codes) |
| `dmp.ethical_issues_exist` | collections.isSensitiveDataCollection, isSubjectToEthicalReview: `yes` if any is yes, `no` if all are no, else `unknown` |
| `dmp.ethical_issues_description` | collections…typeOfSensitiveData, other exemption for special categories |
| `dmp.ethical_issues_report` | collections.isSubjectToEthicalReview.ethicalReviewLinkDocument (the first one) |
| `project.*` | projects: name, abstract, startDate, endDate, number (as `project_id`) |
| `funding.*` | projects.fundings: funder, grantId, status |
| `cost.*` | projects.costs: title, description, amount, currency |
| `dataset.dataset_id, alternate_identifier` | datasets.identifiers; the last one is always `urn:uuid:` with the UUID of the item, the identifier that stays the same |
| `dataset.title, description, language, issued` | datasets: name, description, language, issueDate |
| `dataset.is_reused` | `false` for datasets, `true` for hasPreexistingData.consideredData that are reused |
| `dataset.creator` | datasets.creatorsList |
| `dataset.type, keyword` | labels of datasets.type and keywords |
| `dataset.personal_data` | collections.isSensitiveDataCollection, isPersonalDataCollection; `yes` also for data that were anonymized later (see `identifiability`) |
| `dataset.sensitive_data` | collections.isSensitiveDataCollection; `no` if the only sensitive data are personal data of the category `standard` |
| `dataset.security_and_privacy` | collections…securityMeasures |
| `dataset.data_quality_assurance` | collections…usesQualityProcesses, monitoringIntegrityAfterCollection |
| `dataset.metadata` | metadataSpecifications: isStandardMetadata.identifier, language (else that of the plan), description; also standardProvenanceUsed |
| `dataset.preservation_statement` | preservationStrategies.isPreservationStatementDefined |
| `dataset.rights` | reuseRestrictions.dataRightsArrangement, and licences for which there is no address |
| `dataset.technical_resource` | collections…instruments, toolsForAccessReuse |
| `dataset.related_identifier` | datasets.qualifiedReferences; `References` if the relationship is not a DataCite relation type |
| `distribution.title, description, access_url, download_url` | distributions: name, description, accessUrl, downloadUrl |
| `distribution.data_access` | distributions.accessMode: open, shared → `restricted`, closed. Without an answer `closed`, and `restriction_explanation` says that the access has not been decided yet |
| `distribution.issued` | distributions.whenAvailable…exactStartDate, else datasets.issueDate |
| `distribution.available_until` | distributions.endDate |
| `distribution.byte_size` | distributions.isLargeVolume.estimatedVolumeGb (1 GB = 10⁹ bytes) |
| `distribution.format` | distributions.formats.name |
| `distribution.license` | distributions…licenses or the licence selector; `start_date` is the answer, else `issued`, else the day of the last change of the plan (DCS requires it) |
| `host.*` | dataStorageInfrastructures: name, description, availability, geographicalLocation, type, backupType, backupFrequency, supportsVersioning, pidSystems, certification |

## Added fields

| Field | Layer | Knowledge model |
| --- | --- | --- |
| `dmp.version` | OSTrails | (not a question) name of the latest version of the project |
| `project.acronym` | OSTrails | projects.acronym |
| `cost.type` | OSTrails | costs.allocation (labels joined with a semicolon) |
| `dataset.documentation` | OSTrails | documentationSpecifications.description, format |
| `dataset.target_audience` | OSTrails | reuseRestrictions.potentialDataUsers, other |
| `dataset.naming_convention` | OSTrails | organisationStrategies.fileNamingConvention.agreementOnFileNamingConvention |
| `distribution.conforms_to` | OSTrails | distributions.usedOntologies.url |
| `distribution.format_justification` | OSTrails | distributions.formats.isStandard.noStandardReason |
| `distribution.restriction_explanation` | OSTrails | distributions.whenAvailable.isEmbargoPeriod.reason, reuseRestrictions…businessReason, otherReason |
| `distribution.access_methods` | OSTrails | distributions.usedStandardProtocol, reuseRestrictions…isAccessProcessDefined.description |
| `dmp.conforms_to` | Czech | (constant) |
| `dmp.policy` | Czech | policies |
| `dmp.policy.title` | Czech | policies.name |
| `dmp.policy.description` | Czech | policies.description |
| `dmp.policy.url` | Czech | policies.url |
| `funding.funder_name` | Czech | projects.fundings.funder |
| `dataset.publisher` | Czech | datasets.willBePublished.publisher |
| `dataset.type_id` | Czech | datasets.type |
| `dataset.subject` | Czech | datasets.keywords |
| `dataset.time_reference` | Czech | collections.startDate, endDate, dateCreated; datasets.issueDate; distributions…exactStartDate |
| `dataset.personal_data_processing` | Czech | collections.isSensitiveDataCollection.isPersonalDataCollection |
| `dataset.personal_data_processing.purpose` | Czech | collections…isPersonalDataCollection.purpose |
| `dataset.personal_data_processing.legal_basis` | Czech | collections…underLegalBasis |
| `dataset.personal_data_processing.gdpr_category` | Czech | collections…categoryGdpr |
| `dataset.personal_data_processing.special_category` | Czech | collections…categoryGdpr.whichSpecial (by label, the choices have no codes) |
| `dataset.personal_data_processing.special_category_condition` | Czech | collections…categoryGdpr.specialCategoryGdprExemption |
| `dataset.personal_data_processing.identifiability` | Czech | collections…isFullyAnonymized, isPseudonymized |
| `dataset.personal_data_processing.controller` | Czech | collections…controllers.controller |
| `dataset.personal_data_processing.processor` | Czech | collections…dataProcessingAgreements.processor |
| `dataset.personal_data_processing.dpia_required` | Czech | collections…isDpiaRequired |
| `dataset.personal_data_processing.dpia_performed` | Czech | collections…isDpiaPerformedToPersonalData |
| `dataset.personal_data_processing.transfer_outside_eea` | Czech | collections…safeguards.isTransferOutsideEu |
| `dataset.personal_data_processing.safeguard` | Czech | collections…safeguards.safeguardsDescription |
| `dataset.ethics_review` | Czech | collections.isSubjectToEthicalReview |
| `dataset.ethics_review.committee` | Czech | collections.isSubjectToEthicalReview.ethicalCommitteeName |
| `dataset.ethics_review.approval_number` | Czech | collections.isSubjectToEthicalReview.ethicalCommitteeApprovalNumber |
| `dataset.ethics_review.report` | Czech | collections.isSubjectToEthicalReview.ethicalReviewLinkDocument |
| `dataset.location_restriction` | Czech | reuseRestrictions…isPrivacyReason.locationOfData |
| `dataset.minimum_retention_years` | Czech | preservationStrategies.usesLongTermStorageAfterProject.minimumLifeTime |

## Fields that the knowledge model cannot fill

The profile defines them and the template leaves them out. The [proposal](km-proposal.md) suggests the questions.

| Field | Layer | Missing in the knowledge model |
| --- | --- | --- |
| `dmp.license` | OSTrails | the licence of the plan |
| `dmp.rights` | OSTrails | rights to the plan |
| `dmp.data_access` | OSTrails | access to the plan |
| `cost.unit` | OSTrails | costs are asked only as an amount in a currency |
| `dataset.methodology` | OSTrails | only whether the documentation includes the methodology |
| `funding.programme` | Czech | programme and its code |
| `funding.call` | Czech | call and its code |
| `dataset.deposit` | Czech | repository, record and its state per dataset (see the proposal) |

## Knowledge model content that is not in the profile

The profile takes structured facts that some reader of the document uses. The rest stays in the plan and in its
human-readable documents.

| Content | Why not |
| --- | --- |
| Risks and mitigation plans | Read by the project team; no reader of the document processes them. |
| Communication channels, expertise and training | Read by the project team. |
| Project objectives and purposes of datasets | The abstract of the project covers them for other readers. |
| Project website | DCS has no place for it; no reader asked for it. |
| How costs are covered | Funders evaluate it in their own forms; DCS describes only the cost itself. |
| Processing environments and impact of a security incident | Security details should not travel with the plan. |
| Physical samples | Not datasets; DCS has no place for them. |
| Backup, archive and restore procedures | DCS `host` has the type and frequency; the rest are internal procedures. |
| Software packages and other outputs | DCS describes datasets only, and a reader cannot tell software among them. A topic for DCS 2.0. |
| Procedures for access requests and data access committees | The description is in `access_methods`; the steps belong to the repository. |
| Reasons for a DPIA, informing data subjects, consent forms | They belong to the DPIA and the consent documentation. |
| Reused data that were only considered | They are not part of the project; only the reused ones are in the document. |
| Answers about the planned approach without datasets | They describe intentions that no dataset can be linked to yet. |
