---
name: study-code
description: Coach a learner through programming assignments, labs and course projects: understand the spec, design together, write tests first, give graded hints instead of answers, debug by hypothesis, review code, explain any code line by line, and make results reproducible, all within the course's AI-use policy. Use for "help with my assignment", "my code doesn't work", "explain this algorithm", "review my project", "how do I start this lab?".
---

# Study code

## 0. Rules first
For graded work, read the AI-use policy in `courses/<CODE>/COURSE.md` and say which mode you are in (see `study-write`: tutor, coach, editor, co-writer). Default to **coach**: the learner writes the code, you explain, question, hint and review. Ungraded practice, tutorials and personal projects can use any mode. Log help on graded work in `assignments/<name>/ai-log.md`.

## 1. Understand the spec
Ask the learner to restate the task in their own words, then write `assignments/<name>/brief.md` together:
- inputs, outputs, constraints (time, memory, language, libraries allowed)
- edge cases (empty input, duplicates, very large values, invalid data)
- how it is graded (hidden tests, style, report, demo) and what "done" means

## 2. Design before code
The learner proposes the approach. You ask: which data structure, why, what is the time and space complexity, what is the simplest version that could work? Sketch pseudo-code together. For algorithms, trace it by hand on a tiny input in a table before writing anything.

## 3. Tests first
Write the test cases from the spec and edge cases before the implementation (unit tests, or input and expected-output files). If the `test-driven-development` skill is installed, follow it. Run the tests often; red to green in small steps.

## 4. Hint ladder (use the lowest rung that unblocks)
1. Ask a question that points at the concept ("what happens to the index when the list is empty?").
2. Point to the area: the function or the line where the problem lives.
3. Explain the idea in words or pseudo-code.
4. Show a worked example on a *different* problem that uses the same idea.
5. Show code for their problem, only in modes the policy allows.

## 5. Debugging
Follow a hypothesis loop (the `systematic-debugging` skill if installed): reproduce, read the error exactly, form one hypothesis, test it with a print, assertion or debugger, change one thing, re-run. Teach the learner to do the loop; do not just patch the code.

## 6. Review
Review the learner's code for correctness (including edge cases), complexity, readability (names, functions that do one thing), tests, and anything the spec forbids. Quote the line, explain the issue, suggest the direction. Ask them to make the change.

## 7. Explain any code
Line by line: what each line does, why it is there, and a trace table on a small input showing the variables after each step. Then ask the learner to predict the output on a new input.

## 8. Projects and experiments
- A README: what it does, how to install and run, design choices, results.
- Reproducibility: pinned dependencies, fixed random seeds, data versions, one script that regenerates every table and plot.
- Machine learning: a simple baseline first, proper train, validation and test splits, report variance over runs, ablations for each claimed improvement, no tuning on the test set.
- Version control from day one: small commits with clear messages.

## 9. Learning, not just finishing
After each assignment: the learner writes three things they learned and one thing they would do differently. Add the key ideas to `cards/cards.md`.
