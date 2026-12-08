Use the qpda-adversary-review skill to check one review report.

Tool: {tool}
Part: {part}
Components, each to be cloned at the given version:
{components}

Inputs in ./input/: report.qmd (the review), session.jsonl (the session that produced it), tool.yaml (the tool entry with declared features), prompt_check.txt (result of the mechanical prompt check).

Write your review to ./adversary.qmd in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".
