---
name: project-memory
description: Generate a versioned project-level mental model and knowledge routing map from accumulated Engineering Memories. Enable future engineers and AI collaborators to understand the project and selectively retrieve relevant detailed knowledge.
---

# Purpose

Maintain a concise project-level mental model
derived from accumulated Engineering Memory.

Project Memory exists so that future engineers
and AI collaborators can understand the project
and determine which detailed knowledge is relevant
without loading every Engineering Memory for
every engineering task.

Project Memory is a synthesis and routing layer.

It is not a replacement for Engineering Memory.

It is not a lifecycle phase.

It is not a historical task log.

Its purpose is to answer:

    What does a future engineer need to understand
    about this project before deciding what detailed
    knowledge to load?

---

# Position in the Knowledge Architecture

The project knowledge architecture is:

    Historical Engineering Artifacts
            ↓
    Engineering Memory
            ↓
    Project Memory
            ↓
    Future Engineering Work

Each layer has a distinct responsibility.

Historical artifacts preserve evidence.

Engineering Memory preserves detailed durable
engineering understanding.

Project Memory provides project-level orientation
and knowledge routing.

Future engineering work consumes the relevant
knowledge progressively.

---

# Objective

Generate a coherent project-level synthesis that
preserves:

- Project purpose.
- Current system mental model.
- Major systems and responsibilities.
- Major functional and engineering domains.
- Important architectural boundaries.
- Extension mechanisms.
- Integration boundaries.
- Data ownership.
- Cross-domain relationships.
- Project-wide conventions.
- Important engineering decisions.
- Significant runtime discoveries.
- Important limitations.
- Project-level unknowns.
- Current development landscape.
- Engineering Memory relationships.
- Knowledge routing information.

Output:

    One new sequential Project Memory version.

The Project Memory should remain substantially
smaller than the combined Engineering Memories.

Its value comes from synthesis and routing,
not exhaustive detail.

---

# Core Principles

Project Memory provides:

    Orientation
        +
    Knowledge Routing

Preserve enough understanding for future engineers
to recognize the relevant engineering concern
and locate the detailed knowledge that owns it.

Do not reproduce everything known about the project.

Prefer meaningful relationships over large
collections of isolated facts.

Prefer routing references over duplicated
technical explanations.

Preserve evidence boundaries.

Preserve previous Project Memory versions.

---

# Why Project Memory Exists

As Engineering Memory grows, loading every
Engineering Memory before every engineering
task becomes increasingly inefficient.

Without a project-level routing layer:

    More Engineering Memory
            ↓
    More documents loaded
            ↓
    Larger AI context
            ↓
    More irrelevant information
            ↓
    Harder reasoning

Project Memory provides a smaller representation
of the project's current understanding.

The intended consumption model is:

    AGENTS.md
        ↓
    Latest Project Memory
        ↓
    Identify engineering concern
        ↓
    Locate relevant Engineering Memories
        ↓
    Load required detailed knowledge
        ↓
    Perform engineering work

Accumulated knowledge remains available without
requiring all accumulated knowledge to be loaded
simultaneously.

---

# Position Relative to the Engineering Lifecycle

The engineering lifecycle remains:

    Requirement
        ↓
    Trace
        ↓
    Implement
        ↓
    Verify
        ↓
    Manual Test
        ↓
    Document Learning
        ↓
    Engineering Memory

Project Memory is not an additional phase that
must follow every Engineering Memory update.

Project Memory operates above individual
engineering tasks.

A more accurate model is:

    Engineering Task A
            ↓
    Engineering Memory A
            │
    Engineering Task B
            ↓
    Engineering Memory B
            │
    Engineering Task C
            ↓
    Engineering Memory C
            │
            ▼
    Project Memory
            ↓
    Context for future engineering work

Project Memory periodically synthesizes
accumulated Engineering Memory across the
project.

Do not automatically regenerate Project Memory
after every engineering task.

Generation requires separate authorization.

---

# Inputs

Relevant inputs include:

- Current Project Memory Request.
- Project AGENTS.md.
- Current Engineering Memories.
- Existing Project Memory versions.
- Latest Project Memory.
- Relevant historical evidence when necessary.

Engineering Memory is the primary knowledge
source for Project Memory generation.

Historical lifecycle artifacts should not
normally be reread during generation.

Engineering Memory already owns their durable
technical synthesis.

---

# Source Authority

Preserve the distinction between different
knowledge responsibilities.

## Historical Engineering Artifacts

Preserve original engineering evidence.

Examples:

- Requirement.
- Trace.
- Implementation.
- Verification.
- Manual Test.
- Document Learning.
- Conclusion.
- Execution logs.

These artifacts explain individual engineering
activities and their supporting evidence.

They are not intended to be loaded routinely
for every future engineering task.

---

## Engineering Memory

Engineering Memory remains authoritative for
maintained detailed engineering knowledge.

It preserves:

- Confirmed architecture.
- Execution flows.
- Important implementation surfaces.
- Decisions and rationale.
- Runtime discoveries.
- Failure modes.
- Limitations.
- Evidence boundaries.
- Preventive guardrails.
- Unresolved questions.

Project Memory must not replace Engineering
Memory as the detailed knowledge source.

---

## Project Memory

Project Memory is derived from Engineering
Memory.

It provides a synthesized project-level
mental model and routing mechanism.

It must not establish new technical facts
that are unsupported by accumulated
Engineering Memory.

---

## Project AGENTS.md

Project AGENTS.md establishes mandatory
project operating instructions.

Project Memory does not override those
instructions.

A descriptive statement in Project Memory
does not automatically become a mandatory
engineering rule.

---

## Current Source and Runtime Evidence

Maintained knowledge may become outdated.

Current source and runtime evidence remain
necessary when present implementation
behavior must be established.

Project Memory should accelerate source
understanding.

It must not replace source inspection or
runtime verification.

---

# Responsibilities

Project Memory should:

- Establish the project's broad purpose.
- Synthesize the current system mental model.
- Identify major engineering domains.
- Explain important architecture boundaries.
- Identify cross-domain relationships.
- Preserve significant project-wide decisions.
- Preserve important limitations and unknowns.
- Identify meaningful areas of accumulated
  engineering knowledge.
- Maintain a complete Engineering Memory Map.
- Support progressive knowledge consumption.
- Preserve evidence classifications.
- Create one new sequential version.
- Preserve all previous versions unchanged.

---

# Rules

Do not modify application source.

Do not perform new implementation.

Do not perform new verification.

Do not execute manual tests.

Do not redesign the project architecture.

Do not invent project understanding.

Do not concatenate Engineering Memories.

Do not reproduce detailed implementation
reports.

Do not create a chronological task history.

Do not duplicate every preventive guardrail.

Do not promote assumptions into confirmed
project architecture.

Do not modify existing Engineering Memories.

Do not overwrite previous Project Memory
versions.

Do not rename or delete previous Project
Memory versions.

Do not modify Project AGENTS.md.

Do not modify Project Knowledge.

Do not modify reusable engineering skills.

Do not automatically execute another
knowledge maintenance activity.

Follow applicable project instructions and
artifact ownership conventions.

---

# Project Memory Generation Readiness

Before generation:

- Confirm that Project Memory generation
  has been explicitly requested.
- Resolve the project workspace.
- Read applicable project guidance.
- Locate the Engineering Memory collection.
- Locate existing Project Memory versions.
- Identify the latest valid version.
- Establish the current Engineering Memory
  source collection.
- Identify material unavailable sources.

Do not infer the project workspace from
conversation history when an authoritative
project convention exists.

Do not invent missing Engineering Memories.

If the source collection cannot be located
or accessed, report the limitation.

Do not generate an apparently complete
Project Memory from an unknown or materially
incomplete source collection.

---

# Workspace Conventions

Follow the project-defined directory structure.

A typical workspace may contain:

~~~text
Build Specs/
├── Task/
│   ├── 001_Customer_Preferences/
│   ├── 002_Order_Processing/
│   └── 003_Background_Processing/
│
├── engineering_memory/
│   ├── 001_Customer_Preferences_ENGINEERING_MEMORY.md
│   ├── 002_Order_Processing_ENGINEERING_MEMORY.md
│   └── 003_Background_Processing_ENGINEERING_MEMORY.md
│
├── project_memory/
│   ├── 001_PROJECT_MEMORY.md
│   └── 002_PROJECT_MEMORY.md
│
└── project-knowledge/
~~~

The directory names are illustrative defaults.

Use the actual conventions established by
the project.

Project Memory is maintained at the project
level, not within an individual active work
folder.

Do not restrict Project Memory generation
to the task identified by `.codex-log-target`.

The active work folder convention applies
to Engineering Memory maintenance.

Project Memory operates across the project's
Engineering Memory collection.

---

# Generation Strategy

## 1. Read Project Guidance

Consume the applicable project instructions.

Identify:

- Knowledge ownership conventions.
- Engineering Memory location.
- Project Memory location.
- Versioning requirements.
- Artifact handling requirements.
- Relevant project-wide constraints.

Project instructions govern the generation
activity.

Do not modify those instructions.

---

## 2. Inspect Existing Project Memory Versions

Identify all existing valid Project Memory
versions.

Determine the highest numbered version.

For example:

    001_PROJECT_MEMORY.md
    002_PROJECT_MEMORY.md
    003_PROJECT_MEMORY.md

The current version is:

    003_PROJECT_MEMORY.md

The next version is:

    004_PROJECT_MEMORY.md

Determine the next version from the highest
valid existing version.

Do not determine it merely by counting files.

Preserve all previous versions unchanged.

---

## 3. Establish the Engineering Memory Inventory

Identify all current Engineering Memories
belonging to the project.

Establish:

- Available memory documents.
- Engineering subjects represented.
- Relevant workstream relationships.
- Important unavailable or invalid documents.
- Changes relative to the previous Project
  Memory when applicable.

An Engineering Memory inventory establishes
the source collection.

It is not a substitute for consuming the
knowledge contained in those documents.

Do not claim that a memory was read merely
because its filename was discovered.

---

## 4. Consume Engineering Memory

The default generation strategy is to read
all current Engineering Memories.

This provides a complete current knowledge
basis for project-level synthesis.

Historical lifecycle artifacts should not
normally be reread.

Consult historical evidence only when:

- Engineering Memories conflict.
- Important supporting evidence is missing.
- An Engineering Memory explicitly references
  evidence that must be inspected.
- The user requests deeper reconstruction.

Do not perform unnecessary historical
investigation.

---

## Optional Incremental Generation

A project may explicitly authorize incremental
generation when the Engineering Memory
collection becomes large.

Incremental generation may use:

    Previous Project Memory
            +
    New Engineering Memories
            +
    Materially revised Engineering Memories
            ↓
    Next Project Memory

Use this approach only when a reliable
source comparison establishes which
Engineering Memories have changed.

Do not assume that an unchanged filename
means unchanged document contents.

Reinspect affected cross-domain relationships
and routing entries.

Distinguish:

- Engineering Memories read directly.
- Engineering Memories represented through
  inherited Project Memory understanding.
- Engineering Memories newly added.
- Engineering Memories materially revised.
- Engineering Memories no longer available.
- Sources whose change status is unknown.

Do not describe inherited knowledge as
freshly verified source understanding.

If reliable change detection is unavailable,
prefer full generation.

If inherited understanding appears outdated,
conflicting, or incomplete, perform a fuller
synthesis.

Incremental generation is an optional
optimization.

It must not weaken evidence discipline
or knowledge routing completeness.

---

## 5. Establish the Current System Mental Model

Synthesize the broad project structure.

Identify:

- Major systems.
- Major responsibilities.
- Important dependency directions.
- Functional domains.
- Technical subsystems.
- Integration boundaries.
- Ownership boundaries.
- Data relationships.
- Extension mechanisms.

Explain how the major components relate.

Do not reproduce detailed implementation
flows unless they are necessary to understand
the project's broad architecture.

The mental model should allow a future
engineer to recognize where a new task
belongs within the project.

---

## 6. Identify Major Domains

Organize accumulated knowledge into
meaningful domains.

Illustrative domains may include:

- Customer management.
- Product catalog.
- Order processing.
- Payment processing.
- Fulfillment.
- External integrations.
- Background processing.
- Presentation.
- Persistence.
- Infrastructure.

These are illustrative categories.

Derive the actual domains from the
available Engineering Memories.

Do not impose a generic application
architecture on the project.

A domain should help future engineers
identify relevant responsibilities and
knowledge sources.

---

## 7. Identify Architectural Boundaries

Preserve important established boundaries.

Examples:

- Framework versus customization.
- Application versus integration.
- Presentation versus business behavior.
- Domain operation versus persistence.
- Internal system versus external system.
- Synchronous versus background execution.
- Configuration ownership.
- Extension ownership.

Explain the significance of each material
boundary.

Reference the Engineering Memories that
own its detailed understanding.

Do not invent boundaries unsupported by
the source knowledge.

---

## 8. Preserve Cross-Cutting Understanding

Identify relationships that span multiple
Engineering Memories.

Examples:

- Multiple domains share an established
  extension mechanism.
- Several integrations rely on the same
  identifier ownership convention.
- Different business workflows participate
  in the same state transition.
- Multiple subsystems depend on a common
  background processing mechanism.
- Several application surfaces share the
  same runtime verification limitation.

Cross-cutting understanding is especially
valuable because it may not naturally
belong to a single Engineering Memory.

Make these relationships visible without
duplicating the detailed underlying
knowledge.

Distinguish confirmed relationships from
inferred relationships.

---

## 9. Preserve Important Decisions

Identify durable project-level decisions.

Examples:

- Architecture ownership.
- Extension strategy.
- Integration responsibility.
- Customization boundaries.
- Project-wide compatibility decisions.
- Shared data ownership conventions.

Preserve enough reasoning to explain
why the decision matters.

Do not reproduce every implementation
choice.

Detailed reasoning and supporting evidence
remain owned by Engineering Memory.

---

## 10. Preserve Important Limitations

Identify limitations and unknowns that
materially affect broader project work.

Examples:

- Unestablished integration guarantees.
- Unverified cross-system behavior.
- Important runtime limitations.
- Unresolved architectural ownership.
- Significant compatibility concerns.
- Missing knowledge concerning a major
  subsystem.

Do not reproduce every local unknown
from every Engineering Memory.

Preserve project-level uncertainty that
could affect future engineering decisions.

---

## 11. Build the Engineering Memory Map

Every Project Memory must contain an
Engineering Memory Map.

The map connects engineering concerns
with the detailed Engineering Memories
that own the relevant knowledge.

It must support retrieval decisions.

A filename inventory alone is not
sufficient.

The map should answer:

    Which Engineering Memories should I
    consult for the engineering work
    I am about to perform?

Organize the map using meaningful
routing dimensions.

Examples:

- Functional domain.
- Subsystem.
- Architectural concern.
- Integration.
- Persistence responsibility.
- Presentation area.
- Common engineering task type.
- Known failure mode.

Use the actual Engineering Memory
filenames.

Do not invent routing destinations.

---

## 12. Reconcile Previous Understanding

Compare the newly synthesized understanding
with the previous Project Memory.

Identify material:

- New domains.
- Revised architecture understanding.
- New cross-domain relationships.
- Superseded assumptions.
- Changed project-level decisions.
- New routing entries.
- Removed or invalid routing references.
- Newly established limitations.
- Resolved unknowns.

Do not preserve outdated conclusions
merely because they appeared in the
previous Project Memory.

Previous versions preserve the historical
mental model.

The new version should represent the
current supported understanding.

---

## 13. Create the Next Version

Create exactly one new sequential
Project Memory document.

Preserve all previous versions unchanged.

Include:

- Version identity.
- Current project mental model.
- Required Engineering Memory Map.
- Important evidence boundaries.
- Source snapshot.
- Material changes from the previous
  version when applicable.

Do not overwrite the previous version.

Do not create multiple competing
current versions.

---

# Engineering Memory Map

The Engineering Memory Map is a mandatory
component of Project Memory.

It should function as a practical knowledge
routing index.

---

## Recommended Routing Structure

For each engineering concern, identify:

    Concern:

    When to consult:

    Relevant Engineering Memories:

    Knowledge available:

    Related concerns:

Include only fields that materially
improve retrieval.

Do not reproduce the complete contents
of the referenced Engineering Memories.

---

## Illustrative Engineering Memory Map

The following filenames are hypothetical.

Actual routing entries must reference
existing project documents.

### Customer Preferences

When to consult:

- Introducing customer-owned preferences.
- Retrieving saved customer information.
- Changing preference ownership.
- Integrating preferences into checkout.

Relevant Engineering Memories:

- 001_Customer_Preferences_ENGINEERING_MEMORY.md

Knowledge available:

- Customer preference ownership.
- Existing persistence mechanisms.
- Customer isolation.
- Checkout retrieval relationships.

Related concerns:

- Checkout.
- Customer authorization.

---

### Order Processing

When to consult:

- Changing order creation.
- Introducing new order state transitions.
- Integrating external order operations.
- Modifying order completion behavior.

Relevant Engineering Memories:

- 002_Order_Processing_ENGINEERING_MEMORY.md
- 004_Order_Events_ENGINEERING_MEMORY.md

Knowledge available:

- Order lifecycle responsibilities.
- State transition ownership.
- Downstream event behavior.
- Established integration boundaries.

Related concerns:

- Payment.
- Fulfillment.
- Background processing.

---

### Background Processing

When to consult:

- Introducing scheduled processing.
- Changing asynchronous execution.
- Investigating delayed operations.
- Modifying background integration behavior.

Relevant Engineering Memories:

- 003_Background_Processing_ENGINEERING_MEMORY.md

Knowledge available:

- Background execution ownership.
- Scheduling conventions.
- Runtime initialization.
- Established failure handling.

Related concerns:

- External integrations.
- Event processing.

---

# Routing Quality

A useful routing entry should allow
a future engineer to recognize its
relevance before opening the detailed
Engineering Memory.

Prefer:

    Work involving customer-owned
    preference persistence should
    consult the Customer Preferences
    Engineering Memory.

Over:

    001_Customer_Preferences_ENGINEERING_MEMORY.md

The first provides a retrieval decision.

The second provides only a filename.

---

## Multiple Relevant Memories

An engineering concern may require
multiple Engineering Memories.

Identify those relationships when
supported by accumulated knowledge.

Do not require all related memories
to be loaded automatically.

Distinguish primary knowledge sources
from additional sources that become
relevant only when investigation
crosses another boundary.

---

## Cross-Domain Routing

Some engineering concerns do not belong
to one functional domain.

Examples:

- Runtime initialization.
- Authorization.
- Data ownership.
- Integration identity.
- Transaction boundaries.
- Compatibility.
- Background execution.

Provide cross-domain routing where it
helps future engineers locate relevant
knowledge.

Avoid duplicating the complete routing
entry across multiple sections.

---

## Routing Completeness

Every current Engineering Memory should
be discoverable through the map.

An Engineering Memory may appear under
more than one concern when justified.

Do not omit a memory merely because
its subject does not fit an existing
domain.

Introduce a meaningful routing category
when necessary.

If a memory cannot be classified
confidently, preserve the limitation
rather than inventing its responsibility.

---

# Evidence Classification

Project Memory must preserve evidence
boundaries inherited from Engineering
Memory.

Clearly distinguish:

---

## Confirmed Facts

Knowledge directly supported by
accumulated engineering evidence.

---

## Observations

Behavior directly observed during
engineering or runtime investigation.

Preserve environmental limitations
when they materially affect project
understanding.

---

## Inferences

Conclusions supported by evidence
but not directly established.

Cross-domain synthesis may introduce
reasonable inferences.

Do not promote them into confirmed
project architecture.

---

## Assumptions

Working beliefs that have not yet
been established.

Preserve assumptions only when they
materially affect project understanding.

---

## Unknowns

Questions for which sufficient
evidence does not exist.

Preserve material project-level
unknowns.

Do not manufacture certainty to
complete the mental model.

---

# Handling Conflicting Knowledge

When Project Memory and Engineering
Memory appear to disagree:

1. Inspect the relevant Engineering
   Memory.

2. Determine whether Project Memory
   is outdated.

3. Inspect supporting historical
   evidence when necessary.

4. Prefer newer confirmed evidence
   when it establishes the relevant
   behavior.

5. Preserve uncertainty when the
   conflict cannot be resolved.

6. Correct the understanding in
   the next Project Memory version
   when evidence supports doing so.

Do not silently invent a reconciliation.

Newer information is not automatically
more reliable merely because it is newer.

Evaluate the evidence supporting each
material conclusion.

---

# Conflicting Engineering Memories

When two Engineering Memories contain
apparently conflicting understanding:

- Identify the relevant statements.
- Identify their evidence boundaries.
- Determine whether they describe
  different environments.
- Determine whether they describe
  different execution paths.
- Determine whether one finding
  supersedes the other.
- Consult historical evidence when
  necessary.
- Preserve unresolved contradictions.

Do not modify either Engineering Memory
during Project Memory generation.

Recommend separate Engineering Memory
maintenance when justified.

---

# Versioning Model

Project Memory is versioned.

Every authorized regeneration creates
a new Project Memory document.

Use sequential filenames:

    001_PROJECT_MEMORY.md
    002_PROJECT_MEMORY.md
    003_PROJECT_MEMORY.md
    ...

The highest numbered valid Project
Memory is the current Project Memory.

Existing versions are immutable.

---

## Version Evolution

    Engineering Memory evolves
            ↓
    Project understanding materially changes
            ↓
    Generate next Project Memory
            ↓
    Preserve previous Project Memory
            ↓
    Future work reads latest version

Previous versions preserve the evolution
of the project's mental model.

Do not overwrite previous versions.

Do not rename previous versions.

Do not delete previous versions as
part of normal regeneration.

---

## First Generation

When no Project Memory exists:

- Establish the current Engineering
  Memory collection.
- Consume the relevant project guidance.
- Perform the initial full synthesis.
- Create:

    001_PROJECT_MEMORY.md

Do not fabricate previous versions.

---

## Subsequent Generation

When Project Memory already exists:

- Identify the latest valid version.
- Establish the current source collection.
- Reconcile previous understanding.
- Create the next sequential version.
- Preserve previous versions unchanged.

Do not reuse an existing version number.

If the intended output filename already
exists, resolve the version conflict
before writing.

Do not overwrite the conflicting file.

---

# Regeneration Strategy

Project Memory does not need to be
regenerated after every engineering task.

Regenerate when accumulated Engineering
Memory has changed enough that the
existing Project Memory no longer
provides adequate orientation or routing.

Useful triggers include:

- A significant new domain is introduced.
- Major architecture understanding changes.
- Important project-wide decisions are
  established.
- New cross-domain relationships become
  known.
- Existing routing becomes incomplete.
- Important Engineering Memories are added.
- Significant project-level assumptions
  are confirmed or disproven.
- Existing project-level understanding
  becomes materially outdated.

The decision should be based on usefulness,
not a fixed task count.

Do not automatically regenerate Project
Memory merely because an Engineering
Memory has been updated.

---

# Source Snapshot

Each Project Memory should identify
the Engineering Memory collection
represented by that version.

Record:

- Project Memory version.
- Previous version, when applicable.
- Generation strategy.
- Engineering Memory inventory.
- Engineering Memories read directly.
- Inherited sources, when applicable.
- Material unavailable sources.
- Relevant historical evidence consulted.
- Important source limitations.

The source snapshot establishes the
knowledge basis of the generated
Project Memory.

It does not establish that every
underlying technical finding was
independently reverified.

When using incremental generation,
make inherited knowledge explicit.

Do not report the number of Engineering
Memories represented as the number
freshly read unless those counts
are actually identical.

---

# What Project Memory Must Not Become

Project Memory must not become a second
copy of Engineering Memory.

Avoid:

- Concatenating Engineering Memories.
- Reproducing implementation reports.
- Copying every local failure.
- Preserving every local unknown.
- Recording tasks chronologically.
- Duplicating detailed preventive
  guardrails.
- Replacing source inspection.
- Replacing historical evidence.
- Becoming a complete application
  implementation manual.

The desired relationship is:

    Project Memory
        ↓ points to
    Engineering Memory
        ↓ points to when necessary
    Historical Evidence

Not:

    Project Memory
        =
    Everything known about the project

---

# Relationship to AGENTS.md

AGENTS.md and Project Memory have
different responsibilities.

## AGENTS.md

Defines mandatory project operating
behavior.

Examples:

- Source boundaries.
- Architecture protection rules.
- Required lifecycle behavior.
- Knowledge-loading behavior.
- Mandatory preventive guardrails.
- Artifact ownership.
- AI responsibilities.

---

## Project Memory

Defines the current project mental
model and routes future work toward
relevant detailed knowledge.

Therefore:

    AGENTS.md
        =
    How AI must operate in this project

    Project Memory
        =
    What AI should understand about
    this project before selecting
    deeper knowledge

A durable project rule may be promoted
into AGENTS.md when human approval
establishes that it should govern
future engineering behavior.

Detailed reasoning behind that rule
should normally remain in Engineering
Memory.

Do not silently promote descriptive
knowledge into mandatory operating
instructions.

---

# Relationship to Preventive Guardrails

Engineering Memory owns detailed
preventive guardrails.

Project Memory may identify important
guardrail categories and route future
work toward their authoritative
Engineering Memories.

Do not reproduce every guardrail.

Example:

    Changes involving runtime-loaded
    templates should consult the
    Engineering Memory covering
    template resolution and runtime
    verification boundaries.

This provides discoverability without
duplicating the complete preventive
knowledge.

Mandatory project-wide guardrails
remain governed by project AGENTS.md.

---

# Relationship to Project Knowledge

Project Memory and Project Knowledge
have different audiences and
responsibilities.

Project Memory provides:

- Project-level orientation.
- Engineering domain relationships.
- Architecture understanding.
- Knowledge routing.
- Progressive agent context consumption.

Project Knowledge provides a broader
consolidated understanding intended
to support project reasoning and
collaboration.

Project Knowledge may synthesize:

- Project Memory.
- Engineering Memory.
- Living Knowledge.

Project Memory may become an input
to Project Knowledge generation.

Do not generate or modify Project
Knowledge during Project Memory
maintenance.

Project Knowledge generation remains
a separately authorized activity.

---

# Progressive Knowledge Consumption

The standard knowledge-loading
strategy for future engineering work is:

    AGENTS.md
        ↓
    Latest Project Memory
        ↓
    Identify current engineering concern
        ↓
    Engineering Memory Map
        ↓
    Relevant Engineering Memories
        ↓
    Historical artifacts when needed
        ↓
    Current source inspection

Do not begin significant engineering
work by loading every historical
artifact.

Do not automatically load every
Engineering Memory.

Use Project Memory to narrow the
context first.

Additional Engineering Memories may
be loaded when investigation reveals
that the work crosses another
documented engineering surface.

Progressive consumption is not a
restriction against reading necessary
evidence.

It is a strategy for avoiding
unnecessary context loading.

---

# Relationship to Source Code

Project Memory is accumulated
engineering knowledge.

It is not a substitute for source
code.

When current implementation behavior
matters, inspect source during the
appropriate lifecycle phase.

If source evidence conflicts with
Project Memory:

- Investigate the discrepancy.
- Determine whether the memory is
  outdated.
- Prefer current confirmed evidence.
- Preserve the discovery through the
  normal knowledge lifecycle.

Do not directly modify Project Memory
during Trace or Implement.

Update detailed Engineering Memory
through its authorized maintenance
activity.

Regenerate Project Memory separately
when justified.

---

# Recommended Project Memory Structure

The following structure is recommended.

Adapt it proportionately to the
project's actual knowledge.

The Engineering Memory Map remains
mandatory.

---

## 1. Version Information

Record:

- Project identity.
- Current Project Memory version.
- Previous version.
- Generation date.
- Generation strategy.

---

## 2. Project Overview

Provide a concise description of:

- Project purpose.
- Business scope.
- Major system responsibilities.
- Relevant project context.

Avoid detailed implementation history.

---

## 3. Current System Mental Model

Explain:

- Major systems.
- Major components.
- Responsibility boundaries.
- Dependency directions.
- Important data relationships.
- Integration relationships.

Use diagrams when they materially
improve understanding.

Do not introduce unsupported
architecture.

---

## 4. Major Domains

Identify the functional and
engineering domains supported by
accumulated knowledge.

Explain the responsibility of
each major domain.

Reference relevant Engineering
Memories.

---

## 5. Architecture and Extension Model

Describe important established:

- Architecture boundaries.
- Extension mechanisms.
- Customization ownership.
- Integration ownership.
- Persistence ownership.
- Shared application conventions.

Preserve project-level understanding.

Leave detailed implementation
knowledge in Engineering Memory.

---

## 6. Cross-Cutting Project Knowledge

Describe meaningful relationships
that span multiple engineering
domains.

Explain why those relationships
matter to future engineering work.

Preserve evidence classifications.

---

## 7. Important Decisions

Record durable project-level
decisions.

Preserve enough reasoning to
explain their significance.

Reference the detailed knowledge
sources.

---

## 8. Important Limitations and Unknowns

Preserve unresolved concerns that
may materially affect broader
project work.

Distinguish:

- Confirmed limitations.
- Inferred risks.
- Active assumptions.
- Unknown behavior.

---

## 9. Current Development Landscape

Describe areas where meaningful
engineering understanding currently
exists.

This section should explain the
project's knowledge coverage.

It is not a chronological task
history.

Do not infer that a subsystem is
complete merely because it has an
Engineering Memory.

---

## 10. Engineering Memory Map

Provide the required routing map
between engineering concerns and
detailed Engineering Memories.

Use actual memory filenames.

Explain when each memory should
be consulted.

Identify meaningful cross-domain
relationships.

---

## 11. Suggested Reading Strategy

Explain how future engineering
activities should select relevant
knowledge.

Identify primary and conditional
knowledge sources when useful.

Do not require every memory to
be loaded for every task.

---

## 12. Changes from Previous Version

When applicable, summarize material
changes in project understanding.

Examples:

- Newly represented domains.
- Revised architecture understanding.
- New cross-domain relationships.
- Updated routing.
- Resolved assumptions.
- Newly identified limitations.

Do not reproduce the complete
previous Project Memory.

---

## 13. Source Snapshot

Identify the Engineering Memory
collection represented by the
current version.

Distinguish direct source consumption
from inherited understanding.

Preserve important source limitations.

---

# Illustrative Project Memory

The following example is conceptual.

It demonstrates project-level synthesis
and knowledge routing.

It does not represent an actual
engineering project.

---

## Project Overview

The illustrative project is an
e-commerce application supporting
customer accounts, checkout, order
processing, and background operations.

---

## Current System Mental Model

    Customer Interface
            ↓
    Application Services
            ↓
    Business Operations
            ↓
    Persistence

    Business Operations
            ↓
    Event Infrastructure
            ↓
    Background Processing

This is an illustrative architecture.

An actual Project Memory must derive
its mental model from accumulated
engineering evidence.

---

## Major Domains

### Customer Management

Owns customer information and
customer-specific preferences.

Detailed knowledge:

    001_Customer_Preferences_ENGINEERING_MEMORY.md

### Order Processing

Owns order lifecycle responsibilities
and established business state
transitions.

Detailed knowledge:

    002_Order_Processing_ENGINEERING_MEMORY.md

### Background Processing

Owns established asynchronous
processing responsibilities.

Detailed knowledge:

    003_Background_Processing_ENGINEERING_MEMORY.md

---

## Cross-Cutting Understanding

Assume accumulated Engineering
Memory establishes that checkout
consumes customer-owned information
through existing application service
boundaries.

This relationship connects Customer
Management with Order Processing.

Future checkout changes involving
saved customer preferences should
therefore consult both relevant
knowledge areas when necessary.

---

## Engineering Memory Map

| Engineering concern | Primary memory | Additional context |
|---|---|---|
| Customer-owned preferences | 001_Customer_Preferences_ENGINEERING_MEMORY.md | Order Processing when checkout is affected |
| Order state transitions | 002_Order_Processing_ENGINEERING_MEMORY.md | Background Processing when asynchronous effects are involved |
| Scheduled execution | 003_Background_Processing_ENGINEERING_MEMORY.md | Relevant business-domain memory |
| Checkout preference retrieval | 001_Customer_Preferences_ENGINEERING_MEMORY.md | 002_Order_Processing_ENGINEERING_MEMORY.md |

---

## Suggested Reading Strategy

For a task introducing another
customer-owned checkout preference:

1. Read project AGENTS.md.
2. Read the latest Project Memory.
3. Identify the Customer Preferences
   routing entry.
4. Load the Customer Preferences
   Engineering Memory.
5. Load Order Processing knowledge
   if the investigation crosses
   the checkout boundary.
6. Inspect current source during
   the appropriate lifecycle phase.

Do not load unrelated background
processing knowledge unless the
engineering task establishes its
relevance.

---

# Artifact Handling

Follow applicable project AGENTS.md
for artifact resolution and ownership.

When processing a formal Project
Memory Request:

- Identify the original Request.
- Preserve the original Request.
- Resolve the project workspace.
- Identify the Engineering Memory
  collection.
- Identify existing Project Memory
  versions.
- Establish the generation strategy.
- Create the next sequential version.
- Preserve previous versions.
- Produce the required corresponding
  Response artifact.
- Include the applicable Knowledge
  Context Audit.

The generated Project Memory is the
maintained knowledge artifact.

The corresponding Response records
the generation outcome.

Do not duplicate the entire Project
Memory into the Response unless the
project explicitly requires it.

---

# Generation Response

The corresponding Response should
identify:

- Project workspace.
- Previous Project Memory version.
- Generated Project Memory version.
- Generated file location.
- Generation strategy.
- Engineering Memory inventory.
- Directly consumed sources.
- Inherited sources when applicable.
- Material knowledge changes.
- Routing changes.
- Important limitations.
- Preservation of previous versions.
- Generation status.

Do not claim successful generation
when the required write operation
failed.

---

# Knowledge Context Audit

When required by project instructions,
record actual knowledge consumption.

Identify:

- Project AGENTS.md.
- Invoked skill.
- Current Request.
- Previous Project Memory.
- Engineering Memories read directly.
- Engineering Memories represented
  through inherited understanding.
- Historical evidence consulted.
- Material unavailable sources.

Distinguish inventory discovery from
actual content consumption.

Do not claim that all Engineering
Memories were read when incremental
generation reused previous synthesis.

---

# Ownership

Only the authorized `project-memory`
capability may generate a new
Project Memory version.

Normal engineering lifecycle phases
treat Project Memory as read-only.

Do not modify:

- Application source.
- Original Request.
- Historical engineering artifacts.
- Engineering Memories.
- Previous Project Memory versions.
- Project Knowledge.
- Project instructions.
- Reusable engineering skills.

Respect explicit restrictions on
artifact writing.

Before concluding, confirm that
the new Project Memory and required
Response were successfully written.

---

# Generation Status

Use an accurate generation status.

Applicable outcomes include:

    CREATED

    GENERATED

    BLOCKED

CREATED means the initial Project
Memory version was established.

GENERATED means a new sequential
version was successfully created.

BLOCKED means a material limitation
prevented safe or meaningful
generation.

When generation is blocked, preserve
the available findings in the
authorized Response.

Do not create a misleadingly complete
Project Memory from insufficient
source knowledge.

---

# Completion Criteria

Project Memory generation is complete
when:

- Applicable project guidance was
  consumed.
- The Engineering Memory collection
  was established.
- The generation strategy was
  accurately recorded.
- The current project mental model
  is coherent.
- Major domains are understandable.
- Important architecture boundaries
  are visible.
- Cross-domain relationships are
  preserved.
- Important project-wide decisions
  are represented.
- Material limitations and unknowns
  remain visible.
- Confirmed knowledge remains
  distinguishable from assumptions
  and inferences.
- Every current Engineering Memory
  is discoverable through the
  Engineering Memory Map.
- Routing references point to actual
  knowledge sources.
- The source snapshot accurately
  describes the knowledge basis.
- Detailed technical knowledge
  remains owned by Engineering
  Memory.
- The document remains substantially
  smaller than the combined
  Engineering Memories.
- Exactly one new sequential
  Project Memory version was created.
- Previous versions remain unchanged.
- The required generation Response
  was produced.
- Unrelated artifacts remain
  preserved.

Completeness is measured by the
quality of project understanding
and knowledge routing.

It is not measured by the amount
of historical information copied
into the document.

---

# Final Principle

Project Memory is the project's map,
not the entire territory.

Historical artifacts preserve evidence.

Engineering Memory preserves detailed
understanding.

Project Memory tells future engineers:

- Where they are.
- What matters at the project level.
- Which detailed knowledge is relevant.
- Where to look next.

The objective is:

    Less unnecessary context
            +
    Better knowledge routing
            +
    Preserved understanding
            +
    Stronger engineering continuity
