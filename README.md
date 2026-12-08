# AI Engineering Workflow

> Engineering work should accumulate understanding, not just produce code.

A human-guided AI engineering framework that integrates structured software
development, AI-assisted execution, automated evidence preservation, and
persistent project knowledge.

Developed through practical software engineering experience, this framework
explores how AI can become a long-term engineering collaborator rather than
simply a code generation tool.

## Motivation

As a software engineer, I started using AI to help me understand unfamiliar
codebases, investigate technical problems, implement features, and document
engineering decisions.

Over time, I encountered a recurring problem.

Although AI could help solve individual engineering tasks, the understanding
gained during those tasks was often scattered across conversations, execution
sessions, and documentation.

Starting a new session frequently meant reconstructing context that had
already been established.

The challenge was not simply generating better code.

It was preserving engineering understanding and making it available when
the next engineering problem arrived.

This framework grew from that need.

## Documentation

| Document | Description |
|---|---|
| [System Architecture](docs/architecture.md) | Architectural layers, component responsibilities, design decisions, knowledge architecture, and engineering trade-offs |

## Engineering Philosophy

The framework is built around several principles:

- Understand before changing.
- Gather evidence instead of guessing.
- Fix root causes rather than symptoms.
- Preserve existing architecture unless change is justified.
- Separate confirmed facts, assumptions, and unresolved questions.
- Verify implementation independently.
- Preserve meaningful engineering discoveries.
- Keep humans responsible for engineering decisions.

AI assists the engineering process, but does not replace engineering judgment.

## Architecture

The framework separates human reasoning, engineering execution, evidence
preservation, and knowledge maintenance into cooperating components.

```mermaid
flowchart TD
    H["Human Engineer"] <--> C["ChatGPT<br/>Reasoning and Collaboration"]

    C --> R["Engineering Request"]
    R --> X["Codex<br/>Engineering Execution"]

    A["Project Instructions"] --> X
    S["Engineering Skills"] --> X
    PM["Project Memory"] --> X

    X <--> SRC["Application Source"]
    X --> E["Engineering Response"]
    X --> L["Execution Transcript"]

    R --> EM["Engineering Memory"]
    E --> EM
    L --> EM

    EM --> PM
    EM --> PK["Project Knowledge"]
    PM --> PK
    LK["Living Knowledge"] --> PK

    PK --> C
```

The architecture creates a knowledge feedback loop.

Engineering activities produce evidence. Evidence becomes durable
engineering understanding. That understanding informs future engineering
activities and AI collaboration.

## Separation of AI Responsibilities

The framework uses two complementary AI environments.

| Environment | Responsibility |
|---|---|
| ChatGPT | Reasoning, requirements, architecture discussions, engineering review, and human collaboration |
| Codex | Repository investigation, implementation, verification, artifact generation, and knowledge maintenance |

This separation allows engineering decisions to remain deliberate while
execution is guided by explicit requirements, project instructions,
and specialized engineering skills.

## Engineering Lifecycle

Engineering work is organized into defined activities.

```mermaid
flowchart LR
    C["Clarify"] --> R["Requirement"]
    R --> T["Trace"]
    T --> I["Implement"]
    I --> V["Verify"]
    V --> M["Manual Test"]
    M --> D["Document Learning"]
    D --> E["Engineering Memory"]
```

| Activity | Purpose |
|---|---|
| Clarify | Resolve ambiguity and establish understanding |
| Requirement | Define the intended engineering outcome |
| Trace | Investigate existing behavior and gather evidence |
| Implement | Execute the authorized engineering change |
| Verify | Independently evaluate implementation correctness |
| Manual Test | Validate behavior through runtime and human observation |
| Document Learning | Preserve meaningful task-specific discoveries |
| Engineering Memory | Consolidate durable technical understanding |

The lifecycle is human-guided.

Activities are selected according to the engineering problem rather than
automatically executed as an uninterrupted pipeline.

## Engineering Artifacts

Engineering activities are documented through three complementary artifacts.

```text
Task/
└── Example_Workstream/
    ├── 001_Trace_Request.md
    ├── 001_Trace_Response.md
    └── 001_Trace_Request_Log.jsonl
```

| Artifact | Responsibility |
|---|---|
| Request | Engineering intent, requirements, scope, and constraints |
| Response | Structured findings, decisions, outcomes, and limitations |
| Execution Log | Supporting execution history and investigation evidence |

The Request establishes what the agent is authorized to do.

The Response preserves the engineering outcome.

The execution log preserves supporting evidence of how that outcome
was reached.

These artifacts allow engineering understanding to survive beyond
individual AI sessions.

## Knowledge Architecture

A central feature of the framework is its separation of knowledge into
different layers.

Each layer serves a distinct purpose.

```mermaid
flowchart TD
    E["Historical Engineering Evidence"] --> EM["Engineering Memory"]

    EM --> PM["Project Memory"]

    EM --> PK["Project Knowledge"]
    PM --> PK
    LK["Living Knowledge"] --> PK

    PM --> A["Engineering Agents"]
    PK --> C["ChatGPT Collaboration"]
```

### Living Knowledge

Human-maintained understanding accumulated through research, discussions,
business analysis, technical exploration, and experience.

Living Knowledge may include confirmed findings, conceptual models,
proposals, assumptions, and unresolved questions.

### Engineering Memory

Durable technical understanding derived from engineering activities.

It preserves:

- Confirmed engineering findings.
- Root causes and technical discoveries.
- Understanding evolution.
- Architecture boundaries.
- Preventive engineering guardrails.
- Known limitations.
- Unresolved technical questions.

Engineering Memory is more than a historical task summary.

Its purpose is to make previous engineering discoveries useful to
future engineering activities.

### Project Memory

A maintained project-level mental model and knowledge routing layer.

Project Memory helps engineering agents understand:

- The overall system architecture.
- Important project decisions.
- Engineering boundaries.
- Relevant knowledge domains.
- Which Engineering Memories should be consulted.

Rather than loading every historical document into every AI session,
agents can progressively discover the knowledge relevant to the
current engineering problem.

### Project Knowledge

A synthesized project source designed for ChatGPT collaboration.

It combines:

- Engineering Memory.
- Project Memory.
- Living Knowledge.

Project Knowledge brings technical discoveries and human understanding
together, allowing future conversations to build upon accumulated
project knowledge.

## Reusable Engineering Skills

The framework includes ten specialized engineering skills.

| Skill | Responsibility |
|---|---|
| `clarify` | Resolve ambiguity |
| `requirement` | Establish engineering requirements |
| `trace` | Investigate source behavior |
| `implement` | Execute authorized changes |
| `verify` | Evaluate implementation evidence |
| `manual-test` | Establish runtime acceptance checks |
| `document-learning` | Preserve engineering discoveries |
| `engineering-memory` | Maintain durable technical understanding |
| `project-memory` | Maintain project context and knowledge routing |
| `project-knowledge` | Generate ChatGPT-oriented project knowledge |

Skills define specialized engineering methodologies and are maintained
independently of individual application repositories.

## Workspace Design

The framework separates the engineering workspace from the application
source repository.

```text
Engineering Workspace/
├── .codex-agents
├── .codex-source
├── .codex-log-target
├── Task/
├── engineering_memory/
├── project_memory/
└── project-knowledge/

Application Repository/
├── Source Code
├── Tests
└── Application Configuration
```

The engineering workspace owns intent, evidence, documentation, and
accumulated understanding.

The application repository owns executable application source.

Configuration pointers connect these independent locations.

This separation allows the engineering framework to be reused across
different projects without embedding its complete workflow into each
application repository.

## Workflow Automation

Custom automation reduces repetitive engineering operations.

| Component | Responsibility |
|---|---|
| Project-aware launcher | Resolve the application repository and establish the Codex workspace |
| Stop Hook | Automatically preserve execution transcripts |
| Keyboard automation | Establish the active engineering context from selected Request files |
| Symbolic links | Connect centralized engineering skills and instructions to local environments |
| Git | Preserve framework evolution and version history |

Automation supports engineering execution without removing human
decision-making boundaries.

## Technology Stack

| Technology | Usage |
|---|---|
| ChatGPT | Reasoning and engineering collaboration |
| OpenAI Codex CLI | Agent-based engineering execution |
| Markdown | Engineering artifacts and knowledge representation |
| Python | Workflow automation and transcript preservation |
| Shell Scripting | Project-aware execution environment |
| Hammerspoon / Lua | macOS workflow automation |
| AutoHotkey | Earlier Windows workflow automation |
| Git | Framework version control |
| Google Drive | Centralized framework and knowledge synchronization |
| Mermaid | Architecture and workflow documentation |

## Practical Application

This framework has evolved through practical software engineering work,
including:

- Existing codebase investigation.
- E-commerce platform customization.
- Enterprise API integration.
- Business workflow analysis.
- Root cause investigation.
- Implementation and verification.
- Technical documentation.
- Long-term project knowledge maintenance.

The core workflow has been used on Windows and substantially restored
on macOS.

Operating-system-specific automation can change while the underlying
engineering methodology and knowledge architecture remain reusable.

## Current Limitations

This framework is an evolving personal engineering system.

It is not intended to be a fully autonomous software development platform.

Current limitations and areas of ongoing exploration include:

- Human-mediated handover between ChatGPT and Codex.
- Cumulative execution transcripts rather than isolated task-level logs.
- Maintaining consistency between evolving instructions and skills.
- Preventing knowledge synthesis from inheriting incorrect assumptions.
- Managing context relevance as project knowledge grows.
- Verifying that generated project knowledge reaches the intended
  AI collaboration environment.

Engineering knowledge remains subject to verification against actual
source code, runtime behavior, and business requirements.

## Repository Roadmap

This public repository is being curated from a personal engineering
environment.

Planned contents include:

- Engineering architecture documentation.
- Engineering lifecycle methodology.
- Reusable agent instructions.
- Specialized engineering skills.
- Workflow automation scripts.
- Environment setup and replication guides.
- A reproducible engineering demonstration.
- Examples of persistent engineering knowledge.

Client-specific source code, confidential business information,
and private engineering evidence are excluded from this showcase.

## Project Status

**Active development and documentation**

The underlying workflow is used in practical engineering activities.

This repository documents its architecture, methodology, reusable
components, and ongoing evolution.

## Author

**Chen Kel Vin**

Software Engineer | AI Integration & Business Automation

My interests include software architecture, systems integration,
workflow automation, AI-assisted engineering, and persistent
engineering knowledge.

I am particularly interested in how engineering systems can preserve
understanding over time, allowing future work to build upon previous
discoveries rather than repeatedly starting from scratch.

---

*The engineering task may end, but the understanding should remain.*
