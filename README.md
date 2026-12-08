# AI Engineering Workflow

A human-guided AI engineering framework for structured software development, agent-based execution, automated evidence preservation, and persistent project knowledge.

> Engineering work should accumulate understanding, not just produce code.

## Overview

AI coding agents are capable of investigating systems, generating code, and performing engineering activities.

However, effective software engineering requires more than code generation.

It requires:

- Understanding existing system behavior.
- Establishing clear engineering requirements.
- Preserving architectural boundaries.
- Making evidence-based decisions.
- Verifying implementation correctness.
- Learning from engineering discoveries.
- Maintaining knowledge across engineering sessions.

This repository presents a reusable engineering framework designed to address these responsibilities through structured collaboration between humans, ChatGPT, and Codex.

The framework combines:

- Human-guided engineering reasoning.
- Structured engineering lifecycle.
- Reusable AI agent instructions.
- Ten specialized engineering skills.
- Project-aware execution environments.
- Automated execution transcript preservation.
- Persistent engineering knowledge.
- Progressive context consumption.
- Knowledge feedback between engineering and reasoning environments.

The objective is not fully autonomous software development.

The objective is to make AI-assisted engineering more disciplined, understandable, maintainable, and cumulative.

---

## 1. The Problem

AI-assisted software development introduces several challenges.

| Challenge | Framework response |
|---|---|
| AI implements before understanding | Separate Requirement, Trace, and Implement |
| AI makes unsupported assumptions | Evidence discipline and Clarify skill |
| Changes expand beyond intended scope | Project instructions and architecture boundaries |
| Successful compilation is mistaken for correctness | Progressive verification |
| Engineering context disappears between sessions | Persistent Engineering Memory |
| Previous mistakes are repeated | Evidence-backed preventive guardrails |
| Accumulated documentation becomes difficult to consume | Project Memory and knowledge routing |
| ChatGPT and coding agents have different context | Project Knowledge synthesis |
| Execution details are lost | Automated transcript preservation |
| Engineering environments require repeated manual configuration | Project-aware Codex launcher |

The framework addresses these problems through engineering methodology, knowledge architecture, and practical automation.

---

## 2. Engineering Philosophy

The framework is guided by the following principles.

### Understand Before Changing

Investigate existing behavior before introducing changes.

Implementation should be informed by established requirements, architecture, execution flows, and constraints.

### Fix Root Causes, Not Symptoms

Identify the mechanism responsible for an observed problem.

Avoid corrective changes that merely conceal the underlying issue.

### Prefer Evidence Over Assumptions

Distinguish:

- Confirmed facts.
- Observations.
- Inferences.
- Assumptions.
- Unknowns.

Do not manufacture certainty when evidence is incomplete.

### Preserve Existing Architecture

Reuse established responsibilities, patterns, and extension mechanisms.

Avoid unnecessary redesign, abstraction, and unrelated refactoring.

### Verify Progressively

Use verification methods proportionate to the engineering risk.

Understand what each verification method establishes and what remains unverified.

### Keep Humans in Control

Humans establish engineering intent, approve important decisions, authorize lifecycle activities, and determine final acceptance.

AI assists engineering judgment rather than replacing it.

### Preserve Understanding

Engineering discoveries should remain useful after the original task and conversation have ended.

Future engineering work should benefit from previous learning.

---

## 3. System Architecture

The framework separates reasoning, execution, governance, automation, and knowledge preservation.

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

    RESP --> EM["Engineering Memory"]
    LOG --> EM
    R --> EM

    EM --> PM["Project Memory"]

    EM --> PK["Project Knowledge"]
    PM --> PK
    LK["Living Knowledge"] --> PK

    PK --> C
    PM -. Knowledge Routing .-> E
    EM -. Relevant Technical Context .-> E
~~~

The diagram represents logical responsibilities and knowledge flow.

Engineering lifecycle activities and knowledge maintenance activities remain separately authorized by the human engineer.

Detailed architecture:

[System Architecture](docs/architecture.md)

---

## 4. Human, ChatGPT, and Codex Collaboration

The framework assigns different responsibilities to each participant.

| Participant | Primary responsibility |
|---|---|
| Human engineer | Engineering intent, business understanding, judgment, authorization, and acceptance |
| ChatGPT | Reasoning, clarification, requirement development, architecture discussion, and interpretation of engineering findings |
| Codex | Source investigation, implementation, technical verification, and engineering artifact production |
| AGENTS.md | Engineering governance and project operating constraints |
| Engineering skills | Specialized engineering methodology |
| Automation scripts | Execution environment and evidence preservation |
| Knowledge documents | Persistent understanding across engineering sessions |

ChatGPT and Codex are complementary rather than interchangeable.

ChatGPT supports the development of understanding and engineering intent.

Codex works directly with the engineering workspace and application source repository.

The human engineer controls the collaboration between them.

---

## 5. Engineering Lifecycle

Engineering activities are separated into focused responsibilities.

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

| Activity | Engineering responsibility |
|---|---|
| Clarify | Resolve meaningful uncertainty |
| Requirement | Establish intended behavior and acceptance expectations |
| Trace | Understand existing system behavior and constraints |
| Implement | Perform focused, architecture-preserving changes |
| Verify | Establish technical evidence of correctness |
| Manual Test | Support human observation and acceptance |
| Document Learning | Preserve the meaningful engineering journey |
| Engineering Memory | Maintain durable technical understanding |

The lifecycle is not an automatically executed pipeline.

The human engineer determines which activities are necessary and when they should be performed.

Activities may be repeated, omitted when justified, or revisited when new evidence changes the understanding.

Detailed methodology:

[Engineering Lifecycle](docs/engineering-lifecycle.md)

---

## 6. Engineering Skills

The framework includes ten reusable engineering skills.

Each skill defines a specialized engineering responsibility, including its purpose, inputs, boundaries, evidence expectations, and completion criteria.

### Engineering Delivery

| Skill | Responsibility |
|---|---|
| [clarify](skills/clarify/SKILL.md) | Resolve uncertainty without unnecessary investigation or implementation |
| [requirement](skills/requirement/SKILL.md) | Establish intended behavior without prematurely selecting an implementation |
| [trace](skills/trace/SKILL.md) | Investigate existing architecture, execution paths, constraints, and root causes |
| [implement](skills/implement/SKILL.md) | Perform focused changes while preserving established architecture |
| [verify](skills/verify/SKILL.md) | Establish technical evidence through proportionate verification |
| [manual-test](skills/manual-test/SKILL.md) | Produce meaningful manual testing guidance for human acceptance |

### Knowledge Preservation

| Skill | Responsibility |
|---|---|
| [document-learning](skills/document-learning/SKILL.md) | Preserve discoveries, failed assumptions, and the evolution of understanding |
| [engineering-memory](skills/engineering-memory/SKILL.md) | Maintain detailed technical knowledge and preventive guardrails |
| [project-memory](skills/project-memory/SKILL.md) | Generate project-level orientation and knowledge routing |
| [project-knowledge](skills/project-knowledge/SKILL.md) | Consolidate project understanding for broader AI collaboration |

### Why Separate Skills?

A single general-purpose engineering instruction can easily accumulate conflicting responsibilities.

For example:

- Trace should investigate, not implement.
- Implement should change only the authorized scope.
- Verify should establish evidence, not silently introduce corrections.
- Engineering Memory should preserve understanding, not perform new development.

Separating these responsibilities makes engineering behavior more explicit and controllable.

When installed in a compatible Codex environment, skills can be explicitly invoked for individual engineering activities.

Illustrative invocations:

~~~text
$requirement

$trace

$implement

$verify

$engineering-memory

$project-memory
~~~

The repository provides the skill definitions.

Skill installation, discovery, and invocation depend on the configured agent environment.

---

## 7. Agent Governance

The framework uses two levels of AGENTS.md instructions.

### Global AGENTS.md

Location:

[agents/global/AGENTS.md](agents/global/AGENTS.md)

Defines reusable engineering principles that apply across projects.

Responsibilities include:

- Understand before changing.
- Fix root causes.
- Prefer evidence over guessing.
- Preserve maintainability.
- Keep changes focused.
- State assumptions.
- Discover authoritative project instructions.

Global instructions remain intentionally lightweight.

They do not contain individual project architecture or business knowledge.

### Project AGENTS.md

Location:

[agents/templates/AGENTS.md](agents/templates/AGENTS.md)

Defines project-specific engineering governance.

Responsibilities include:

- Project architecture boundaries.
- Source repository ownership.
- Extension and customization conventions.
- Engineering lifecycle behavior.
- Artifact ownership.
- Knowledge consumption.
- Verification expectations.
- Project-specific preventive guardrails.
- Request and Response conventions.

The project template is intended to be adapted to the actual application.

### Governance vs Skills

~~~mermaid
flowchart TD
    G["Global AGENTS.md<br/>Reusable Engineering Principles"]
    P["Project AGENTS.md<br/>Project-specific Governance"]
    S["Invoked SKILL.md<br/>Specialized Engineering Methodology"]
    R["Current Request<br/>Authorized Engineering Intent"]

    G --> E["Engineering Agent"]
    P --> E
    S --> E
    R --> E
~~~

AGENTS.md establishes how engineering work must operate.

Skills establish how a particular engineering activity should be performed.

The Request establishes what the human engineer has authorized.

These responsibilities complement one another.

---

## 8. Workspace Architecture

The framework separates engineering artifacts from application source code.

### Framework Repository

Contains reusable engineering methodology and automation.

~~~text
ai-engineering-workflow/
├── README.md
├── docs/
├── agents/
├── skills/
└── automation/
~~~

### Build Specs Workspace

Contains project-specific engineering artifacts and maintained knowledge.

~~~text
Example Build Specs/
├── .codex-source
├── .codex-agents
├── .codex-log-target
├── .codex-living-knowledge.codex-source
│
├── Task/
│   └── 001_Customer_Preferences/
│       ├── 001_Requirement_Request.md
│       ├── 001_Requirement_Response.md
│       ├── 002_Trace_Request.md
│       ├── 002_Trace_Response.md
│       ├── 002_Trace_Request_Log.jsonl
│       ├── 003_Implement_Request.md
│       └── 003_Implement_Response.md
│
├── engineering_memory/
├── project_memory/
└── project-knowledge/
~~~

### Application Source Repository

Contains the actual software implementation.

~~~text
example-application/
├── src/
├── tests/
├── configuration/
└── .git/
~~~

### Why Separate Workspaces?

Application source code and engineering knowledge have different responsibilities.

The application repository owns the software implementation.

The Build Specs workspace owns:

- Engineering requirements.
- Investigation findings.
- Implementation reports.
- Verification evidence.
- Manual testing guidance.
- Execution transcripts.
- Persistent engineering knowledge.

This separation allows engineering knowledge to evolve independently of the application source repository.

It also allows the same reusable engineering framework to support multiple applications.

---

## 9. Project Configuration

The framework uses lightweight project configuration files to connect the different workspaces and knowledge locations.

| Configuration file | Responsibility |
|---|---|
| `.codex-source` | Identifies the application source repository |
| `.codex-agents` | Identifies the authoritative project AGENTS.md |
| `.codex-log-target` | Identifies the active transcript destination |
| `.codex-living-knowledge.codex-source` | Identifies the Living Knowledge collection |

These files are custom workflow conventions.

They are not built-in Codex configuration files.

The launcher, hook, and agent instructions interpret the relevant files according to their responsibilities.

### Example: .codex-source

~~~text
/Users/developer/repos/example-application
~~~

### Example: .codex-agents

~~~text
/Users/developer/engineering/agents/example-project/AGENTS.md
~~~

### Example: .codex-log-target

~~~text
Task/001_Customer_Preferences/002_Trace_Request_Log.jsonl
~~~

### Example: .codex-living-knowledge.codex-source

~~~text
/Users/developer/knowledge/example-project/Living Knowledge
~~~

The paths are illustrative.

Actual configuration must reflect the local engineering environment.

Do not commit personal paths, credentials, or private project configuration into a public repository.

---

## 10. Automation

The framework includes two core automation components.

| Component | Responsibility |
|---|---|
| [pcodex.zsh](automation/pcodex.zsh) | Project-aware Codex execution |
| [stop-hook.py](automation/stop-hook.py) | Automated execution transcript preservation |

These components have deliberately separate responsibilities.

The launcher establishes where engineering execution occurs.

The Stop Hook preserves the available execution evidence.

Neither component determines the engineering methodology.

---

### 10.1 Project-Aware Codex Launcher

Source:

[automation/pcodex.zsh](automation/pcodex.zsh)

#### Problem

The Build Specs workspace and application source repository are maintained separately.

Without additional configuration, starting Codex from the Build Specs workspace does not necessarily establish writable access to the application source repository.

Manually configuring the source location for every session introduces unnecessary friction.

#### Solution

The `pcodex` launcher reads the project's `.codex-source` pointer and starts Codex with the associated source repository registered as an additional writable directory.

~~~mermaid
flowchart TD
    W["Build Specs Workspace"]
    P[".codex-source"]
    L["pcodex Launcher"]
    C["Codex Session"]
    S["Application Source Repository"]

    W --> P
    P --> L
    L --> C
    C --> W
    C --> S
~~~

The launcher:

1. Confirms that the Codex CLI is available.
2. Reads the `.codex-source` configuration.
3. Validates the configured directory.
4. Resolves its physical filesystem path.
5. Retains the Build Specs working directory.
6. Starts Codex using workspace-write sandbox configuration.
7. Registers the application source as an additional writable directory.

The underlying launch command is:

~~~bash
codex --sandbox workspace-write --add-dir "$source_dir"
~~~

#### Installation

Requirements:

- Zsh.
- Codex CLI installed and available in PATH.
- A configured Build Specs workspace.
- An accessible application source repository.

Store the launcher in a local directory.

Add the following to `~/.zshrc`, replacing the example path with the actual location:

~~~bash
source "$HOME/engineering/ai-engineering-workflow/automation/pcodex.zsh"
~~~

Reload the shell configuration:

~~~bash
source ~/.zshrc
~~~

#### Usage

Navigate to the Build Specs workspace root:

~~~bash
cd "$HOME/projects/example-build-specs"
~~~

Start Codex:

~~~bash
pcodex
~~~

Illustrative output:

~~~text
Project-aware Codex launcher
----------------------------
Workspace : /Users/developer/projects/example-build-specs
Source    : /Users/developer/repos/example-application
Sandbox   : workspace-write
~~~

The same launcher can support different projects by reading each workspace's own `.codex-source` file.

#### Engineering Boundary

Writable source access is a technical capability.

It is not authorization to modify source during every engineering activity.

Project instructions, the invoked skill, and the current Request govern whether source changes are permitted.

The launcher does not replace operating system permissions, sandbox enforcement, or engineering governance.

---

### 10.2 Automated Execution Transcript Preservation

Source:

[automation/stop-hook.py](automation/stop-hook.py)

#### Problem

An engineering Response normally captures the final findings or implementation outcome.

However, the execution process may contain important evidence that is not fully represented in the final Response.

Examples include:

- Investigation paths.
- Tool results.
- Failed assumptions.
- Intermediate discoveries.
- Errors.
- Corrective decisions.
- Verification observations.

Depending entirely on the final Response can result in the loss of useful engineering context.

#### Solution

A Codex Stop Hook preserves the available execution transcript at the destination configured by the project.

~~~mermaid
flowchart TD
    E["Codex Execution"] --> S["Stop Event"]
    S --> H["stop-hook.py"]

    T["Codex Session Transcript"] --> H
    P[".codex-log-target"] --> H

    H --> V["Path and Configuration Validation"]
    V --> C["Staged Transcript Copy"]
    C --> L["Request_Log.jsonl"]
~~~

The hook:

1. Receives the Codex hook event through standard input.
2. Identifies the Stop event.
3. Resolves the project workspace using `.codex-agents`.
4. Resolves the supplied transcript location.
5. Reads `.codex-log-target`.
6. Validates the destination.
7. Copies the transcript into a temporary file.
8. Replaces the destination after the copy completes.
9. Reports the preservation outcome.

The hook preserves the transcript without interpreting or summarizing its contents.

#### Requirements

- Python 3.9 or later.
- A Codex version supporting the expected Stop hook event.
- A configured project workspace.
- A valid `.codex-agents` workspace marker.
- A valid `.codex-log-target` file.
- Read access to the Codex transcript.
- Write access to the configured destination.

#### Hook Registration

The reference registration uses the Codex user hook configuration:

~~~text
~/.codex/hooks.json
~~~

Illustrative configuration:

~~~json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "/usr/bin/python3 \"/absolute/path/to/automation/stop-hook.py\"",
            "timeout": 30,
            "statusMessage": "Preserving engineering transcript"
          }
        ]
      }
    ]
  }
}
~~~

Replace the script and Python paths with the actual local paths.

Merge the registration into an existing hook configuration rather than blindly replacing unrelated hooks.

Hook configuration, event schemas, and support may vary across Codex versions.

Confirm compatibility with the installed Codex version before relying on this registration.

#### Selecting the Active Transcript Destination

Before executing an engineering Request, update the workspace's `.codex-log-target` file.

For example:

~~~text
Task/001_Customer_Preferences/002_Trace_Request_Log.jsonl
~~~

The destination must be relative to the project workspace.

The destination directory must already exist.

The destination filename must end with `_Log.jsonl`.

The active target can be selected manually.

No additional desktop automation is required.

#### Result

After a successful Stop Hook execution:

~~~text
Task/
└── 001_Customer_Preferences/
    ├── 002_Trace_Request.md
    ├── 002_Trace_Response.md
    └── 002_Trace_Request_Log.jsonl
~~~

The engineering Request, Response, and available execution transcript are preserved together.

#### Defensive Design

The reference hook includes:

- Workspace ancestor discovery.
- Relative destination validation.
- Resolved path containment checks.
- Expected filename validation.
- Source and destination identity checks.
- Existing destination directory validation.
- Temporary-file staging.
- Replacement after successful copying.
- Explicit error reporting.

These safeguards reduce accidental file damage and unintended destination selection.

They do not establish protection against every possible concurrent filesystem modification.

---

### 10.3 Cumulative Transcript Behavior

The Stop Hook preserves cumulative session snapshots.

It does not segment the session transcript into isolated Request-specific records.

For example, when three activities occur within the same Codex session:

| Preserved log | Possible contents |
|---|---|
| Trace Request Log | Trace activity |
| Implement Request Log | Earlier Trace and current Implement activity |
| Verify Request Log | Earlier Trace, Implement, and current Verify activity |

This design avoids introducing a transcript parser that depends on the internal structure of Codex session records.

However, it introduces trade-offs:

- Historical content may appear in multiple logs.
- Log sizes may increase throughout a session.
- A log filename does not establish the exact scope of every contained event.
- A stale log target may cause an earlier snapshot to be overwritten.
- Concurrent sessions targeting the same destination are not coordinated.

The Engineering Memory skill accounts for this behavior through targeted evidence inspection.

Repeated transcript entries must not be treated as independent evidence.

---

### 10.4 Automation Verification

Before relying on the automation in a real engineering project, perform a controlled test in a disposable workspace.

#### Launcher Checks

- Confirm that the launcher is available in the shell.
- Confirm that missing configuration prevents execution.
- Confirm that an invalid source directory prevents execution.
- Confirm that a valid source directory is resolved correctly.
- Confirm that Codex retains the Build Specs working directory.
- Confirm that the intended source repository is accessible.
- Confirm the actual writable boundaries using disposable files.

#### Stop Hook Checks

- Confirm that the Python script is syntactically valid.
- Confirm that the hook registration is recognized.
- Configure a disposable transcript destination.
- Execute a harmless Codex activity.
- Confirm that the expected JSONL file is created.
- Confirm that the preserved file contains the expected available transcript.
- Confirm that invalid destinations are rejected.
- Confirm that an existing destination remains intact when copying fails.
- Confirm repeated snapshot behavior.

These are recommended verification activities.

They are not claims that every test has been executed against the public repository.

---

## 11. Engineering Evidence Model

The framework preserves three complementary engineering artifacts.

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

### Request

Preserves:

- Engineering intent.
- Scope.
- Requirements.
- Constraints.
- Authorized activity.

### Response

Preserves:

- Findings.
- Implementation outcomes.
- Verification evidence.
- Important decisions.
- Assumptions.
- Remaining unknowns.

### Execution Log

Preserves the available execution transcript.

The transcript may contain intermediate evidence that does not appear in the final Response.

### Engineering Memory

Synthesizes durable understanding from the engineering artifacts.

The objective is not to preserve every historical detail in active AI context.

The objective is to preserve what future engineering work needs to understand.

---

## 12. Persistent Knowledge Architecture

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

| Knowledge product | Primary responsibility |
|---|---|
| Living Knowledge | Human-oriented understanding, learning, and reflection |
| Engineering Memory | Detailed durable technical understanding |
| Project Memory | Project-level orientation and knowledge routing |
| Project Knowledge | Consolidated understanding for broader AI collaboration |

Detailed architecture:

[Knowledge Architecture](docs/knowledge-architecture.md)

---

### 12.1 Living Knowledge

Living Knowledge preserves human-oriented understanding.

Examples include:

- Business concepts.
- Domain terminology.
- Architectural explanations.
- Investigations.
- Learning journeys.
- Important discoveries.
- Reference material.
- Human reasoning and reflection.

Living Knowledge may include conceptual understanding that has not yet become implemented application behavior.

It complements engineering evidence rather than replacing it.

---

### 12.2 Engineering Memory

Engineering Memory maintains detailed technical understanding associated with an engineering work folder.

It preserves:

- Current confirmed understanding.
- Evolution of understanding.
- Project-specific knowledge.
- Reusable engineering knowledge.
- Skill learning.
- Architectural decisions.
- Runtime discoveries.
- Important limitations.
- Preventive guardrails.

One maintained Engineering Memory represents the accumulated understanding of a work folder.

~~~text
engineering_memory/
└── 001_Customer_Preferences_ENGINEERING_MEMORY.md
~~~

The document is updated when new durable understanding becomes available.

It does not become a chronological collection of every engineering report.

#### Preventive Guardrails

Engineering Memory converts meaningful discoveries into actionable preventive knowledge.

An illustrative guardrail:

| Element | Example |
|---|---|
| Trigger | Modifying a runtime-loaded template |
| Risk | Application compilation succeeds while runtime rendering fails |
| Required check | Inspect template dependencies and runtime resolution |
| Evidence boundary | Compilation alone may not establish successful rendering |
| Strongest proof | Successful rendering through the actual application path |

The example demonstrates the methodology rather than an executed finding from this repository.

The objective is to help future engineers recognize relevant risks before repeating earlier failures.

---

### 12.3 Project Memory

Project Memory provides project-level orientation and knowledge routing.

It answers:

- What does this project do?
- What are its major systems and responsibilities?
- What architectural boundaries matter?
- Which Engineering Memories are relevant to the current engineering activity?

Project Memory uses sequential versions.

~~~text
project_memory/
├── 001_PROJECT_MEMORY.md
├── 002_PROJECT_MEMORY.md
└── 003_PROJECT_MEMORY.md
~~~

Previous versions remain preserved.

The latest valid version represents the current synthesized project mental model.

#### Progressive Context Consumption

Instead of loading every Engineering Memory into every engineering session:

~~~mermaid
flowchart TD
    A["Project AGENTS.md"]
    A --> P["Latest Project Memory"]
    P --> R["Identify Engineering Concern"]
    R --> M["Relevant Engineering Memories"]
    M --> E["Current Engineering Activity"]
~~~

Project Memory allows detailed knowledge to remain available without requiring all of it to be consumed simultaneously.

This is a context selection strategy, not a claim of measured token savings.

---

### 12.4 Project Knowledge

Project Knowledge consolidates project understanding for broader reasoning and collaboration.

It directly consumes:

- Latest Project Memory.
- Applicable Engineering Memories.
- Applicable Living Knowledge.

The resulting document is intended to support ChatGPT-assisted requirement discussions, architectural reasoning, and future engineering collaboration.

Project Knowledge uses a stable current filename with archived historical versions.

~~~text
project-knowledge/
├── EXAMPLE_PROJECT_KNOWLEDGE.md
└── archived/
    ├── EXAMPLE_PROJECT_KNOWLEDGE_v001.md
    └── EXAMPLE_PROJECT_KNOWLEDGE_v002.md
~~~

New generations derive their factual content from the maintained knowledge sources rather than repeatedly summarizing previous Project Knowledge versions.

This helps reduce accumulated knowledge distortion.

#### Publication and Consumption

Project Knowledge may be made available to ChatGPT through an authorized project knowledge source, such as a synchronized Google Drive document.

The following are separate operations:

1. Generate the knowledge document.
2. Validate the generated knowledge.
3. Publish the current version.
4. Synchronize external storage.
5. Refresh the external knowledge source.
6. Confirm that the intended collaborator consumes the new version.

A successful local file write does not establish successful external synchronization or retrieval.

The stable filename provides a consistent publication reference, not a guarantee of immediate knowledge refresh.

---

## 13. Example Engineering Workflow

The following example is illustrative.

### Requirement

Allow customers to save delivery instructions for use during subsequent checkout sessions.

### Trace

Investigate:

- Existing customer preference mechanisms.
- Customer data ownership.
- Checkout retrieval behavior.
- Persistence responsibilities.
- Relevant architecture boundaries.

### Implement

If the existing preference mechanism supports the requirement, reuse it rather than introducing unnecessary parallel persistence.

### Verify

Establish proportionate technical evidence.

Distinguish source inspection, compilation, runtime behavior, and integration evidence.

### Manual Test

Confirm through the running application that a customer can:

- Save delivery instructions.
- Retrieve them during a subsequent checkout.
- Update the saved instructions.
- Access only their own saved information.

### Document Learning

Preserve important discoveries, assumptions that changed, and the reasoning behind the selected approach.

### Engineering Memory

Maintain durable understanding concerning customer preference ownership, checkout relationships, verification boundaries, and relevant preventive guardrails.

### Project Memory

When separately authorized and justified, regenerate the project mental model and update knowledge routing.

### Project Knowledge

When separately authorized, consolidate the updated project understanding for future ChatGPT collaboration.

The example demonstrates the framework's intended engineering behavior.

It does not represent an independently executed demonstration project included in this repository.

---

## 14. Daily Engineering Workflow

A typical engineering activity may follow this sequence:

1. Discuss the engineering objective with ChatGPT.
2. Establish or clarify the requirement.
3. Create a structured engineering Request.
4. Select the intended transcript destination.
5. Start Codex using `pcodex`.
6. Invoke the relevant engineering skill.
7. Allow Codex to perform the authorized activity.
8. Review the generated Response.
9. Confirm the execution transcript was preserved.
10. Discuss the findings and determine the next activity.
11. Repeat until the engineering objective is satisfied.
12. Perform human acceptance when applicable.
13. Preserve meaningful learning.
14. Maintain Engineering Memory when justified.

Project Memory and Project Knowledge are regenerated separately when accumulated knowledge changes sufficiently.

The workflow remains human-guided.

Automation reduces repetitive environment configuration and evidence-preservation work without removing engineering decision-making.

---

## 15. Getting Started

The framework can be adopted progressively.

### Stage 1 — Engineering Governance

Adapt:

- Global AGENTS.md.
- Project AGENTS.md.
- Relevant engineering skills.

### Stage 2 — Workspace Configuration

Establish:

- A Build Specs workspace.
- An application source repository.
- `.codex-source`.
- `.codex-agents`.
- `.codex-log-target`.

### Stage 3 — Skill Installation

Install or link the reusable skills into a location supported by the configured Codex environment.

For example, a compatible environment may use:

~~~text
~/.agents/skills/
~~~

The global instructions may be installed at:

~~~text
~/.codex/AGENTS.md
~~~

Confirm the supported locations and discovery behavior for the installed Codex version.

Do not overwrite existing agent instructions or skills without reviewing them.

### Stage 4 — Execution Automation

Configure:

- `pcodex.zsh`.
- `stop-hook.py`.
- Codex Stop Hook registration.

Perform controlled verification before using the automation with important engineering artifacts.

### Stage 5 — Engineering Knowledge

Establish:

- `engineering_memory/`
- `project_memory/`
- `project-knowledge/`
- A Living Knowledge collection, when applicable.

Configure the Living Knowledge and publication locations according to the project conventions.

### Stage 6 — Knowledge Feedback

Generate Project Memory and Project Knowledge when sufficient maintained engineering knowledge exists.

Make the current Project Knowledge available to the authorized reasoning environment.

Confirm that the intended consumer can retrieve the expected version.

The framework does not require every component to be adopted immediately.

The engineering methodology can be used independently of the automation scripts.

---

## 16. Repository Structure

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
│   │   └── SKILL.md
│   ├── requirement/
│   │   └── SKILL.md
│   ├── trace/
│   │   └── SKILL.md
│   ├── implement/
│   │   └── SKILL.md
│   ├── verify/
│   │   └── SKILL.md
│   ├── manual-test/
│   │   └── SKILL.md
│   ├── document-learning/
│   │   └── SKILL.md
│   ├── engineering-memory/
│   │   └── SKILL.md
│   ├── project-memory/
│   │   └── SKILL.md
│   └── project-knowledge/
│       └── SKILL.md
│
└── automation/
    ├── pcodex.zsh
    └── stop-hook.py
~~~

---

## 17. Documentation

| Document | Description |
|---|---|
| [System Architecture](docs/architecture.md) | Architectural layers, component responsibilities, design decisions, and engineering trade-offs |
| [Engineering Lifecycle](docs/engineering-lifecycle.md) | Engineering activities, human decision gates, progressive verification, and evidence preservation |
| [Knowledge Architecture](docs/knowledge-architecture.md) | Persistent knowledge products, preventive guardrails, progressive context consumption, and knowledge maintenance |
| [Global AGENTS.md](agents/global/AGENTS.md) | Reusable engineering principles |
| [Project AGENTS.md Template](agents/templates/AGENTS.md) | Adaptable project-specific engineering governance |

---

## 18. Technology Stack

| Technology | Responsibility |
|---|---|
| ChatGPT | Engineering reasoning and collaboration |
| Codex CLI | Agent-based engineering execution |
| Markdown | Portable engineering instructions and knowledge |
| Mermaid | Architecture and knowledge-flow documentation |
| JSONL | Execution transcript preservation |
| Zsh | Project-aware execution launcher |
| Python | Stop Hook and transcript preservation |
| Git | Version control |
| Google Drive | Optional synchronized framework and knowledge storage |

The framework is not tied to a particular application programming language, database, or software architecture.

The reference launcher targets Zsh-based environments.

Other operating environments may require equivalent launcher and hook configuration.

---

## 19. Practical Application

The framework evolved through practical AI-assisted software engineering work.

Relevant engineering areas include:

- Existing application customization.
- E-commerce development.
- Enterprise system integration.
- API integration.
- Business process automation.
- Source investigation.
- Architecture-preserving implementation.
- Runtime troubleshooting.
- Technical verification.
- Engineering documentation.
- Persistent project knowledge.

The repository presents generalized reusable components rather than proprietary application implementations.

Client source code, production data, private project knowledge, and confidential integration details are intentionally excluded from the intended publication scope.

---

## 20. Design Trade-offs and Limitations

The framework deliberately prioritizes engineering understanding and human control.

This introduces trade-offs.

### Human-Guided Execution

The framework requires human judgment and participation.

It is not intended to eliminate engineering oversight.

### Documentation Maintenance

Persistent knowledge requires maintenance.

Outdated Engineering Memory can introduce incorrect assumptions if treated as current evidence without appropriate investigation.

### AI Instruction Compliance

AGENTS.md and skills guide agent behavior.

They do not guarantee perfect instruction compliance.

### Context Consumption

Progressive knowledge consumption is intended to reduce unnecessary context loading.

Its effectiveness depends on the quality of the knowledge routing and the agent's ability to identify relevant sources.

### Transcript Preservation

Execution transcripts may contain cumulative session content.

The reference hook does not isolate individual Request boundaries or coordinate concurrent sessions.

### Environment Compatibility

Codex CLI options, hook schemas, skill discovery, and supported configuration locations may change.

The reference automation must be verified against the installed environment.

### Knowledge Publication

Local publication does not guarantee external synchronization or successful knowledge retrieval.

### Security and Confidentiality

Engineering artifacts and execution transcripts may contain sensitive information.

They must be reviewed before being shared or published.

### Performance Evaluation

The framework does not currently provide formal benchmarks for:

- Productivity improvement.
- Token reduction.
- Defect reduction.
- Engineering completion time.
- Knowledge retrieval accuracy.

Its intended benefits are architectural and methodological.

Quantitative claims require separate evaluation.

---

## 21. Project Status

This repository presents a curated, generalized version of a personal AI engineering workflow developed through practical software engineering experience.

The underlying methodology has evolved through real engineering activities.

The repository includes:

- Engineering methodology documentation.
- Reusable global agent instructions.
- A project agent instruction template.
- Ten specialized engineering skill definitions.
- A project-aware Codex launcher.
- An automated execution transcript preservation hook.
- Persistent knowledge architecture.

The public-facing skill definitions and automation scripts are adapted reference implementations.

They are not guaranteed to be identical to the original private working environment.

The complete repository has not yet been independently validated as an end-to-end installation.

Further work may include:

- Automated tests for the launcher and Stop Hook.
- A reproducible demonstration project.
- Cross-platform installation support.
- Automated knowledge freshness checks.
- Improved transcript attribution.
- Formal evaluation of engineering outcomes.

---

## 22. Author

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
