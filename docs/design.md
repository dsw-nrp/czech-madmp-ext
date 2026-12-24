# Design of the extension

Why the profile looks as it does, and what it taught us about extending the
[RDA DMP Common Standard](https://github.com/RDA-DMP-Common/RDA-DMP-Common-Standard) (DCS). The second part is meant as an
input to the discussion in [RDA issue 27](https://github.com/RDA-DMP-Common/RDA-DMP-Common-Standard/issues/27).

## Decisions

**Every document stays a DCS 1.3 document.** The profile only adds optional fields. It never renames, removes or
redefines anything in DCS, so a tool that knows only DCS reads the document and ignores the rest.

**Three layers.** DCS 1.3, then the 15 fields of the
[OSTrails application profile](https://docs.ostrails.eu/en/latest/commons/dmp/application-profile.html), then 14 Czech
fields. A field that OSTrails already has is taken from there and not defined again.

**Fields sit where they belong, with plain names.** `publisher` is in the dataset and `programme` in the funding, not in
a separate block at the end of the document. There are no prefixes such as `cz_publisher`. A reader finds a value where
it expects it, and a field that DCS adopts one day does not have to move.

**The document says which profiles it follows.** `dmp.conforms_to` lists their IRIs. A document lists a profile only if
it is valid against its schema, so a reader can rely on it.

**The JSON-LD context gives the names their meaning.** Each field has an IRI, from an existing vocabulary where one
fits (DCSO, DCAT, Dublin Core, DPV for data protection, DataCite), else ours. Reading the document as plain JSON needs no
knowledge of JSON-LD.

**New types of identifiers instead of new fields.** Codes of Czech projects and results (`cep`, `riv`) and organizations
(`ico`) are values of the `type` that DCS identifiers have. DCS leaves these types open.

**Two schemas.** The main one requires what DCS requires, because a plan is written gradually and must be exportable at
any time. The `ready` one says when a plan has enough for a repository and a CCMM draft.

**One definition.** Everything about a field is in [spec/fields.yaml](../spec/fields.yaml): type, meaning, term, consumer
and source in the knowledge model. The schemas, the context, the reference and constants of the document template are
generated from it, so they cannot disagree.

**A field needs a consumer.** Each Czech field names who uses it. What has no consumer stays out, and the
[mapping](mapping-km.md) lists it with the reason.

## Difference from OSTrails

OSTrails extends DCS 1.2, this profile DCS 1.3. DCS 1.3 renamed the access `shared` to `restricted`, and the schema of
OSTrails does not know the new value. A document with a `restricted` distribution is therefore not valid against today's
OSTrails schema, and the template does not declare OSTrails in it. The test checks that this is the only difference.
It disappears when OSTrails moves to DCS 1.3.

## What we learned about extending DCS

**What works today, without any change in DCS**

* JSON Schema `allOf` composes DCS with an extension. It works because the DCS schema does not forbid additional
  properties. It can add fields and tighten rules; it cannot rename a field, move it or allow a new value of a closed list.
* More extensions can be used in one document, each with its own schema, if they are written as additions.
* Open vocabularies, such as the types of identifiers, need no extension mechanism, only a shared list.

**What was difficult**

* **An extension published as a full copy cannot be composed.** The OSTrails schema contains the whole DCS 1.2, so it is
  tied to that version and its fields had to be written again here.
* **DCS has no place to declare a profile.** We had to add `conforms_to` ourselves. Each extension that solves this in its
  own way makes the declaration useless to a general reader.
* **Closed lists differ between versions.** The rename of one value broke compatibility with an extension that has
  nothing to do with it.
* **The same name has more meanings.** `type` and `license` mean different things in different objects. The context must
  therefore be scoped by object; a flat list of names with IRIs is not enough.
* **Two extensions may choose the same name.** Plain names cannot prevent it. The IRI in the context shows whether both
  mean the same thing, but for a plain JSON reader only documentation and coordination help.

**What DCS 2.0 could do**

1. Define `conforms_to` (or a similar field) at the level of `dmp` for the IRIs of the profiles used.
2. State the rules for an extension: it adds optional fields in place, does not change DCS, publishes a schema with only
   its additions, and a context with an IRI for each name.
3. State in the schema and the text that readers must ignore fields that they do not know, and should keep them when
   they pass the document on.
4. Publish an official context with stable IRIs for the DCS fields.
5. Keep a list of known extensions, so that the same need is not solved twice under two names.
6. Adopt fields that more extensions need. Candidates from this work: name of the funder, publisher, identified
   subjects, dates other than `issued`, software and other outputs.

Not proposed: a separate `extension` block, which takes fields away from the objects they describe, and prefixes in
names, which make each adoption by the standard a breaking change.
