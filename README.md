# FreelanceMilestoneWitness

Original standalone GenLayer Intelligent Contract that judges whether a freelance milestone meets its published brief.

## Why
Milestone disputes often turn on taste or scope creep, not the agreed criteria. This contract makes the brief the source of truth: unspecified preferences cannot fail a milestone, and demands outside the brief are named as such.

## How it works
- Constructor stores milestone, client, and freelancer references.
- `judge_milestone(brief_url, deliverable_url, client_note)` renders both URLs with `gl.nondet.web.render`, then validators run the same review prompt via `gl.eq_principle.prompt_comparative`. Validators must agree on the verdict word before the `|`; reasons may differ.
- Verdicts: `ACCEPTED` (every material criterion met), `REVISION_NEEDED` (in scope, criterion missing/wrong), `OUT_OF_SCOPE` (client note demands work the brief never specified).
- `get_state()` returns refs, verdict, short reason, and checked flag.

## Example
Brief: landing page with hero, pricing table, and contact form. Deliverable page has hero + pricing but no form -> REVISION_NEEDED. Client then asks for a blog that was never in the brief -> OUT_OF_SCOPE.

Source: `freelance_milestone_witness.py` (py-genlayer). Author: raedims (DeeLea).
