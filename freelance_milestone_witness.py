# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
from genlayer import *


class FreelanceMilestoneWitness(gl.Contract):
    milestone_ref: str
    client_ref: str
    freelancer_ref: str
    verdict: str
    reason: str
    checked: bool

    def __init__(self, milestone_ref: str, client_ref: str, freelancer_ref: str):
        self.milestone_ref = milestone_ref
        self.client_ref = client_ref
        self.freelancer_ref = freelancer_ref
        self.verdict = "UNCHECKED"
        self.reason = ""
        self.checked = False

    @gl.public.write
    def judge_milestone(self, brief_url: str, deliverable_url: str, client_note: str) -> None:
        def judge() -> str:
            brief = gl.nondet.web.render(brief_url, mode="text")[:8000]
            deliverable = gl.nondet.web.render(deliverable_url, mode="text")[:8000]
            prompt = (
                "You are a neutral milestone reviewer. Compare the brief with "
                "the deliverable. ACCEPTED if every material acceptance "
                "criterion in the brief is met. REVISION_NEEDED if the work is "
                "in scope but a material criterion is missing or wrong. "
                "OUT_OF_SCOPE if the client note demands work the brief never "
                "specified. Ignore style preferences not in the brief. "
                "Reply with exactly one line: VERDICT|one short reason.\n\n"
                f"Milestone: {self.milestone_ref}\nClient note: {client_note}\n\n"
                f"BRIEF:\n{brief}\n\nDELIVERABLE:\n{deliverable}"
            )
            return gl.nondet.exec_prompt(prompt).strip()
        raw = gl.eq_principle.prompt_comparative(judge, principle="Both answers must name the same verdict word before the '|' (ACCEPTED, REVISION_NEEDED, or OUT_OF_SCOPE). Reasons may differ.")
        parts = raw.split("|", 1)
        verdict = parts[0].strip().upper()
        if verdict not in ("ACCEPTED", "REVISION_NEEDED", "OUT_OF_SCOPE"):
            verdict = "REVISION_NEEDED"
        self.verdict = verdict
        self.reason = parts[1].strip()[:500] if len(parts) > 1 else ""
        self.checked = True

    @gl.public.view
    def get_state(self) -> dict:
        return {"milestone_ref": self.milestone_ref, "client_ref": self.client_ref, "freelancer_ref": self.freelancer_ref, "verdict": self.verdict, "reason": self.reason, "checked": self.checked}
