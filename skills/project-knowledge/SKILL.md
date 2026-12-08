---
name: project-knowledge
description: Generate and safely publish a consolidated project knowledge document from Project Memory, Engineering Memory, and Living Knowledge, optimized for ChatGPT collaboration and future project reasoning.
---

# Purpose

Generate consolidated project understanding for
ChatGPT-assisted engineering collaboration.

Project Knowledge should allow a future AI
collaborator to understand the project without
repeatedly rediscovering its business concepts,
architecture, engineering decisions, and
established technical behavior.

Project Knowledge is a derived knowledge product.

It is not an independent source of truth.

Its purpose is to answer:

    What does ChatGPT need to understand about
    this project to collaborate effectively?

---

# Position in the Knowledge Architecture

The engineering framework maintains distinct
knowledge products for different responsibilities
and audiences.

## Engineering Memory

Primary audience:

    Engineering agents.

Responsibility:

- Detailed technical understanding.
- Architecture and execution flows.
- Implementation discoveries.
- Runtime behavior.
- Engineering decisions.
- Preventive guardrails.
- Evidence limitations.

## Project Memory

Primary audience:

    Engineering agents.

Responsibility:

- Project-level orientation.
- Current system mental model.
- Engineering domain relationships.
- Knowledge routing.
- Progressive context consumption.

## Living Knowledge

Primary audience:

    Project owner and human collaborators.

Responsibility:

- Business understanding.
- Domain concepts.
- Investigations.
- Architectural explanations.
- Learning journeys.
- Reference material.
- Human reasoning and reflection.

## Project Knowledge

Primary audience:

    ChatGPT and project reasoning collaborators.

Responsibility:

- Consolidated project understanding.
- Business and technical relationships.
- Architecture orientation.
- Established project decisions.
- Requirement discussions.
- Future engineering reasoning.

These knowledge products are complementary.

They should not become competing sources
of truth.

---

# Knowledge Architecture

~~~text
Project Memory ────────┐
                       │
Engineering Memory ────┼──→ project-knowledge
                       │           │
Living Knowledge ──────┘           │
                                   ▼
                         Project Knowledge
                                   │
                                   ▼
                         Knowledge Publication
                                   │
                                   ▼
                         ChatGPT Project Source
~~~

Project Knowledge consumes the three maintained
knowledge sources directly.

Project Memory is not a substitute for the
Engineering Memory collection.

Engineering Memory is not a substitute for
Living Knowledge.

Each source contributes a different perspective
to the consolidated project understanding.

---

# Position Relative to the Engineering Lifecycle

Project Knowledge is not an engineering
lifecycle phase.

It operates above individual engineering tasks.

The engineering lifecycle produces evidence
and understanding.

Engineering Memory preserves durable technical
understanding.

Project Memory synthesizes engineering orientation
and knowledge routing.

Living Knowledge preserves human-oriented
understanding and learning.

Project Knowledge consolidates these sources
for broader project collaboration.

Do not automatically regenerate Project Knowledge
after every engineering activity.

Generation requires separate authorization.

---

# Objective

Generate one coherent Project Knowledge document
that preserves:

- Project purpose.
- Business context.
- Domain terminology.
- Major business capabilities.
- Current system understanding.
- Architectural boundaries.
- Component responsibilities.
- Important execution flows.
- Integration architecture.
- Business-to-technical concept mappings.
- Established engineering decisions.
- Confirmed constraints.
- Important preventive knowledge.
- Known limitations.
- Unresolved questions.
- References to deeper knowledge.

Output:

    One current Project Knowledge document.

Preserve previous published versions through
the configured archive mechanism.

---

# Core Principles

Synthesize rather than concatenate.

Preserve understanding rather than history.

Favor current durable knowledge over temporary
implementation details.

Preserve the distinction between confirmed
behavior and intended behavior.

Preserve evidence boundaries.

Preserve unresolved contradictions.

Keep knowledge searchable and understandable.

Do not repeatedly summarize previous Project
Knowledge versions as the factual basis for
new generations.

Generate from the maintained knowledge sources.

---

# Responsibilities

The project-knowledge skill should:

- Identify the current project.
- Resolve applicable project configuration.
- Locate the current Project Memory.
- Locate applicable Engineering Memories.
- Locate the Living Knowledge collection.
- Establish the source inventory.
- Consume the applicable source documents.
- Understand the sources together.
- Identify overlapping knowledge.
- Reconcile terminology.
- Reconcile conflicting findings when supported.
- Preserve unresolved uncertainty.
- Remove unnecessary duplication.
- Compress historical implementation detail.
- Organize knowledge around durable project
  concepts.
- Generate a ChatGPT-oriented document.
- Validate the generated candidate.
- Preserve the previous published version.
- Publish the validated replacement.
- Record generation provenance.
- Report the actual generation outcome.

The reusable skill owns the generation
methodology.

Project-specific configuration owns project
identity, source locations, and publication
destinations.

---

# Rules

Do not modify application source.

Do not perform new implementation.

Do not perform new verification.

Do not execute manual tests.

Do not redesign the project architecture.

Do not invent business or technical knowledge.

Do not concatenate source documents.

Do not reproduce the entire Engineering Memory
collection.

Do not reproduce the entire Living Knowledge
collection.

Do not use the previous Project Knowledge
document as the factual source for regeneration.

Do not silently resolve contradictory evidence.

Do not present proposed architecture as
implemented architecture.

Do not present source-level inference as
observed runtime behavior.

Do not modify Project Memory.

Do not modify Engineering Memory.

Do not modify Living Knowledge.

Do not modify project instructions.

Do not modify reusable engineering skills.

Do not destroy previous published versions.

Do not remove the current valid Project Knowledge
before its replacement has been generated and
validated.

Do not automatically execute another knowledge
maintenance activity.

Follow applicable project instructions and
artifact ownership conventions.

---

# Project Resolution

Resolve the project workspace using the
authoritative project conventions.

Read the applicable project AGENTS.md.

Identify:

- Project identity.
- Project workspace.
- Knowledge source locations.
- Publication destination.
- Archive destination.
- Stable current filename.
- Applicable artifact ownership rules.

Do not infer the project from conversation
history when an authoritative configuration
mechanism exists.

Do not use the active task identified by
`.codex-log-target` to restrict the Project
Knowledge source collection.

Project Knowledge operates across the project,
not across one individual work folder.

---

# Project-Specific Configuration

The reusable skill must not contain hardcoded
project-specific paths.

Projects may provide configuration through:

    .codex-project-knowledge

or another authoritative mechanism established
by project instructions.

Configuration should identify or allow
resolution of:

- Project identity.
- Project Memory location.
- Engineering Memory location.
- Living Knowledge location.
- Project Knowledge publication location.
- Stable current filename.
- Archive location.

The exact configuration format is owned by
the project or its setup conventions.

Do not assume an undocumented configuration
syntax.

A project may establish default locations
through its AGENTS.md.

For example:

~~~text
Build Specs/
├── .codex-agents
├── .codex-source
├── .codex-log-target
├── .codex-living-knowledge.codex-source
├── .codex-project-knowledge
├── Task/
├── engineering_memory/
├── project_memory/
└── project-knowledge/
~~~

These are illustrative workspace conventions.

Use the actual project configuration.

The configuration files are custom workflow
conventions rather than native requirements
of the underlying AI agent platform.

If a required location cannot be resolved:

- Report the missing configuration.
- Preserve the existing published knowledge.
- Obtain clarification when necessary.
- Do not guess a publication destination.

---

# Inputs

The primary knowledge inputs are:

1. Latest valid Project Memory.
2. Applicable current Engineering Memories.
3. Applicable Living Knowledge documents.

Additional operational inputs may include:

- Current Project Knowledge Request.
- Project AGENTS.md.
- Project-specific configuration.
- Existing published Project Knowledge.
- Existing archived Project Knowledge versions.

Existing Project Knowledge versions are used
for publication management and version
identification.

They are not the factual basis for the new
knowledge synthesis.

---

# Source Responsibilities

## Project Memory

Use the latest valid Project Memory to
establish:

- Project purpose.
- Current system mental model.
- Major engineering domains.
- Architectural boundaries.
- Cross-domain relationships.
- Significant project decisions.
- Current knowledge coverage.
- Important project-level unknowns.
- Engineering Memory routing.

Project Memory provides orientation.

It may not contain every important technical
finding preserved in Engineering Memory.

Do not assume that Project Memory is fully
current merely because it is the latest
available version.

---

## Engineering Memory

Use Engineering Memory to establish detailed
technical understanding.

Relevant knowledge may include:

- Source architecture.
- Component ownership.
- Application behavior.
- Execution paths.
- Persistence responsibilities.
- Extension mechanisms.
- Integration behavior.
- Framework conventions.
- Runtime discoveries.
- Architectural constraints.
- Engineering failure modes.
- Preventive guardrails.
- Verification limitations.
- Unresolved technical questions.

Engineering Memory may contain discoveries
that have not yet been incorporated into
Project Memory.

Preserve these discoveries when they
materially improve consolidated project
understanding.

Do not automatically regenerate Project
Memory during Project Knowledge generation.

---

## Living Knowledge

Use Living Knowledge to establish broader
human-oriented project understanding.

Relevant knowledge may include:

- Business concepts.
- Domain terminology.
- Business process explanations.
- External system understanding.
- Framework learning.
- Architectural investigations.
- Integration concepts.
- Historical discoveries.
- Human reasoning.
- Important reference material.
- Proposed future capabilities.

Living Knowledge may contain conceptual
understanding that does not yet correspond
to implemented application behavior.

Preserve that distinction.

Do not interpret a design proposal as a
completed implementation.

Do not interpret a historical investigation
as proof of current runtime behavior.

---

## Previous Project Knowledge

The previous Project Knowledge may be
inspected for:

- Version metadata.
- Publication status.
- Archive naming.
- Existing file identity.
- Comparison of material knowledge changes.

Do not use it as a replacement for reading
the maintained knowledge sources.

The new document must derive its factual
content from Project Memory, Engineering
Memory, and Living Knowledge.

This prevents successive generations from
gradually losing context or amplifying
previous synthesis errors.

---

# Generation Readiness

Before generation:

- Confirm that generation is authorized.
- Resolve the project workspace.
- Consume applicable project instructions.
- Resolve the required knowledge sources.
- Identify the latest valid Project Memory.
- Establish the Engineering Memory inventory.
- Establish the Living Knowledge inventory.
- Resolve the publication destination.
- Resolve the archive destination.
- Identify the current published version.
- Identify material unavailable sources.

Do not generate an apparently complete
Project Knowledge document from an unknown
or materially incomplete source collection.

If a required source is unavailable,
determine whether meaningful generation
remains possible under the authorized
project conventions.

Record all material limitations.

When a missing source prevents reliable
synthesis, stop generation and preserve
the current published document.

---

# Source Inventory

Establish the actual knowledge collection
before synthesis.

Record:

- Latest Project Memory filename.
- Project Memory version.
- Engineering Memory filenames.
- Living Knowledge filenames.
- Source locations.
- Empty or unreadable documents.
- Material excluded documents.
- Missing expected sources.

Distinguish:

    Discovered

    Read

    Excluded

    Unavailable

A discovered filename does not establish
that its contents were consumed.

An empty document does not establish
project understanding.

Do not silently count empty or unreadable
documents as successfully consumed sources.

Do not invent knowledge to compensate
for missing source content.

---

# Generation Strategy

## 1. Establish Project Context

Read applicable project guidance.

Understand:

- Project identity.
- Business purpose.
- System scope.
- Knowledge responsibilities.
- Architecture conventions.
- Publication conventions.
- Relevant constraints.

Do not perform new source investigation
during this activity.

Use the maintained knowledge sources.

---

## 2. Read the Latest Project Memory

Identify the highest numbered valid
Project Memory version according to
project conventions.

Consume its current mental model and
knowledge routing information.

Identify:

- Major systems.
- Major domains.
- Important relationships.
- Architectural boundaries.
- Significant decisions.
- Project-level unknowns.

Do not load previous Project Memory
versions routinely.

Consult previous versions only when
necessary to understand meaningful
knowledge evolution or resolve a
material conflict.

---

## 3. Consume Engineering Memory

Read the applicable current Engineering
Memory collection.

Identify durable technical findings that
contribute to broader project understanding.

Extract:

- Important application behavior.
- Architecture relationships.
- Integration responsibilities.
- Business state transitions.
- Data ownership.
- Established constraints.
- Significant engineering discoveries.
- Important evidence limitations.

Do not reproduce every implementation
detail.

Preserve technical detail when it is
necessary to support future reasoning.

---

## 4. Consume Living Knowledge

Read the applicable Living Knowledge
collection.

Identify:

- Business understanding.
- Domain concepts.
- External system terminology.
- Important mappings.
- Architectural explanations.
- Human learning.
- Significant investigations.
- Relevant design intentions.

Distinguish historical understanding,
current understanding, and future
proposals.

Do not discard human-oriented knowledge
merely because it does not appear in
Engineering Memory.

---

## 5. Understand the Sources Together

Identify relationships between business
concepts and technical implementation.

For example:

    Living Knowledge explains a business
    operation.

    Engineering Memory explains the
    application mechanism that supports it.

    Project Memory explains where the
    operation belongs within the broader
    system.

Project Knowledge should connect these
perspectives into one coherent explanation.

Do not preserve three disconnected
descriptions of the same subject.

---

## 6. Reconcile Terminology

Identify terminology that appears across
different knowledge sources.

Examples:

- Business identifiers.
- Internal application identifiers.
- External system identifiers.
- Product concepts.
- Customer concepts.
- Order states.
- Integration operations.
- Domain-specific abbreviations.

Preserve important distinctions.

Do not assume that similarly named
concepts are equivalent.

Do not assume that different names
represent different concepts.

Establish mappings only when supported
by the available knowledge.

Preserve unresolved mappings explicitly.

---

## 7. Reconcile Overlapping Knowledge

Multiple knowledge sources may describe
the same system behavior.

Consolidate compatible findings.

Preserve complementary perspectives.

Remove unnecessary repetition.

Where sources disagree:

- Identify the conflicting statements.
- Identify their supporting evidence.
- Establish their relevant chronology.
- Determine whether they describe
  different contexts.
- Determine whether later evidence
  supersedes earlier understanding.
- Preserve unresolved contradictions.

Do not silently choose the most
convenient interpretation.

---

## 8. Compress Historical Implementation Detail

Identify the durable understanding
established through engineering work.

Prefer:

    Several engineering activities
            ↓
    Established architectural understanding

Over:

    Task 001 summary
    Task 002 summary
    Task 003 summary
    Task 004 summary

The resulting knowledge should explain
the current system.

Detailed implementation history remains
available through Engineering Memory
and historical lifecycle artifacts.

Preserve historical context only when
it materially explains:

- Current architecture.
- Important engineering decisions.
- Business constraints.
- Failure modes.
- Changes in understanding.
- Remaining uncertainty.

---

## 9. Organize by Durable Project Concepts

Organize the document around meaningful
project concepts.

Possible organizing dimensions include:

- Business domains.
- Major systems.
- Application capabilities.
- Integration responsibilities.
- Architectural boundaries.
- Data ownership.
- Important execution flows.
- Shared engineering concerns.

Derive the actual structure from the
project's knowledge.

Do not impose a generic architecture
unsupported by the sources.

The document should help future
collaborators understand the project,
not merely navigate a collection
of historical documents.

---

## 10. Generate the Candidate

Produce a complete candidate Project
Knowledge document.

Include:

- Project identity.
- Version metadata.
- Current consolidated understanding.
- Important evidence boundaries.
- Known limitations.
- Unresolved questions.
- Source snapshot.

Generate the candidate before modifying
the current published document.

Do not expose an incomplete candidate
as current Project Knowledge.

---

## 11. Validate the Candidate

Validate the generated document against
the consumed source knowledge.

Confirm:

- Project identity is correct.
- Required knowledge sources are represented.
- Important business concepts are preserved.
- Major architectural boundaries are clear.
- Established decisions are accurately represented.
- Important contradictions remain visible.
- Assumptions remain distinguishable from facts.
- Proposed behavior remains distinguishable
  from implemented behavior.
- Runtime claims remain supported by evidence.
- Source references are meaningful.
- Version metadata is consistent.
- Sensitive information is appropriately handled.
- The document is coherent and readable.

Candidate validation is knowledge validation.

It is not application verification.

Do not claim that application behavior was
independently reverified during generation.

---

## 12. Publish the Validated Candidate

After successful validation:

- Preserve the previous published version.
- Publish the new version using the stable
  current filename.
- Confirm that the published document is
  readable.
- Confirm that its version metadata is correct.
- Confirm that the previous version remains
  available in the archive.
- Confirm that the publication root contains
  exactly one current Project Knowledge file.

Do not report successful publication until
the required operations have succeeded.

---

# Evidence Discipline

Preserve the distinction between:

- Confirmed facts.
- Observations.
- Inferences.
- Assumptions.
- Proposals.
- Superseded understanding.
- Unknowns.

## Confirmed Facts

Knowledge supported by sufficient
available engineering or business evidence.

Preserve important source references.

## Observations

Behavior actually observed during
investigation or execution.

Preserve relevant environmental context.

## Inferences

Reasonable conclusions derived from
available knowledge but not directly
established.

Do not present them as confirmed facts.

## Assumptions

Conditions relied upon without sufficient
confirmation.

Preserve assumptions that materially
affect future reasoning.

## Proposals

Intended future behavior or architecture.

Clearly distinguish proposals from
implemented capabilities.

## Superseded Understanding

Previous conclusions that have been
revised or invalidated by stronger
evidence.

Preserve historical context when it
helps explain the current understanding.

## Unknowns

Relevant information that remains
unestablished.

Do not manufacture certainty to
complete the project mental model.

---

# Conflict Handling

Conflicting knowledge may exist between:

- Project Memory and Engineering Memory.
- Different Engineering Memories.
- Engineering Memory and Living Knowledge.
- Historical business understanding and
  current technical findings.
- Proposed architecture and actual
  implementation.

Resolve conflicts only when the available
evidence supports the resolution.

A newer document is not automatically
more reliable merely because it is newer.

A detailed technical document does not
automatically override an established
business requirement.

Determine what each source actually
establishes.

---

# Illustrative Conflict

The following example is hypothetical.

Living Knowledge states:

    An external product identifier may
    represent the parent product.

Engineering Memory states:

    The identifier mapping was initially
    unresolved.

A later Engineering Memory establishes:

    Runtime integration evidence confirms
    that the identifier represents an
    individual sellable product variant.

When the evidence supports the later
finding, Project Knowledge should
preserve the current conclusion:

    The external identifier represents
    the individual sellable variant,
    rather than the parent product.

The earlier uncertainty may be preserved
briefly if it explains an important
integration risk.

If the available sources do not establish
the final mapping, preserve the mapping
as unresolved.

Do not invent a resolution.

---

# Business-to-Technical Knowledge

Project Knowledge should make meaningful
relationships between business concepts
and technical concepts explicit.

For example:

    Business concept:

        Customer delivery preference.

    Technical ownership:

        Customer-owned application data.

    Business operation:

        Retrieve the preference during
        a subsequent checkout.

    Technical relationship:

        Checkout consumes the existing
        customer preference mechanism.

    Evidence limitation:

        Source-level coverage is established,
        but runtime retrieval remains
        unverified.

This type of synthesis supports future
requirement discussions without forcing
the collaborator to reconstruct the
entire implementation history.

Only establish relationships supported
by the consumed knowledge.

---

# Knowledge Selection

Before including information, ask:

1. Does this improve project understanding?

2. Does this explain an important business
   or technical relationship?

3. Could this knowledge influence future
   engineering decisions?

4. Does it prevent meaningful rediscovery?

5. Does it preserve an important constraint
   or evidence limitation?

6. Is it useful for requirement discussions
   or architectural reasoning?

7. Is the detail necessary for the intended
   audience?

Do not preserve information merely because
it exists in a source document.

---

# Knowledge Worth Preserving

Examples:

- Major business capabilities.
- Important business terminology.
- Established system responsibilities.
- Integration ownership.
- Business-to-technical mappings.
- Important architectural decisions.
- Existing extension mechanisms.
- Significant execution flows.
- Important data relationships.
- Known failure mechanisms.
- Confirmed constraints.
- Significant preventive guardrails.
- Material unverified behavior.
- Important unresolved questions.

These are illustrative categories.

Use the actual project knowledge.

---

# Knowledge Normally Left in Source Documents

Examples:

- Routine implementation reports.
- Complete source code listings.
- Temporary command output.
- Individual execution transcripts.
- Routine build logs.
- Repeated historical task summaries.
- Minor local implementation details.
- Administrative execution bookkeeping.

Preserve these details only when they
materially improve project understanding.

The underlying documents remain available
for deeper investigation.

---

# Knowledge Compression

Project Knowledge should be substantially
more useful than simply exposing all
underlying documents to ChatGPT.

Compression should remove:

- Duplication.
- Superseded descriptions.
- Routine implementation history.
- Unnecessary execution details.
- Repeated explanations.

Compression must not remove:

- Important business constraints.
- Architectural ownership boundaries.
- Material uncertainty.
- Important evidence limitations.
- Significant engineering decisions.
- Necessary domain terminology.
- Important relationships.

Do not optimize solely for document size.

A shorter document that loses essential
understanding is not a successful synthesis.

Use a project-specific size constraint
when one has been explicitly established.

Do not invent an arbitrary universal
document size limit.

---

# Preventive Knowledge

Engineering Memory owns detailed preventive
guardrails.

Project Knowledge may preserve important
preventive understanding when it materially
affects future project reasoning.

Examples:

- An external identifier must not be
  confused with an internal identifier.
- An existing application service owns
  important business state transitions.
- Successful compilation does not establish
  runtime behavior outside the compilation
  boundary.
- A proposed integration guarantee has
  not yet been established.

Preserve the engineering significance.

Do not duplicate every detailed guardrail.

Project AGENTS.md remains the authority
for mandatory project operating rules.

Project Knowledge does not silently
establish new mandatory instructions.

---

# Publication Model

The publication destination should expose
one current Project Knowledge document.

Historical versions should remain available
in a separate archive location.

Illustrative structure:

~~~text
project-knowledge/
├── EXAMPLE_PROJECT_KNOWLEDGE.md
└── archived/
    ├── EXAMPLE_PROJECT_KNOWLEDGE_v001.md
    ├── EXAMPLE_PROJECT_KNOWLEDGE_v002.md
    └── EXAMPLE_PROJECT_KNOWLEDGE_v003.md
~~~

The current document may internally identify
itself as version 004.

The active filename remains stable.

Use the actual project-defined filename
and archive conventions.

---

# Stable Current Filename

The current Project Knowledge document
should use a stable filename.

For example:

    EXAMPLE_PROJECT_KNOWLEDGE.md

The version number belongs in the document
metadata.

Example:

    Project Knowledge Version: 004

    Generated: YYYY-MM-DD

When version 005 is published:

~~~text
Before:

EXAMPLE_PROJECT_KNOWLEDGE.md
Version 004

After:

EXAMPLE_PROJECT_KNOWLEDGE.md
Version 005

archived/
└── EXAMPLE_PROJECT_KNOWLEDGE_v004.md
~~~

The stable filename provides a consistent
publication reference.

It does not guarantee that an external
knowledge consumer has refreshed its
cached or indexed content.

---

# Versioning

Each successful authorized generation
creates a new Project Knowledge version.

Determine the next version using the
established project convention.

Inspect:

- Current document version metadata.
- Existing archived versions.
- Potential version conflicts.

Do not calculate the next version merely
by counting files.

Do not overwrite an existing archived
version.

Do not silently reuse a version number.

If current metadata and archive history
conflict, resolve the inconsistency
before publication.

---

# First Generation

When no published Project Knowledge exists:

- Establish the required source collection.
- Generate the initial candidate.
- Validate the candidate.
- Publish the initial version.
- Confirm the published document is readable.

Use the project's initial version convention.

A typical initial version is:

    001

Do not fabricate previous versions.

---

# Subsequent Generation

When a current Project Knowledge exists:

- Identify its current version.
- Establish the current source collection.
- Generate a new candidate from the
  maintained knowledge sources.
- Validate the candidate.
- Preserve the current published version
  in the archive.
- Publish the replacement using the
  stable filename.
- Confirm the publication result.

Do not overwrite historical archive files.

---

# Safe Publication

The current valid Project Knowledge should
remain available until its replacement
has been generated and validated.

The intended publication sequence is:

~~~text
Current valid document
          │
          ▼
Generate candidate
          │
          ▼
Validate candidate
          │
     ┌────┴────┐
     │         │
   Failure   Success
     │         │
     ▼         ▼
    Stop     Preserve current
               version in archive
               │
               ▼
             Publish replacement
               │
               ▼
             Confirm publication
~~~

A failed generation must not leave the
project without its previously valid
Project Knowledge.

---

# Publication Safety Requirements

Before publication:

- Confirm that the candidate is complete.
- Confirm that the candidate passed validation.
- Confirm that the destination is authorized.
- Confirm that the archive destination
  is available.
- Confirm that the intended archive filename
  does not conflict with existing history.
- Confirm that the current document has
  not unexpectedly changed since generation
  began.

Where supported, preserve an exact archive
copy of the previous document before
replacing the current file.

Use a staged replacement mechanism that
minimizes the risk of incomplete publication.

Do not delete the current document as
a prerequisite for generating its
replacement.

If publication fails:

- Preserve or restore the previous valid
  current document.
- Preserve existing archive history.
- Report the failed operation.
- Do not claim successful publication.
- Do not silently continue with a partial
  knowledge document.

The exact replacement mechanism depends
on the filesystem and publication
environment.

Do not claim atomic publication unless
the actual mechanism establishes it.

---

# Google Drive and External Publication

Project Knowledge may be published into
a Google Drive synchronized folder or
another configured knowledge source.

The skill owns local generation and
authorized publication.

External synchronization is a separate
responsibility.

Distinguish:

1. Candidate generated.

2. Candidate validated.

3. Current document published.

4. External storage synchronized.

5. External knowledge source refreshed.

6. New version successfully consumed
   by the intended collaborator.

Do not treat these as one automatically
confirmed operation.

A successful local file write does not
prove successful Google Drive synchronization.

Successful synchronization does not prove
that ChatGPT has refreshed its knowledge
source.

A stable filename does not prove that
the latest document version is being used.

Report only the publication stages that
have actually been established.

---

# Consumer Verification

When explicitly authorized and supported
by the available environment, confirm
that the intended knowledge consumer can
access the new Project Knowledge version.

Useful observations may include:

- Correct Project Knowledge version.
- Correct generation date.
- Correct source snapshot.
- Recognition of newly established
  project understanding.
- Preservation of important unresolved
  questions.

Do not claim consumer verification when
the skill cannot inspect the external
knowledge consumer.

Recommend a separate consumer check
when necessary.

---

# Source Snapshot

Every generated Project Knowledge document
should contain its source snapshot.

Record:

- Project Knowledge version.
- Generation date.
- Project Memory version consumed.
- Project Memory filename.
- Engineering Memory collection.
- Engineering Memory documents read.
- Living Knowledge collection.
- Living Knowledge documents read.
- Material excluded sources.
- Empty or unavailable sources.
- Important source limitations.
- Unresolved conflicts.

The source snapshot establishes the
provenance of the generated knowledge.

It does not establish that every
underlying finding was independently
reverified.

Do not report discovered document counts
as consumed document counts unless
those counts are actually identical.

Do not claim a complete source collection
when material sources are unavailable.

---

# Recommended Document Structure

Adapt the structure to the actual
project.

Do not introduce unnecessary sections
merely to satisfy a template.

---

## 1. Version Information

Record:

- Project identity.
- Project Knowledge version.
- Generation date.
- Knowledge generation status.
- Previous version, when applicable.

---

## 2. Project Overview

Explain:

- Business purpose.
- Project scope.
- Major systems.
- Primary responsibilities.
- Important project context.

The reader should understand why
the project exists.

---

## 3. Business and Domain Understanding

Explain important:

- Business concepts.
- Domain terminology.
- Business operations.
- Business rules.
- External system concepts.
- Relationships between domain concepts.

Preserve important terminology
distinctions.

---

## 4. System Architecture

Describe:

- Major components.
- System responsibilities.
- Architecture boundaries.
- Dependency relationships.
- Integration boundaries.
- Extension mechanisms.
- Data ownership.

Use diagrams when they materially
improve understanding.

Do not invent architecture.

---

## 5. Major Functional Domains

Describe the important functional
areas represented by the source
knowledge.

For each relevant domain, explain:

- Business responsibility.
- Technical responsibility.
- Established behavior.
- Important relationships.
- Relevant constraints.
- Material unknowns.

---

## 6. Integration Architecture

When applicable, explain:

- Participating systems.
- Integration responsibilities.
- Data flow.
- Identifier relationships.
- Operation ownership.
- Business state transitions.
- Established integration behavior.
- Known failure mechanisms.
- Unverified guarantees.

Do not invent external system
capabilities.

---

## 7. Important Execution Flows

Preserve execution flows that
materially improve understanding.

Examples may include:

- Order processing.
- Customer registration.
- Data synchronization.
- Background processing.
- External integration operations.
- Application state transitions.

Describe the actual established
behavior.

Distinguish conceptual flows from
confirmed runtime execution.

---

## 8. Important Engineering Decisions

Preserve significant decisions
that influence future project work.

Explain:

- The decision.
- Its engineering significance.
- Relevant constraints.
- Supporting knowledge.
- Important trade-offs.

Leave detailed implementation
history in the underlying knowledge
sources.

---

## 9. Business-to-Technical Mappings

Preserve important mappings between:

- Business terminology.
- Application concepts.
- Internal identifiers.
- External identifiers.
- Business operations.
- Technical execution responsibilities.

Include this section when it
materially improves collaboration.

Preserve unresolved mappings.

---

## 10. Established Constraints and Guardrails

Describe important constraints
that should influence future
project reasoning.

Distinguish:

- Business constraints.
- Architectural constraints.
- Integration constraints.
- Evidence-backed preventive knowledge.
- Mandatory project instructions.

Do not introduce new operating rules.

---

## 11. Current Capabilities and Development State

Explain capabilities established
by the available knowledge.

Distinguish:

- Implemented capabilities.
- Verified capabilities.
- Human-accepted capabilities.
- Partially established capabilities.
- Proposed future capabilities.

Do not infer completion merely
because a subject appears in
Engineering Memory.

---

## 12. Important Limitations and Unknowns

Preserve material:

- Evidence limitations.
- Unverified behavior.
- Unresolved architecture questions.
- Integration uncertainties.
- Conflicting knowledge.
- Active assumptions.
- Known project gaps.

Do not conceal uncertainty.

---

## 13. Knowledge Navigation

Identify where deeper knowledge
exists.

Examples:

- Relevant Engineering Memories.
- Relevant Living Knowledge documents.
- Current Project Memory.
- Important underlying evidence.

Provide meaningful references
without reproducing the complete
knowledge collection.

---

## 14. Source Snapshot

Record the actual knowledge sources
represented by the generated version.

Preserve source inventory,
consumption status, and material
limitations.

---

# Illustrative Project Knowledge

The following example is conceptual.

It demonstrates synthesis across
different knowledge responsibilities.

It does not represent an executed
engineering project.

---

## Project Overview

The illustrative project is an
e-commerce application supporting
customer accounts, product discovery,
checkout, and order processing.

---

## Business Understanding

Customers should be able to save
delivery instructions for future
checkout sessions.

The delivery instruction represents
a customer-owned preference.

It is not necessarily an instruction
belonging exclusively to one order.

---

## Architectural Understanding

Assume Engineering Memory establishes
that the application already provides
a customer-owned preference mechanism.

Assume Project Memory identifies
Customer Management and Order Processing
as distinct engineering domains.

The resulting consolidated understanding
is that checkout can consume customer-owned
preferences without introducing a parallel
persistence responsibility.

---

## Business-to-Technical Relationship

| Business concept | Technical understanding |
|---|---|
| Saved delivery preference | Customer-owned application data |
| Subsequent checkout | Consumer of existing customer preferences |
| Customer isolation | Preference ownership boundary |
| Preference update | Replacement of the existing saved value |

These relationships are illustrative.

An actual document must derive them
from the consumed project knowledge.

---

## Engineering Decision

Reuse the existing customer preference
mechanism when it supports the required
business behavior.

Avoid introducing parallel persistence
ownership without an established need.

---

## Evidence Boundary

Assume source-level implementation
coverage and targeted compilation
have been established.

Actual persistence and retrieval through
a running application remain unverified.

Human acceptance is not established.

---

## Knowledge Navigation

Detailed technical understanding:

    001_Customer_Preferences_ENGINEERING_MEMORY.md

Project orientation:

    Latest Project Memory

Business understanding:

    Relevant Living Knowledge document
    concerning customer preferences.

Actual source references must identify
existing project documents.

---

# Project Knowledge vs Engineering Memory

Engineering Memory preserves detailed
technical understanding.

Project Knowledge consolidates the
technical understanding needed for
broader project collaboration.

Do not reproduce every Engineering
Memory in Project Knowledge.

Engineering Memory remains the detailed
knowledge source.

Project Knowledge should make the
important engineering findings
understandable within the wider
business and system context.

---

# Project Knowledge vs Project Memory

Project Memory provides engineering
orientation and knowledge routing.

Project Knowledge provides consolidated
collaboration context.

Project Memory primarily answers:

    Where should an engineering agent
    look for relevant detailed knowledge?

Project Knowledge primarily answers:

    What does a reasoning collaborator
    need to understand about this project?

Project Knowledge may consume Project
Memory directly.

It must also consume applicable
Engineering Memory and Living Knowledge.

---

# Project Knowledge vs Living Knowledge

Living Knowledge preserves human-oriented
understanding, learning, and reflection.

Project Knowledge synthesizes the
relevant durable understanding from
Living Knowledge together with the
engineering knowledge sources.

Do not replace Living Knowledge with
Project Knowledge.

Living Knowledge may preserve important
learning journeys that do not belong
in the consolidated project document.

Project Knowledge preserves the relevant
resulting understanding.

---

# Project Knowledge vs Project AGENTS.md

Project AGENTS.md defines mandatory
project operating instructions.

Project Knowledge describes the
current consolidated understanding
of the project.

Project Knowledge does not override
project instructions.

Do not convert descriptive knowledge
into mandatory operating behavior
without separate authorization.

---

# Confidentiality and Publication Boundaries

Project Knowledge may contain sensitive
business or technical information.

Before publication, respect the
authorized destination and audience.

Do not include unnecessary:

- Credentials.
- API secrets.
- Access tokens.
- Private keys.
- Personal information.
- Production customer records.
- Sensitive environment configuration.

Preserve important technical understanding
without exposing sensitive values.

Do not publish internal project knowledge
to a public repository or external
destination unless explicitly authorized.

A configured publication folder does
not imply authorization to publish
elsewhere.

---

# Artifact Handling

Follow applicable project AGENTS.md
for Request and Response resolution.

When processing a formal Project
Knowledge Request:

- Identify the original Request.
- Preserve the original Request.
- Resolve the project workspace.
- Resolve the knowledge sources.
- Establish the source inventory.
- Resolve the publication destination.
- Generate and validate the candidate.
- Preserve the previous published version.
- Publish the new version.
- Produce the required corresponding
  Response artifact.
- Include the applicable Knowledge
  Context Audit.

The Project Knowledge document is the
maintained knowledge product.

The Response records the outcome of
the generation and publication activity.

Do not duplicate the complete Project
Knowledge into the Response unless
explicitly required.

---

# Generation Response

The corresponding Response should
identify:

- Project identity.
- Project workspace.
- Previous published version.
- New generated version.
- Project Memory consumed.
- Engineering Memory inventory.
- Engineering Memory consumption.
- Living Knowledge inventory.
- Living Knowledge consumption.
- Material unavailable sources.
- Important knowledge changes.
- Unresolved conflicts.
- Candidate validation result.
- Publication destination.
- Archive result.
- Publication result.
- External synchronization status,
  when established.
- Consumer verification status,
  when established.
- Important limitations.

Do not claim successful publication
when only candidate generation
succeeded.

---

# Knowledge Context Audit

When required by project instructions,
record actual knowledge consumption.

Identify:

- Project AGENTS.md.
- Invoked skill.
- Current Request.
- Project configuration.
- Project Memory consumed.
- Engineering Memories consumed.
- Living Knowledge documents consumed.
- Previous Project Knowledge inspected
  for publication purposes.
- Material unavailable context.
- Excluded documents and reasons.

Do not claim consumption that did
not occur.

---

# Generation and Publication Status

Distinguish the following states.

## Generation Status

    GENERATED

    BLOCKED

    FAILED

## Candidate Validation Status

    VALIDATED

    FAILED

    NOT PERFORMED

## Publication Status

    PUBLISHED

    NOT PUBLISHED

    FAILED

## External Synchronization Status

    CONFIRMED

    NOT CONFIRMED

    NOT APPLICABLE

## Consumer Verification Status

    CONFIRMED

    NOT CONFIRMED

    NOT PERFORMED

Use only statuses supported by
actual evidence.

Do not collapse all stages into
a single success statement.

---

# Ownership

Only the authorized project-knowledge
capability may generate and publish
Project Knowledge through this
workflow.

Normal engineering lifecycle activities
treat Project Knowledge as read-only.

Do not modify:

- Application source.
- Original Request.
- Historical engineering artifacts.
- Engineering Memory.
- Project Memory.
- Living Knowledge.
- Project instructions.
- Reusable engineering skills.
- Unrelated published documents.
- Existing archived knowledge versions.

Respect explicit restrictions on
artifact writing.

Before concluding, confirm that the
required authorized output artifacts
were successfully written.

---

# Completion Criteria

Project Knowledge generation and
publication are complete when:

- The project identity is established.
- Applicable project instructions
  were consumed.
- Required source locations were
  resolved.
- The latest valid Project Memory
  was identified.
- Applicable Engineering Memories
  were consumed.
- Applicable Living Knowledge
  documents were consumed.
- Source consumption is accurately
  recorded.
- Business and technical understanding
  are coherently synthesized.
- Important terminology is preserved.
- Major architectural boundaries
  are understandable.
- Important engineering decisions
  are represented.
- Proposed behavior is distinguishable
  from implemented behavior.
- Evidence limitations remain visible.
- Unresolved contradictions remain
  visible.
- Unnecessary duplication is removed.
- The candidate passed validation.
- The previous published version
  remains preserved.
- The new version was successfully
  published.
- Exactly one current Project
  Knowledge document exists in the
  configured publication root.
- The source snapshot is accurate.
- The required Response was produced.
- Unrelated artifacts remain preserved.

External synchronization and consumer
verification remain separate evidence
responsibilities.

Do not claim that ChatGPT has consumed
the latest knowledge unless that
behavior has been established.

---

# Final Principle

Project Knowledge is derived understanding.

It connects human learning with accumulated
engineering knowledge.

It should allow future project reasoning
to begin from established understanding
rather than repeated rediscovery.

Preserve the underlying knowledge sources.

Preserve evidence boundaries.

Synthesize rather than concatenate.

Generate from maintained knowledge rather
than previous summaries.

Publish safely.

Make accumulated understanding available
to future collaboration.

The engineering task may end.

The understanding should remain.
