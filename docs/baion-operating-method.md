# How BAION operates with AI workers

The BAION Vault Method (BVM) is a file-based reference methodology for teams that need to recover what was decided, what was checked, and which version was accepted. BVM v0.3.0 ships method v0.1.1. The public repository is under the MIT License. [Core specification](../SPEC.md) · [License](../LICENSE)

The project's rule is simple. **Agents may propose state. Receipts establish it.**

## How work becomes accepted state

The operator gives a worker a bounded assignment with named outputs, observable pass conditions, and a point at which to stop. The worker keeps proposed changes in working space and returns the artifacts with receipts for the checks it actually ran. A receipt identifies the evidence, the version examined, and the scope of the result. A handoff carries open questions and unresolved failures forward so the next worker can pick up from the record.

The candidate is fixed before a separate reviewer checks it. The review identifies the exact bytes, the criteria applied, and any gaps left open. The authorized promotion decision binds the candidate and its receipts and records which version is current. If a claim later fails, a correction points to the preserved version and explains what changed.

## Principles

- **Keep uncertainty visible.** If the source that could settle a claim is unavailable, record the gap. A proxy can answer a narrower question when its scope is clear.
- **Match the evidence to the claim.** A record of authorization answers who approved an action. A result about a system needs evidence from that system. A negative result needs a check that can detect a known positive case.
- **Give the review its own scope.** BAION assigns a reviewer from another model vendor for its CLI handoff process. Two reviewers looking at the same incomplete material still share the same evidence gap.
- **Keep decisions traceable.** Hashes let a reader identify the versions used in a review. Preserve earlier versions and their corrections so a later reader can see how the decision changed.

The public checker evaluates declared structure and evidence bindings. It leaves factual judgment and the adequacy of the evidence to reviewers. [Conformance and limits](conformance-and-limits.md)

## What BAION has observed

These are BAION's own operating observations as of December 2026. The public [field reports](field-reports/README.md) give examples of how evidence and review failures are handled.

| Control | Observation and open work |
| --- | --- |
| Staged trash, Phase 1 | BAION installed Phase 1 and recovered a staged test file with a matching content hash. That live check demonstrates the restore for that test file. |
| Staged trash, Phase 2 | BAION wrote a kernel-level deletion control using Linux Landlock. The writer reported fixture results. Separate review and live installation are still pending. |
| CLI handoff startup revision | BAION approved a startup instruction for CLI workers. The v2.1.3 protocol and launcher revision was drafted and reviewed. Its live canary and adoption are still pending. |

## Working with a driver and a shadow

One driver assigns bounded tasks to workers and brings their results together. A separate shadow follows the live work and challenges findings without editing the work. An independent reviewer checks the plan and the result at the start and end of each stage of work or goal. Simple scripted watches surface alerts and coordination messages so the team can stay informed without repeatedly checking for updates.

## Implementation licensing

A detailed implementation pack is available to license at [baion.dev](https://baion.dev).
