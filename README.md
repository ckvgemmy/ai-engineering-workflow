# AI Engineering Workflow

A human-guided AI engineering framework for structured software development, agent-based execution, automated evidence preservation, and persistent project knowledge.

> Engineering work should accumulate understanding, not just produce code.

## Overview

AI coding agents can investigate systems, generate code, and perform complex engineering activities.

However, effective software engineering requires more than code generation. It requires understanding existing systems, establishing requirements, preserving architecture, verifying correctness, and learning from previous engineering discoveries.

AI Engineering Workflow is a reusable framework developed through practical software engineering experience to address these challenges.

It combines human engineering judgment, ChatGPT-assisted reasoning, Codex-based execution, engineering automation, and persistent project knowledge into a structured collaboration model.

The objective is not fully autonomous software development.

The objective is to make AI-assisted engineering more reliable, understandable, maintainable, and cumulative.

---

## 1. What I Built

The framework consists of four complementary capabilities.

| Capability | Implementation |
|---|---|
| Engineering Methodology | 10 specialized engineering skills covering development, verification, and knowledge preservation |
| Agent Governance | Global and project-specific AGENTS.md instructions |
| Engineering Automation | Project-aware Codex launcher and automated execution transcript preservation |
| Persistent Knowledge | Four complementary knowledge products supporting understanding and context reuse |

### Technology Stack

- ChatGPT
- OpenAI Codex CLI
- Python
- Zsh
- Markdown
- Mermaid
- JSONL
- Git
- Google Drive (optional)

The framework is independent of any particular application programming language, database, or software architecture.

---

## 2. Practical Application

This framework evolved through hands-on software engineering work rather than as a purely theoretical exercise.

Relevant engineering areas include:

- Enterprise e-commerce development.
- Existing application customization.
- Enterprise system and API integration.
- Business process automation.
- Source code investigation.
- Architecture-preserving implementation.
- Runtime troubleshooting.
- Technical verification.
- Engineering documentation.
- Persistent project knowledge.

The framework was developed to address recurring challenges encountered while working with AI coding agents in real engineering environments.

This repository presents a generalized, reusable version of that workflow.

Proprietary application source code, client data, confidential integration details, and private engineering knowledge are intentionally excluded.

---

## 3. The Problem

AI-assisted software development introduces challenges that extend beyond generating correct code.

| Engineering challenge | Framework response |
|---|---|
| AI implements before understanding the system | Separate Requirement, Trace, and Implement activities |
| AI makes unsupported assumptions | Evidence discipline and explicit clarification |
| Changes expand beyond the intended scope | Project governance and architectural boundaries |
| Successful compilation is mistaken for correctness | Progressive technical verification |
| Project context disappears between sessions | Persistent Engineering Memory |
| Previous engineering mistakes are repeated | Evidence-backed preventive guardrails |
| Accumulated documentation becomes difficult to consume | Project Memory and knowledge routing |
| ChatGPT and coding agents have different context | Consolidated Project Knowledge |
| Important execution details are lost | Automated transcript preservation |
| Engineering environments require repeated configuration | Project-aware Codex launcher |

These challenges cannot be addressed through prompt engineering alone.

They require a combination of engineering methodology, governance, practical automation, and knowledge architecture.

---

## 4. The Solution

The framework separates engineering reasoning, execution, governance, automation, and knowledge preservation.

~~~mermaid
flowchart TD
    H["Human Engineer"] <--> C["ChatGPT<br/>Reasoning and Collaboration"]

    C --> R["Structured Engineering Request"]
    R --> E["Codex<br/>Engineering Execution"]

    G["AGENTS.md<br/>Engineering Governance"] --> E
    S["Engineering Skills<br/>Specialized Methodology"] --> E
    A["pcodex<br/>Project-aware Launcher"] --> E

    E --> SRC["Application Source Repository"]
    E --> RESP["Engineering Response"]
    E --> STOP["Stop Hook"]
    STOP --> LOG["Execution Transcript"]

    R --> EM["Engineering Memory"]
    RESP --> EM
    LOG --> EM

    EM --> PM["Project Memory"]

    EM --> PK["Project Knowledge"]
    PM --> PK
    LK["Living Knowledge"] --> PK

    PK --> C
    PM -. Knowledge Routing .-> E
    EM -. Relevant Technical Context .-> E
~~~

The architecture establishes complementary responsibilities.

| Participant | Responsibility |
|---|---|
| Human Engineer | Engineering intent, judgment, authorization, and acceptance |
| ChatGPT | Reasoning, clarification, requirements, and interpretation of findings |
| Codex | Source investigation, implementation, and technical verification |
| AGENTS.md | Engineering governance and project operating constraints |
| Engineering Skills | Specialized engineering methodology |
| Automation | Execution environment and evidence preservation |
| Knowledge Documents | Persistent understanding across engineering sessions |

ChatGPT and Codex are complementary rather than interchangeable.

The human engineer controls the collaboration between them.

The diagram represents logical responsibilities and knowledge flow, not an automatically executed pipeline.

**Detailed documentation:** [System Architecture](docs/architecture.md)

---

## 5. Engineering Lifecycle

Engineering work is separated into focused activities with distinct responsibilities.

~~~mermaid
flowchart TD
    C["Clarify"]

    R["Requirement"] --> T["Trace"]
    T --> I["Implement"]
    I --> V["Verify"]
    V --> M["Manual Test"]
    M --> D["Document Learning"]
    D --> E["Engineering Memory"]

    C <-.-> R
    C <-.-> T
    C <-.-> I
    C <-.-> V
    C <-.-> M

    V -. Correction Required .-> I
    M -. Correction Required .-> I
~~~

| Activity | Responsibility |
|---|---|
| Clarify | Resolve meaningful uncertainty |
| Requirement | Establish intended behavior and acceptance expectations |
| Trace | Understand existing system behavior, architecture, and constraints |
| Implement | Perform focused, architecture-preserving changes |
| Verify | Establish technical evidence of correctness |
| Manual Test | Support human observation and acceptance |
| Document Learning | Preserve discoveries and the evolution of understanding |
| Engineering Memory | Maintain durable technical understanding |

### Why Separate Engineering Activities?

A general-purpose AI coding instruction can easily combine conflicting responsibilities.

For example:

- Investigation should establish understanding before implementation.
- Implementation should remain within the authorized scope.
- Verification should independently establish correctness rather than silently modify the implementation.
- Knowledge preservation should capture understanding rather than introduce new development.

Separating these activities makes AI-assisted engineering more explicit and controllable.

The lifecycle remains human-guided.

Activities may be repeated, omitted when justified, or revisited when new evidence changes the understanding.

**Detailed documentation:** [Engineering Lifecycle](docs/engineering-lifecycle.md)

---

## 6. Ten Specialized Engineering Skills

The framework provides ten reusable engineering skills.

Each skill defines its purpose, responsibilities, inputs, boundaries, evidence expectations, and completion criteria.

### Engineering Delivery

| Skill | Purpose |
|---|---|
| [Clarify](skills/clarify/SKILL.md) | Resolve uncertainty without unnecessary investigation or implementation |
| [Requirement](skills/requirement/SKILL.md) | Establish intended behavior and acceptance expectations |
| [Trace](skills/trace/SKILL.md) | Investigate existing architecture, execution paths, constraints, and root causes |
| [Implement](skills/implement/SKILL.md) | Perform focused changes while preserving established architecture |
| [Verify](skills/verify/SKILL.md) | Establish technical evidence through proportionate verification |
| [Manual Test](skills/manual-test/SKILL.md) | Produce meaningful manual testing guidance |

### Knowledge Preservation

| Skill | Purpose |
|---|---|
| [Document Learning](skills/document-learning/SKILL.md) | Preserve discoveries, failed assumptions, and the engineering journey |
| [Engineering Memory](skills/engineering-memory/SKILL.md) | Maintain detailed technical understanding and preventive guardrails |
| [Project Memory](skills/project-memory/SKILL.md) | Establish project-level orientation and knowledge routing |
| [Project Knowledge](skills/project-knowledge/SKILL.md) | Consolidate project understanding for broader AI collaboration |

In a compatible Codex environment, individual skills can be explicitly invoked.

~~~text
$requirement
$trace
$implement
$verify
$engineering-memory
~~~

These are specialized engineering methodologies rather than ten independently operating autonomous agents.

The human engineer determines which skill is appropriate for the current engineering activity.

---

## 7. Agent Governance

The framework uses two levels of AGENTS.md instructions.

~~~mermaid
flowchart TD
    G["Global AGENTS.md<br/>Engineering Principles"]
    P["Project AGENTS.md<br/>Project-specific Governance"]
    S["Invoked SKILL.md<br/>Engineering Methodology"]
    R["Current Request<br/>Authorized Engineering Intent"]

    G --> E["Engineering Agent"]
    P --> E
    S --> E
    R --> E
~~~

### Global Governance

Defines reusable engineering principles across projects.

- Understand before changing.
- Fix root causes rather than symptoms.
- Prefer evidence over assumptions.
- Preserve maintainability.
- Keep changes focused.
- State assumptions and unknowns.

[Global AGENTS.md](agents/global/AGENTS.md)

### Project Governance

Defines application-specific operating constraints.

- Architectural boundaries.
- Source repository ownership.
- Extension and customization conventions.
- Engineering lifecycle behavior.
- Verification expectations.
- Knowledge consumption.
- Project-specific preventive guardrails.

[Project AGENTS.md Template](agents/templates/AGENTS.md)

Governance establishes how engineering work must operate.

Skills establish how a particular engineering activity should be performed.

The current Request establishes what the human engineer has authorized.

These responsibilities complement one another.

---

## 8. Engineering Automation

The framework includes two automation components developed to reduce repetitive engineering activities and preserve execution evidence.

### 8.1 Project-Aware Codex Launcher

Source: [pcodex.zsh](automation/pcodex.zsh)

#### Problem

Engineering artifacts and application source code are maintained in separate workspaces.

Starting Codex from the engineering workspace does not automatically establish the intended writable access to the application source repository.

Repeated manual configuration introduces unnecessary friction.

#### Solution

The `pcodex` launcher reads the project's `.codex-source` configuration, validates the source directory, and starts Codex with the application source registered as an additional writable directory.

~~~mermaid
flowchart LR
    W["Build Specs Workspace"] --> P[".codex-source"]
    P --> L["pcodex"]
    L --> C["Codex Session"]
    C --> W
    C --> S["Application Source"]
~~~

Usage:

~~~bash
cd "$HOME/projects/example-build-specs"
pcodex
~~~

The launcher uses workspace-write sandbox configuration and retains the Build Specs working directory.

This allows a reusable execution mechanism to support multiple engineering projects.

Writable access is a technical capability, not authorization to modify source code during every engineering activity.

### 8.2 Automated Execution Transcript Preservation

Source: [stop-hook.py](automation/stop-hook.py)

#### Problem

A final engineering response does not necessarily preserve every investigation path, failed assumption, tool result, or intermediate discovery.

Important execution evidence can be lost when the engineering session ends.

#### Solution

A Python-based Codex Stop Hook preserves the available execution transcript at a configured project destination.

~~~mermaid
flowchart LR
    E["Codex Execution"] --> S["Stop Event"]
    S --> H["Python Stop Hook"]
    T["Session Transcript"] --> H
    P[".codex-log-target"] --> H
    H --> V["Validation and Staged Copy"]
    V --> L["Preserved JSONL Log"]
~~~

The hook includes defensive measures such as:

- Workspace discovery.
- Destination path validation.
- Resolved path containment checks.
- Expected filename validation.
- Source and destination identity checks.
- Temporary-file staging.
- Destination replacement after successful copying.
- Explicit error reporting.

The hook preserves available execution evidence without interpreting or summarizing its contents.

Transcript preservation uses cumulative session snapshots rather than isolated Request-specific event segmentation.

---

## 9. Engineering Evidence Model

Engineering work produces three complementary artifacts.

~~~mermaid
flowchart LR
    R["Request<br/>Engineering Intent"]
    S["Response<br/>Engineering Findings"]
    L["Log<br/>Execution Evidence"]

    R --> M["Engineering Memory"]
    S --> M
    L --> M
~~~

| Artifact | Question answered |
|---|---|
| Request | What did we intend to accomplish? |
| Response | What did we establish or implement? |
| Log | What available execution evidence explains how we arrived there? |
| Engineering Memory | What remains important to understand? |

Illustrative engineering artifact structure:

~~~text
Task/
└── 001_Customer_Preferences/
    ├── 001_Requirement_Request.md
    ├── 001_Requirement_Response.md
    ├── 002_Trace_Request.md
    ├── 002_Trace_Response.md
    ├── 002_Trace_Request_Log.jsonl
    ├── 003_Implement_Request.md
    └── 003_Implement_Response.md
~~~

This separation preserves engineering intent, findings, and available execution evidence.

The objective is not to retain every historical detail in active AI context.

The objective is to preserve what future engineering work needs to understand.

---

## 10. Persistent Knowledge Architecture

One of the central objectives of the framework is to make engineering understanding cumulative.

AI conversations and coding sessions are temporary.

Engineering knowledge should not be.

The framework maintains four complementary knowledge products.

~~~mermaid
flowchart TD
    A["Historical Engineering Artifacts"] --> EM["Engineering Memory"]

    EM --> PM["Project Memory"]

    EM --> PK["Project Knowledge"]
    PM --> PK
    LK["Living Knowledge"] --> PK

    PM --> E["Future Engineering Execution"]
    EM --> E

    PK --> C["Future ChatGPT Collaboration"]
~~~

| Knowledge product | Responsibility |
|---|---|
| Living Knowledge | Human-oriented understanding, learning, and reflection |
| Engineering Memory | Detailed durable technical understanding |
| Project Memory | Project-level orientation and knowledge routing |
| Project Knowledge | Consolidated understanding for broader AI collaboration |

### Engineering Memory

Preserves important engineering discoveries, architectural decisions, runtime behavior, limitations, and preventive guardrails.

### Project Memory

Provides a project-level mental model and directs future engineering activities toward relevant Engineering Memories.

### Project Knowledge

Consolidates maintained technical and human-oriented knowledge for future ChatGPT-assisted reasoning and collaboration.

### Living Knowledge

Preserves human understanding, domain concepts, architectural explanations, and learning journeys.

### Progressive Context Consumption

Rather than loading every historical engineering document into every AI session, the framework uses knowledge routing.

~~~mermaid
flowchart LR
    A["Project AGENTS.md"]
    A --> P["Project Memory"]
    P --> R["Relevant Engineering Concern"]
    R --> M["Relevant Engineering Memories"]
    M --> E["Current Engineering Activity"]
~~~

This allows detailed knowledge to remain available without requiring all of it to be consumed simultaneously.

It is a context selection strategy rather than a claim of measured token savings.

**Detailed documentation:** [Knowledge Architecture](docs/knowledge-architecture.md)

---

## 11. Example: Turning Engineering Discoveries into Reusable Knowledge

Consider an illustrative engineering scenario.

An application modification compiles successfully but fails when a runtime-loaded template is rendered.

A conventional workflow may stop after correcting the immediate error.

Within this framework, the engineering activity also preserves the underlying discovery.

| Knowledge element | Example |
|---|---|
| Confirmed understanding | Successful compilation does not establish successful runtime template rendering |
| Risk | Runtime dependencies may remain unresolved despite a successful build |
| Preventive guardrail | Inspect template dependencies and runtime resolution when modifying runtime-loaded templates |
| Evidence boundary | Compilation alone is insufficient to establish runtime correctness |
| Strongest verification | Successful rendering through the actual application execution path |

This knowledge can inform future engineering activities involving similar runtime behavior.

The immediate task may be complete, but its engineering value continues through maintained knowledge.

This example illustrates the methodology. It is not an independently executed demonstration included in this repository.

---

## 12. Typical Engineering Workflow

A typical engineering activity follows a human-guided sequence:

1. Discuss the engineering objective with ChatGPT.
2. Establish or clarify the requirement.
3. Create a structured engineering Request.
4. Select the intended transcript destination.
5. Start Codex using `pcodex`.
6. Invoke the relevant engineering skill.
7. Perform the authorized engineering activity.
8. Review the generated Response.
9. Confirm that the execution transcript was preserved.
10. Discuss the findings and determine the next activity.
11. Perform technical verification and human acceptance when applicable.
12. Preserve meaningful engineering discoveries.
13. Maintain Engineering Memory when justified.

Project Memory and Project Knowledge are maintained separately when accumulated understanding changes sufficiently.

Automation supports engineering work without removing human judgment or authorization.

---

## 13. Engineering Outcomes

The framework is designed to provide the following practical engineering capabilities.

| Capability | Engineering value |
|---|---|
| Structured lifecycle | Separates understanding, implementation, and verification |
| Agent governance | Makes engineering boundaries and responsibilities explicit |
| Specialized skills | Provides reusable methodology across engineering activities |
| Project-aware execution | Reduces repetitive workspace configuration |
| Automated transcript preservation | Retains available execution evidence |
| Engineering Memory | Preserves technical discoveries and preventive knowledge |
| Project Memory | Supports project orientation and targeted knowledge consumption |
| Project Knowledge | Supports context reuse between reasoning and execution environments |

The framework has evolved through practical software engineering activities.

However, formal quantitative evaluation has not yet been conducted for:

- Productivity improvement.
- Defect reduction.
- Engineering completion time.
- Token consumption.
- Knowledge retrieval accuracy.

The intended benefits are architectural and methodological.

Quantitative performance claims require separate evaluation.

---

## 14. Getting Started

The framework can be adopted progressively.

It is not necessary to install every component immediately.

### Stage 1 — Engineering Governance

Review and adapt:

- [Global AGENTS.md](agents/global/AGENTS.md)
- [Project AGENTS.md Template](agents/templates/AGENTS.md)
- [Engineering Skills](skills/)

### Stage 2 — Workspace Configuration

Establish separate locations for:

- Application source code.
- Engineering artifacts.
- Persistent project knowledge.

Configure the relevant project pointers.

| Configuration | Responsibility |
|---|---|
| `.codex-source` | Application source repository |
| `.codex-agents` | Authoritative project AGENTS.md |
| `.codex-log-target` | Active execution transcript destination |
| `.codex-living-knowledge.codex-source` | Living Knowledge collection |

These are custom framework conventions, not built-in Codex configuration files.

### Stage 3 — Skill Installation

Install or link the reusable skills into a location supported by the configured Codex environment.

Review existing agent instructions before introducing new configuration.

### Stage 4 — Execution Automation

Configure:

- [Project-aware launcher](automation/pcodex.zsh)
- [Transcript preservation hook](automation/stop-hook.py)
- Compatible Codex Stop Hook registration.

Perform controlled verification in a disposable workspace before relying on the automation.

### Stage 5 — Persistent Knowledge

Establish the relevant knowledge locations:

~~~text
engineering_memory/
project_memory/
project-knowledge/
~~~

Maintain knowledge progressively as meaningful engineering discoveries accumulate.

### Stage 6 — Knowledge Feedback

Generate and publish Project Knowledge for the authorized reasoning environment.

Confirm that the intended consumer retrieves the expected version.

Successful local publication does not guarantee successful external synchronization or retrieval.

The engineering methodology can also be adopted independently of the automation components.

---

## 15. Repository Structure

~~~text
ai-engineering-workflow/
│
├── README.md
│
├── docs/
│   ├── architecture.md
│   ├── engineering-lifecycle.md
│   └── knowledge-architecture.md
│
├── agents/
│   ├── global/
│   │   └── AGENTS.md
│   └── templates/
│       └── AGENTS.md
│
├── skills/
│   ├── clarify/
│   ├── requirement/
│   ├── trace/
│   ├── implement/
│   ├── verify/
│   ├── manual-test/
│   ├── document-learning/
│   ├── engineering-memory/
│   ├── project-memory/
│   └── project-knowledge/
│
└── automation/
    ├── pcodex.zsh
    └── stop-hook.py
~~~

---

## 16. Documentation

Explore the detailed framework documentation according to your area of interest.

| Document | Description |
|---|---|
| [System Architecture](docs/architecture.md) | Architectural layers, component responsibilities, design decisions, and trade-offs |
| [Engineering Lifecycle](docs/engineering-lifecycle.md) | Engineering activities, human decision gates, progressive verification, and evidence preservation |
| [Knowledge Architecture](docs/knowledge-architecture.md) | Persistent knowledge products, preventive guardrails, progressive context consumption, and knowledge maintenance |
| [Global AGENTS.md](agents/global/AGENTS.md) | Reusable engineering principles |
| [Project AGENTS.md Template](agents/templates/AGENTS.md) | Adaptable project-specific engineering governance |
| [Engineering Skills](skills/) | Specialized engineering methodologies |
| [Automation Components](automation/) | Project-aware execution and transcript preservation |

---

## 17. Engineering Philosophy

The framework is guided by seven principles.

### Understand Before Changing

Investigate existing system behavior before introducing changes.

### Fix Root Causes, Not Symptoms

Identify the mechanism responsible for the observed problem.

### Prefer Evidence Over Assumptions

Distinguish confirmed facts, observations, inferences, assumptions, and unknowns.

### Preserve Existing Architecture

Reuse established responsibilities, patterns, and extension mechanisms.

### Verify Progressively

Use verification methods proportionate to engineering risk and understand what each method establishes.

### Keep Humans in Control

Humans establish engineering intent, authorize activities, and determine final acceptance.

### Preserve Understanding

Future engineering work should benefit from previous discoveries rather than repeatedly starting from scratch.

---

## 18. Design Trade-offs and Limitations

The framework deliberately prioritizes engineering understanding and human control.

Important limitations include:

- Human participation remains necessary.
- Agent instructions guide behavior but do not guarantee perfect compliance.
- Persistent knowledge requires maintenance and validation.
- Knowledge routing depends on the quality and relevance of maintained documents.
- Execution transcripts may contain cumulative session content.
- The reference hook does not coordinate concurrent sessions targeting the same destination.
- Codex CLI options, hook schemas, and skill discovery behavior may change.
- The reference launcher targets Zsh-based environments.
- External knowledge synchronization and retrieval require independent confirmation.
- Engineering artifacts and transcripts must be reviewed for sensitive information before publication.

The framework does not replace operating system permissions, sandbox enforcement, security controls, or engineering judgment.

---

## 19. Project Status

This repository presents a curated and generalized version of a personal AI engineering workflow developed through practical software engineering experience.

The repository includes:

- Engineering methodology documentation.
- Reusable agent governance instructions.
- Ten specialized engineering skills.
- A project-aware Codex launcher.
- An automated execution transcript preservation hook.
- Persistent knowledge architecture.

The public-facing skill definitions and automation scripts are adapted reference implementations.

They are not guaranteed to be identical to the original private working environment.

The complete public repository has not yet been independently validated as an end-to-end installation.

### Future Development

- Reproducible demonstration project.
- Sanitized engineering case studies.
- Automated launcher and Stop Hook tests.
- Cross-platform installation support.
- Automated knowledge freshness checks.
- Improved transcript attribution.
- Formal evaluation of engineering outcomes.

---

## 20. Author

**Chen Kel Vin**

Software Engineer

Interests:

- AI-assisted software engineering.
- Software architecture.
- Enterprise system integration.
- Engineering automation.
- Persistent engineering knowledge.
- Human-AI collaboration.
- Sustainable engineering workflows.

This framework reflects an ongoing exploration of how AI can support not only software development, but also the accumulation and preservation of engineering understanding.

---

> The engineering task may end, but the understanding should remain.
