# Term view: which course gets the next hour

Read this when the student asks where to put their time across courses ("which course should I study?", "plan my finals", "what should I prioritise this week?"), and at the start of a full audit when two or more courses have an exam or deadline within about ten days.

Everything else in this skill works inside one course. But a student taking four or five courses makes a bigger choice first: which course to open. An hour moved from a course where little is left to gain to one where a lot is still open is worth more than any improvement in how that hour is spent. This is arithmetic and judgment, not learning science; say so if asked.

## What you need

For each course this term:
- **Credits.** Courses with more credits move the average more.
- **Grade so far:** what share of the course grade is already decided, and the mark on it. Ask the student; never guess a grade and never infer one from quiz results. Don't store student IDs.
- **What is left:** each remaining assessment (final, midterm, assignment, lab, project) with its weight and date. From the syllabus and the exam schedule (often in a shared folder such as `_General/`). Check for grading rules that change the weights: "final replaces a lower midterm", "must pass the final to pass the course", dropped lowest quiz.
- **Where the student stands on it:** from that course's `LEARNER_RECORD.md` and Results if they exist; otherwise the student's own estimate, marked as such.
- **Anything at risk:** a course near a pass/fail line, a prerequisite grade needed for a program, a target the student has set.

Missing pieces go under "Could not assess", with the question that would fill them. Triage with what you have. If a course file contradicts itself or the student (two different weights for the same item, a date that doesn't match the schedule), say which figure you used and tell the student to confirm it; a wrong weight changes the ranking. Where you have to guess how long a task takes, say it is your guess.

## How to rank

For each remaining assessment, estimate **marks still open**: its weight in the course × the gap between what the student would likely score today and what is realistically reachable with work. Weight that by credits. Then adjust for:

- **Urgency:** what is due soonest gets time now even if it is smaller, but only as much as it needs.
- **Cost to gain:** a course where the student is at 60% on exam-level problems usually returns more per hour than one where they are at 90%. A course where nothing has been started may need a block of hours before any marks arrive; say so.
- **Thresholds:** a pass/fail line, a "must pass the final" rule or a program requirement outranks the arithmetic.
- **Cheap certain marks:** an assignment or lab report worth a few percent that only needs finishing is often the best hour available. Don't let exam prep crowd it out.

Don't pretend to precision. "Marks per hour" can't be measured; the output is a ranking with reasons and a rough split of the available hours.

## Report

```markdown
# Term triage · <term> · <YYYY-MM-DD>

**Where the next hours should go:** <one or two sentences, bluntly.>

| Course (credits) | Decided so far | Still open | Next assessment (date, weight) | Standing on it | Priority |
|---|---|---|---|---|---|

## This week
<Rough split of the hours the student says they have, as shares or hours per course, with the one thing to do in each.>

## Risks
<Thresholds, clashes (two exams in two days), anything that could cost a course.>

## Could not assess
<Missing grades, weights or dates, and who can supply them.>
```

Keep it to about 400 words. Save it as `TERM_TRIAGE.md` in the term folder (the one that holds the course folders) on the student's yes, each triage under its own dated heading with the newest at the top; in chat, hand it over as a file. Redo it after each graded result and whenever the exam schedule changes: a triage from three weeks ago is worse than none.

The student decides. If they choose to put time into a course they enjoy over one that pays more, record it and move on.
