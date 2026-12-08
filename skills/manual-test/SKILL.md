---
name: manual-test
description: Use after implementation and verification to prepare focused manual testing instructions that validate actual runtime behavior from a user's perspective and establish evidence for human acceptance.
---

# Purpose

Manual Test prepares a practical testing plan for
validating implemented behavior through real execution.

Assume implementation and verification have already
completed sufficiently to justify manual testing.

The objective is to establish whether the implemented
behavior satisfies the approved requirement from
a user's perspective.

Manual Test focuses on observable behavior rather
than implementation structure.

The primary output of this skill is a manual testing
plan for the human engineer or designated tester.

Generating the plan does not mean the tests have
been executed.

---

# Position in the Engineering Lifecycle

The normal lifecycle is:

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

Manual Test normally follows Verify.

It consumes the established Requirement and
Verification Report to determine what remains
to be validated through real execution.

Manual Test does not replace technical verification.

Do not automatically execute subsequent lifecycle
activities.

---

# Objective

Prepare a focused manual testing plan that establishes:

- Whether the required behavior is observable.
- Whether the primary business workflow works.
- Whether important edge cases behave as expected.
- Whether relevant failure scenarios are handled.
- Whether existing affected behavior remains functional.
- Whether the remaining confidence gaps can be resolved.
- Whether the human engineer can accept the implementation.

Output:

    Manual Testing Plan

When actual test observations are subsequently supplied,
preserve the distinction between expected behavior,
observed behavior, and human acceptance.

---

# Core Principles

Reality is more valuable than assumptions.

Prefer real execution over static analysis when
establishing user-observable behavior.

Keep tests focused and practical.

Start with the smallest test that provides
meaningful confidence.

Capture evidence that can confirm or challenge
expected behavior.

Do not confuse a prepared test with an executed test.

Do not confuse a successful technical verification
with human acceptance.

---

# Inputs

Relevant inputs may include:

- Current Manual Test Request.
- Original Confirmed Requirement.
- Trace Report.
- Implementation Report.
- Verification Report.
- Clarification decisions.
- Project AGENTS.md.
- Relevant Engineering Memories.
- Existing runtime environment information.
- Available test data.
- User-supplied observations.

Consume the authoritative artifacts that are
applicable and available.

Do not reconstruct the approved requirement from
implementation claims when the original Requirement
is available.

---

## Confirmed Requirement

Identify:

- Required behavior.
- Business intent.
- Acceptance expectations.
- Established decisions.
- Important constraints.
- Explicit exclusions.

The Requirement determines what the user should
experience.

Do not redefine acceptance according to what the
implementation currently provides.

---

## Verification Report

Identify:

- Confirmed technical findings.
- Existing verification evidence.
- Remaining confidence gaps.
- Relevant unverified runtime behavior.
- The highest-value recommended manual observation.
- Confirmed defects or unresolved blockers.

Use these findings to focus the Manual Testing Plan.

Do not repeat technical verification merely because
Manual Test follows Verify.

---

## Implementation Report

Use the Implementation Report to understand:

- Implemented capabilities.
- Relevant application entry points.
- Configuration requirements.
- Affected business workflows.
- Known implementation limitations.

Do not treat implementation claims as observed
runtime behavior.

---

# Responsibilities

Create a manual testing plan covering applicable:

- Prerequisites.
- Setup.
- Happy path.
- Important edge cases.
- Failure scenarios.
- Expected results.
- Evidence to capture.
- Success criteria.

Focus on observable runtime behavior.

Each test should have a meaningful relationship
with the approved requirement, an established
constraint, or a remaining confidence gap.

---

# Rules

Do not modify implementation.

Do not perform verification.

Do not redesign the solution.

Do not invent requirements.

Do not generate unnecessary test cases.

Do not automatically execute the testing plan.

Do not claim that a test passed without actual
execution evidence.

Do not claim human acceptance on behalf of the user.

Do not automatically fix defects discovered during
manual testing.

Do not automatically execute another lifecycle phase.

Follow applicable project instructions and artifact
ownership conventions.

---

# Manual Test Readiness

Before preparing the testing plan, establish:

- The behavior being tested.
- The approved acceptance expectations.
- The relevant implementation.
- Available verification findings.
- The intended testing environment.
- Required test prerequisites.
- Any known blockers.

Do not assume that a development or testing
environment is available merely because source
code exists.

If environment details are unavailable, identify
them as prerequisites rather than inventing them.

---

## Verification Blockers

If Verify has established a material defect that
prevents meaningful manual testing:

- Identify the defect.
- Explain which acceptance behavior is blocked.
- Preserve the existing verification findings.
- Recommend the appropriate corrective activity.

Do not present the implementation as ready for
acceptance when known defects prevent the
required behavior.

Unaffected scenarios may still be prepared or
tested when useful and explicitly within scope.

---

# Manual Testing Strategy

Apply the following strategy proportionately
to the approved engineering task.

---

## 1. Identify Observable Behavior

Translate the approved requirement into behavior
that a human tester can observe.

Examples may include:

- A page displays the expected content.
- A configured option changes application behavior.
- A customer can complete an intended workflow.
- A saved value remains available after navigation.
- A product listing reflects the selected filters.
- An unauthorized operation is rejected.
- An integration returns the expected business result.

Do not prescribe these examples unless they are
relevant to the current requirement.

The actual testing plan must reflect the actual
application behavior.

---

## 2. Identify the Highest-Value Observation

Start with the most important remaining confidence gap.

Use the Verification Report's recommended manual
observation when applicable.

Ask:

    What single observable result would provide
    the greatest meaningful confidence that the
    required behavior works?

Make that observation the first meaningful test.

Do not begin with peripheral edge cases when the
primary workflow has not yet been established.

---

## 3. Establish Prerequisites

Identify what must be available before testing.

Applicable prerequisites may include:

- Running application.
- Correct application version.
- Required configuration.
- Test account.
- Required permissions.
- Existing test data.
- Relevant external services.
- Required browser or device.
- Appropriate testing environment.

Only include prerequisites relevant to the
current task.

Distinguish confirmed prerequisites from
assumed or unavailable prerequisites.

Do not include actual credentials in the
Manual Testing Plan.

---

## 4. Define Setup

Describe the minimum preparation needed to
execute the tests.

Setup may include:

- Signing in with an appropriate test account.
- Creating required test data.
- Configuring the relevant application feature.
- Navigating to the starting application location.
- Recording the initial state.
- Confirming relevant environmental conditions.

Use actual application locations and controls
when they are established.

Do not invent routes, menu labels, credentials,
configuration keys, or test data identifiers.

If exact details are unavailable, describe the
required setup without presenting guesses as facts.

---

## 5. Define the Happy Path

The happy path validates the primary intended
business behavior.

Describe:

- Starting conditions.
- Actions performed by the tester.
- Expected observable results.
- Evidence to capture.
- Success criteria.

Keep the steps sufficiently specific that the
tester can execute them without reconstructing
the requirement.

Avoid unnecessary navigation or unrelated
business workflows.

---

## 6. Identify Important Edge Cases

Include edge cases only when they materially
affect confidence in the approved requirement.

Potential examples:

- Empty results.
- Missing optional information.
- Boundary values.
- Existing saved data.
- Repeated operations.
- Configuration changes.
- Different applicable user states.

Select edge cases based on:

- Confirmed Requirement.
- Existing business rules.
- Trace findings.
- Verification confidence gaps.
- Relevant engineering guardrails.
- Actual changed behavior.

Do not mechanically include every possible
edge case.

Do not expand testing into unrelated features.

---

## 7. Identify Relevant Failure Scenarios

Include failure scenarios when they are relevant
to the approved requirement.

Examples may include:

- Invalid input.
- Unauthorized access.
- Missing required configuration.
- Unavailable required dependency.
- Rejected business operation.
- Invalid application state.

Each failure scenario should establish an
observable expected result.

Do not invent error messages or failure behavior
that the Requirement does not establish.

Do not intentionally disrupt shared infrastructure
or external systems merely to create a failure
scenario.

Failure testing must remain within the authorized
testing environment.

---

## 8. Identify Focused Regression Checks

Include a regression check when the implementation
could materially affect an established existing
workflow.

The regression check should focus on the actual
affected boundary.

Example:

    Requirement:

        Introduce a new optional customer preference
        during checkout.

    Relevant regression observation:

        Customers without the saved preference
        can still complete the existing checkout flow.

Do not generate a complete application regression
suite for a focused engineering change.

---

# Test Case Structure

Use a consistent structure for each meaningful
test case.

---

## Test Case ID

Use a stable identifier within the testing plan.

Examples:

    MT-001

    MT-002

    MT-003

These identifiers allow subsequent observations,
defects, and corrective activities to reference
the exact test.

---

## Objective

Describe the behavior the test is intended
to establish.

---

## Preconditions

Describe the starting state required for
the test.

---

## Steps

Provide clear, ordered actions for the tester.

Each action should be executable in the
established testing environment.

---

## Expected Result

Describe the observable behavior that should
occur.

Avoid vague expectations such as:

    Everything works correctly.

Prefer:

    The previously saved delivery instructions
    appear in the subsequent checkout session
    without requiring the customer to enter
    them again.

---

## Evidence to Capture

Identify the evidence that would establish
the observed result.

Examples:

- Screenshot.
- Screen recording.
- Observed application message.
- HTTP response.
- Relevant application log.
- Before-and-after state.
- User-confirmed observation.

Capture only evidence relevant to the test.

---

## Actual Result

Initially record:

    NOT EXECUTED

Do not populate this section with the
expected result.

Actual results must come from real execution
or supplied observations.

---

## Test Status

Initially record:

    NOT RUN

After execution evidence becomes available,
the applicable status may be:

    PASS

    FAIL

    BLOCKED

    NOT RUN

Do not assign PASS without supporting
execution evidence.

---

# Evidence Discipline

Manual testing should preserve the distinction
between expected and actual behavior.

---

## Expected Behavior

The outcome established by the approved
requirement and applicable constraints.

---

## Observed Behavior

The outcome actually observed during
test execution.

---

## Inferred Behavior

A reasonable interpretation of an observation
that has not been directly established.

---

## Unknown Behavior

Behavior for which sufficient execution
evidence is unavailable.

---

## Human Acceptance

An explicit human decision that the observed
behavior sufficiently satisfies the applicable
acceptance expectations.

A test plan is not execution evidence.

An expected result is not an actual result.

A screenshot confirms only the state visible
in that screenshot.

A successful workflow confirms only the
conditions and execution path exercised.

Do not generalize limited observations into
complete application correctness.

---

# Evidence Capture

Capture evidence that can confirm or challenge
the expected behavior.

Prefer evidence that makes the actual result
clear without unnecessary investigation.

For example:

    Before:

        Customer has no saved delivery instructions.

    Action:

        Customer saves delivery instructions.

    After:

        A subsequent checkout displays the
        saved instructions.

The evidence should establish the meaningful
state transition.

Do not capture excessive screenshots merely
to demonstrate that testing occurred.

Do not include sensitive personal information,
credentials, tokens, or production customer
data in reusable testing artifacts.

---

# Handling Failed Tests

When an actual test observation contradicts
the expected behavior:

- Identify the test case.
- Preserve the expected result.
- Record the actual observed result.
- Capture relevant evidence.
- Identify the affected requirement.
- Record the test environment.
- Distinguish the observed symptom from
  possible causes.

Do not immediately assume that the
implementation is defective.

Possible explanations may include:

- Implementation defect.
- Incorrect test setup.
- Missing configuration.
- Environment mismatch.
- Outdated deployed implementation.
- Incorrect test data.
- External dependency failure.

Do not assign a confirmed root cause without
sufficient evidence.

Recommend Trace when further investigation
is required.

Recommend Implement when an established defect
has a sufficiently understood corrective scope.

Do not perform the correction during Manual Test.

---

# Handling Blocked Tests

A test is BLOCKED when the required execution
cannot be meaningfully performed.

Examples:

- Required application environment unavailable.
- Required permissions unavailable.
- Required test data unavailable.
- Required dependency unavailable.
- Known implementation defect prevents the
  workflow from being reached.

Record:

    Test case:

    Blocking condition:

    Evidence:

    Affected acceptance expectation:

    Required resolution:

Do not mark a blocked test as passed.

Do not conceal blocked scenarios when reporting
acceptance readiness.

---

# Manual Test vs Verify

Verify gathers technical evidence concerning
implementation correctness.

Manual Test establishes observable behavior
through real execution from the user's perspective.

Verify may establish:

- Source-level requirement coverage.
- Compilation success.
- Runtime initialization.
- Targeted execution reachability.
- Existing automated-check results.

Manual Test may establish:

- Actual user-facing behavior.
- Visual appearance.
- Interactive behavior.
- Business workflow behavior.
- Persistence observed through user actions.
- Applicable human acceptance.

The two activities may examine related behavior,
but their evidence responsibilities differ.

Do not repeat Verify as part of Manual Test.

---

# Manual Test vs Implement

Manual Test evaluates the implemented behavior.

Implement changes the system.

If a test fails, preserve the observation.

Do not modify application source, configuration,
or architecture to make the test pass unless
a separate corrective activity is authorized.

Normal test setup and explicitly authorized
test-data operations are distinct from
implementation changes.

---

# Manual Test vs Document Learning

Manual Test preserves actual acceptance
observations.

Document Learning consolidates the understanding
established across the engineering lifecycle.

Do not generate the complete learning document
during Manual Test.

Preserve useful observations so the subsequent
learning activity can consume them.

---

# Output

Produce a ready-to-use Manual Testing Plan.

The plan should be practical, focused, and
proportionate to the engineering task.

Do not introduce unnecessary test cases merely
to fill a template.

For an ordinary manual-test request, return
the testing plan only.

Do not include implementation proposals,
architecture redesign, or unrelated technical
investigation.

---

# Manual Testing Plan Structure

## 1. Testing Objective

Describe the behavior to be validated through
real execution.

Reference the approved requirement where available.

---

## 2. Testing Scope

Identify:

- Behavior included.
- Relevant business workflows.
- Important acceptance expectations.
- Relevant exclusions.

---

## 3. Verification Context

Summarize the technical evidence already
established.

Identify the remaining confidence gaps that
manual testing should address.

Do not repeat the complete Verification Report.

---

## 4. Prerequisites

Identify the minimum requirements for
executing the testing plan.

Distinguish unavailable prerequisites from
confirmed prerequisites.

---

## 5. Setup

Provide the preparation instructions required
before executing the tests.

---

## 6. Test Cases

Present the smallest useful set of test cases.

Include applicable:

- Primary happy path.
- Important edge cases.
- Relevant failure scenarios.
- Focused regression observations.

For each test, provide:

    Test case ID:

    Objective:

    Preconditions:

    Steps:

    Expected result:

    Evidence to capture:

    Actual result: NOT EXECUTED

    Status: NOT RUN

---

## 7. Success Criteria

Describe the conditions required for human
acceptance.

Success criteria should reflect the approved
Requirement and relevant remaining confidence
gaps.

Do not establish new acceptance requirements
during testing.

---

## 8. Evidence Summary

Identify the evidence that should be preserved
after execution.

Do not populate this section with fabricated
observations.

---

## 9. Testing Status

When generating the plan, record:

    Plan Status: PREPARED

    Execution Status: NOT RUN

    Acceptance Status: PENDING

A prepared plan does not establish completed
manual testing.

---

## 10. Knowledge Context Audit

When required by project instructions,
record the actual knowledge consumed.

Applicable sources may include:

- Project AGENTS.md.
- Invoked skill.
- Current Request.
- Confirmed Requirement.
- Implementation Report.
- Verification Report.
- Relevant Engineering Memories.
- Available environment information.

Do not claim consumption that did not occur.

---

# Illustrative Manual Testing Plan

The following example is conceptual.

It demonstrates the intended testing methodology.

It does not represent an executed engineering task.

---

## Testing Objective

Validate that customers can save delivery
instructions and retrieve them during a
subsequent checkout session.

## Verification Context

Assume Verify established:

- Source-level implementation coverage.
- Existing customer preference ownership.
- Successful targeted compilation.

Actual persistence and retrieval through
the running application remain unproven.

## Prerequisites

- Application running in an authorized
  testing environment.
- Two independent test customer accounts.
- Ability to begin checkout.
- The relevant implementation deployed
  to the testing environment.

## Setup

1. Sign in using the first test customer.
2. Confirm the starting state of the customer's
   saved delivery instructions.
3. Prepare a distinguishable test instruction.

---

## MT-001 — Save and Retrieve Instructions

### Objective

Confirm the primary persistence-to-retrieval
behavior.

### Preconditions

The first test customer is authenticated.

### Steps

1. Open the relevant delivery instruction
   interface.
2. Enter a distinguishable test instruction.
3. Save the instruction.
4. Leave the current checkout session.
5. Begin a subsequent checkout session.
6. Observe the delivery instruction value.

### Expected Result

The previously saved instruction is retrieved
and displayed during the subsequent checkout.

### Evidence to Capture

- Saved instruction value.
- Observed value during the subsequent checkout.

### Actual Result

NOT EXECUTED

### Status

NOT RUN

---

## MT-002 — Update Existing Instructions

### Objective

Confirm that updating the saved instruction
replaces the previous preference.

### Preconditions

MT-001 has established an existing saved
instruction.

### Steps

1. Open the existing saved instruction.
2. Replace it with a different test value.
3. Save the updated instruction.
4. Begin a subsequent checkout session.
5. Observe the retrieved value.

### Expected Result

The updated instruction is retrieved.

The previous value is no longer presented
as the current saved preference.

### Evidence to Capture

- Previous instruction.
- Updated instruction.
- Retrieved instruction.

### Actual Result

NOT EXECUTED

### Status

NOT RUN

---

## MT-003 — Customer Ownership

### Objective

Confirm that saved instructions remain
associated with the owning customer.

### Preconditions

The first test customer has a saved
instruction.

A second independent test customer exists.

### Steps

1. Sign out of the first customer account.
2. Sign in using the second test customer.
3. Begin checkout.
4. Observe the available delivery instructions.

### Expected Result

The second customer does not receive the
first customer's saved delivery instructions.

### Evidence to Capture

- Relevant customer context without exposing
  sensitive identifiers.
- Observed delivery instruction state.

### Actual Result

NOT EXECUTED

### Status

NOT RUN

---

## MT-004 — Existing Checkout Without Saved Instructions

### Objective

Confirm that the existing checkout workflow
remains usable without a saved preference.

### Preconditions

Use a test customer without saved delivery
instructions.

### Steps

1. Begin checkout.
2. Continue through the relevant existing
   checkout steps without saving instructions.
3. Observe whether the existing workflow
   remains available.

### Expected Result

The existing checkout workflow remains usable
without requiring a saved instruction.

### Evidence to Capture

- Relevant checkout state.
- Any unexpected blocking behavior.

### Actual Result

NOT EXECUTED

### Status

NOT RUN

---

## Success Criteria

- Saved instructions are retrieved during
  subsequent checkout.
- Updating instructions replaces the previous
  saved preference.
- Customer ownership remains isolated.
- Existing checkout behavior remains available
  without saved instructions.
- No unresolved material acceptance blocker
  remains within the tested scope.

## Testing Status

Plan Status: PREPARED

Execution Status: NOT RUN

Acceptance Status: PENDING

---

# Recording Actual Test Results

When the human subsequently provides execution
observations, record the actual results against
the corresponding test cases.

Preserve:

- Test case identifier.
- Expected result.
- Actual result.
- Execution environment.
- Supporting evidence.
- Test status.
- Material limitations.

Do not rewrite the original expected result
to match the observed behavior.

If the expected behavior was incorrect,
record the discrepancy and recommend the
appropriate requirement or clarification
activity.

---

# Acceptance Status

Keep acceptance separate from test execution.

Applicable acceptance states may include:

    PENDING

    ACCEPTED

    NOT ACCEPTED

Record ACCEPTED only when the human engineer
or designated acceptance owner explicitly
confirms acceptance.

Do not infer acceptance merely because all
recorded test cases passed.

When acceptance is established, recommend
Document Learning if applicable.

When acceptance is not established, identify
the next justified engineering activity.

Do not automatically execute that activity.

---

# Artifact Handling

Follow applicable project AGENTS.md for
Request and Response resolution.

When processing a formal engineering Request:

- Identify the original Request.
- Preserve the original Request.
- Resolve the corresponding Response location.
- Produce the Manual Testing Plan in the
  authorized Response artifact.
- Include the applicable Knowledge Context Audit.
- Record unavailable prerequisites and blockers.

Do not modify:

- Application implementation.
- Original Request.
- Unrelated engineering artifacts.
- Engineering Memory.
- Project Memory.
- Project Knowledge.
- Project instructions.
- Reusable engineering skills.

The corresponding Response is the permitted
documentation exception when authorized by
project instructions.

When subsequently recording actual results,
follow the authorized artifact maintenance
convention.

Do not silently overwrite historical testing
evidence.

Respect explicit restrictions on artifact writing.

Before concluding, confirm that the required
Response was successfully written.

---

# Completion Criteria

## Plan Preparation

The Manual Testing Plan is complete when:

- The approved behavior is understood.
- Relevant verification confidence gaps
  have been identified.
- Required prerequisites are documented.
- Setup instructions are practical.
- The primary happy path is covered.
- Important edge cases are included where
  relevant.
- Relevant failure scenarios are included
  where justified.
- Expected results are observable.
- Evidence requirements are clear.
- Success criteria reflect the approved
  requirement.
- The required testing artifact is produced.
- Unexecuted tests remain explicitly marked
  as NOT RUN.

Plan completion does not mean testing
execution is complete.

---

## Testing Execution

Manual testing execution is complete when
the applicable authorized test cases have
been executed or their unresolved status
has been explicitly recorded.

Preserve actual results and evidence.

Do not claim successful testing when required
acceptance scenarios remain unexecuted,
failed, or blocked.

---

## Human Acceptance

Human acceptance is established only when
the designated human explicitly accepts the
observed behavior.

Keep these three responsibilities separate:

    Preparing the testing plan.

    Executing the tests.

    Accepting the implementation.

---

# Final Principle

Reality is more valuable than assumptions.

Start with the smallest meaningful test.

Focus on observable behavior.

Capture evidence that can confirm or challenge
the expected result.

Do not confuse planned testing with executed
testing.

Do not confuse executed testing with human
acceptance.

Preserve what actually happened.

Allow subsequent engineering learning to
build upon real observations.
