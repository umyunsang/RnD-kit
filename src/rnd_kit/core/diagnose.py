"""Field-independent keep/discard decision for a finished run.

Combines two SOTA results. (1) The governed harness (arXiv:2611.23678): a control
plane — not the proposing model — owns keep/discard, and governance findings are
recorded, not allowed to erase valid trials. (2) ProbeAgent (arXiv:2611.26897):
the same unsuccessful outcome can be a genuine negative result OR an error layer
below the hypothesis; classify before deciding. A failure in a downstream stage
(a governance/export check) when the trials were valid is NOT an experiment
failure. A dead intervention (it never fired) is an implementation error, not a
refutation (EpiCompass error 4, arXiv:2611.25214, E161).
"""
from __future__ import annotations

def classify_run_outcome(*, trials_valid, failing_stage=None, trial_stage="live_trials",
                         governance_broken=0, intervention_fired=None):
    """Returns {decision: keep|rerun|ask, run_class, reason}."""
    if intervention_fired is False:
        return {"decision": "rerun", "run_class": "dead_intervention",
                "reason": "the intervention never fired — an implementation error, not a result; "
                          "fix the trigger and re-run as a child (EpiCompass error 4)"}
    if trials_valid and failing_stage and failing_stage != trial_stage:
        return {"decision": "keep", "run_class": "downstream_governance_failure",
                "reason": f"the {trial_stage} completed valid; the failure is in '{failing_stage}', "
                          f"a governance stage. Record the finding ({governance_broken} broken), "
                          f"keep the valid trials (governed-harness contract)"}
    if not trials_valid:
        return {"decision": "rerun", "run_class": "experiment_failure",
                "reason": "the measured stage did not complete valid — repair the node and re-run"}
    return {"decision": "keep", "run_class": "clean",
            "reason": f"trials valid; {governance_broken} governance findings to fix in place"}
