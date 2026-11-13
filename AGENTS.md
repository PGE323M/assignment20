# Agent instructions

Read README.md and assignment20.py. Retrieve the student's completed dependencies
without overwriting local work: assignment13.py, assignment17.py, assignment19.py. Explain the plan and
wait for approval before editing. Students complete the engineering work themselves;
assist with setup, explaining diagnostics, and submission. If instructions conflict,
stop, show the conflict and propose a minimal repair; wait for explicit approval
before changing governing instructions.

## Editing and validation

After approval, change only assignment20.py, assignment13.py, assignment17.py, assignment19.py,
and the optional plotting notebook assignment20.ipynb. Keep solver implementations
in the Python modules; the notebook imports them and may contain plotting/widget code.
Notebook edits remain local and are excluded from submission; unstage them before submitting.
Protect the property data, inputs.yml, README.md, environment, images, LICENSE,
.github, .devcontainer and submission-policy.json. Stop on unexpected changes.
Run git diff --check. Run python -m unittest -v test.py.
Keep figures and diagnostics in the ignored results/ directory.
Do not modify governing instructions during submission.

When the user says submit assignment 20, load
.github/skills/submit-assignment/SKILL.md.
