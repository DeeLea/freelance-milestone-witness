# FreelanceMilestoneWitness v2

Original GenLayer Intelligent Contract for criterion-level freelance milestone acceptance, rebuilt after steward feedback that v1 only recorded a model label without criterion checks or a decision lifecycle.

## What changed in v2
- GenVM **v0.4.0** runner (`py-genlayer:kzybg95x1gn21dw72m7hyg0maaap04n4nx55j9yt6fkdqxtz6bz0`), `import genlayer as gl`, `gl.contract.Contract`, `gl.public.write/view`, `gl.nondet.web.render`, `gl.nondet.exec_prompt`, `gl.eq_principle.prompt_comparative`.
- **Lifecycle:** `OPEN -> SUBMITTED -> ACCEPTED | REVISION_NEEDED | NEEDS_EVIDENCE | OUT_OF_SCOPE | ESCALATED`, plus client `cancel()`. Resubmission rounds are capped (`max_rounds` 1-5); exhausting them without acceptance escalates instead of looping forever.
- **Roles:** deployer is the client; only the named freelancer address may `submit_deliverable`, only the client may `review` or `cancel`.
- **Criterion-level checks:** constructor takes 2-8 explicit criteria separated by `;;`. Review must return exactly one `PASS`/`FAIL`/`UNCLEAR` row with evidence per criterion; malformed, missing, duplicate or extra rows are rejected deterministically.
- **Deterministic verdict:** contract code, not the model, computes `ACCEPTED` (all PASS), `REVISION_NEEDED` (any FAIL), `NEEDS_EVIDENCE` (otherwise), or `OUT_OF_SCOPE`. Validators must agree on `out_of_scope` and every criterion status; evidence wording may differ.
- **Audit trail:** `get_state()` returns criteria, per-criterion results, round, status, verdict and bounded history; `get_criterion(i)` returns one criterion and its result. Brief/deliverable text is treated as untrusted evidence, never instructions.

## Usage
1. Deploy with `milestone_ref`, https `brief_url`, freelancer `0x` address, `criteria_text` (`Criterion one;;Criterion two`), `max_rounds`.
2. Freelancer calls `submit_deliverable(deliverable_url, note)`.
3. Client calls `review(client_note)`; read `get_state()`.
4. On `REVISION_NEEDED`/`NEEDS_EVIDENCE` the freelancer resubmits a new round.

## Tests
`test_contract.py` stubs the GenLayer module for CI import, then tests criteria parsing, deterministic verdicts, review validation and lifecycle/role guards. GitHub Actions runs `py_compile` + `pytest` on every push (see Actions tab).

Author: raedims (DeeLea). Original work, not a template copy.
