---
name: study-course
description: Set up and run university or online courses. Turns a syllabus or course page into a course folder with a week-by-week schedule, deadlines, assessment weights, readings and the course's AI-use policy, keeps a semester view of every deadline, and runs a weekly rhythm (preview, lecture notes, flashcards, problem sets). Use when a learner starts a semester, a degree or a new module ("I just started my master's", "set up my courses", "organise this module", "what is due this week?").
---

# Study course

A course is not one exam. It is weekly material, several assessments and deadlines that collide. This skill keeps all of it in one place so nothing is late and every week builds on the last.

## 1. Semester setup (once)
Ask, in one message: the programme and term dates, the list of courses (code and name), where syllabi and course pages are (files or pasted text), hours available per week, and any course the learner is worried about.

Create in the learner's workspace:
```
SEMESTER.md                 every course, every deadline sorted by date, weekly hour budget
courses/<CODE>-<short>/
  COURSE.md                 the facts (template below)
  STATE.md                  where we are in this course, next steps, mastery per topic
  materials/                slides, handouts, papers, recordings' transcripts (learner's own)
  notes/                    wk01.md, wk02.md ... one page per week
  lessons/                  study-teach lessons for the hard topics
  cards/cards.md            flashcards for this course
  papers/                   paper notes (study-papers) and references.bib
  assignments/<name>/       brief.md, rubric.md, plan.md, ai-log.md, drafts/
```

`COURSE.md` template:
```
# <CODE> <Course name>
Lecturer / TA: ...            Contact or office hours: ...
Schedule: day, time, room or link
Assessment: item | weight | due date | format (exam, report, code, presentation)
AI-use policy (exact words from the syllabus or lecturer): "..."
  If none is published: "Not stated. Until confirmed, AI is used as a tutor and reviewer only."
Readings / textbook: ...
Prerequisites I am weak in: ...
Weekly topics: wk1 ..., wk2 ..., ...
```
Fill it from the syllabus. Quote the policy word for word. If it is missing or vague, tell the learner to ask the lecturer, and record the answer with the date.

## 2. Weekly rhythm (suggest it, then follow it)
- **Before the lecture (15 to 20 min):** skim the slides or reading. Write five questions the lecture should answer.
- **After the lecture (30 to 45 min):** the learner explains the main idea back in their own words first. Then write `notes/wkNN.md`: a frame (definitions, key ideas, how they connect), one worked example, open questions, and source tags (slide or page). Add 5 to 10 cards with `study-cards`.
- **Mid-week:** the problem set or lab, with `study-code` or `study-practice` as a coach.
- **Hard topic?** Make a full lesson with `study-teach` (analogy, frame, steps, try-it, quiz).
- **Weekend (20 min):** update `SEMESTER.md`, review due cards, plan next week, update each course's `STATE.md`.

## 3. Deadlines and milestones
For every assessment, plan backwards from the due date and write the milestones into `SEMESTER.md`:

| When | Milestone |
| --- | --- |
| D-21 | Read the brief and rubric; list every requirement; ask the lecturer about anything unclear |
| D-14 | Outline or design done; sources found (`study-papers`) |
| D-7 | Full draft or working code with tests |
| D-3 | Review against the rubric; fix the biggest gaps |
| D-1 | Final checks: format, references verified, submission rules; submit early |

When two deadlines collide, move the earlier milestones of one of them forward, not the last day. Say so to the learner.

## 4. Exams inside a course
For a mid-term or final, hand over to the exam pipeline: `study-map` on past papers if they exist, then `study-plan` with the exam date, `study-practice` for mocks.

## 5. Catch-up on prerequisites
Master's students often arrive with gaps (proofs, probability, linear algebra, algorithms, a language). Make short catch-up lessons with `study-teach` in the order the course needs them, and keep them in `courses/<CODE>/lessons/`.

## 6. Integrity
The AI-use policy in `COURSE.md` governs all help on graded work. `study-write` and `study-code` read it before helping. Learning, explaining, quizzing and feedback on the learner's own work are almost always fine. Producing work to submit as the learner's own usually is not.
