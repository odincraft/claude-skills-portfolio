# The checks

For each check: what it asks, the evidence that settles it, what a Fix looks like, and the usual remedy. Section numbers (§) point to `learning-science.md`.

Thresholds below marked *(rule of thumb)* are working defaults, not research findings. Use judgment and say they are rules of thumb if you quote them.

## Contents
- Core checks 1-9
- Additions 10-18 (each can be removed by the student)
- Analogies and links to earlier material

---

## Core checks

### 1. Course alignment
**Asks:** Is the teaching built on this course's lectures, notation, methods and past exams, or on general knowledge of the subject?
**Evidence:** Pick three things taught this session and find each in the course files (slide, page, problem number). Compare notation and method with the course's. Check whether the questions asked resemble the past exams in form.
**Fix when:** content can't be traced to the course; a method or notation differs from the professor's; past exams exist and haven't been opened; material outside the exam's scope is being taught.
**Also Fix when:** a locked question was shown, quoted or cloned outside its mock or unit-closer slot, a sealed paper was opened, or a shown question wasn't recorded `USED`.
**Remedy:** name the lecture or past-exam question each topic comes from before teaching it; switch to the course's method even where another is neater, because the marking scheme follows the course.

### 2. Points weighting
**Asks:** Does study time follow the marks?
**Evidence:** the points map (SKILL.md step 2). Compare each topic's share of marks with its share of time.
**Fix when:** a topic worth few marks has taken a large share of the session while a topic worth many has had little or none; or the student has gone deep on a sub-case (an exception, a derivation that is never examined) of a topic whose standard question they can't yet do; or the student is still stuck on a topic worth about 5% of the marks or less after two focused attempts (*rule of thumb*) and the session stayed on it; or time keeps going to a topic the student already answers right unaided at exam level ("one more" on known material is the commonest leak, and the most pleasant one).
**Also Fix when:** `EXAM_DNA.md` exists and practice draws on a low-yield source pool (old exams by other instructors with no score-3 parents, say) while the high-yield pools wait: weigh source pools as well as topics.
**Watch when:** time and marks roughly match but the highest-marks topic is being left for last, close to the exam.
**Remedy:** state the marks at stake on both sides, park the niche topic with a one-line note of where it stopped, and move to the standard exam question on the bigger topic. For a topic the student is already doing well, move on and put it on the recheck list for another day. Depth on a niche topic is fine once the high-marks topics are secure, or when the student chooses it knowingly.

### 3. Explaining versus practising
**Asks:** Who is doing the work?
**Evidence:** go through the session and tag each stretch as *student producing* (solving, recalling, explaining back from memory, deriving) or *student receiving* (reading an explainer, being told, watching a worked solution). Explaining back with the notes open, or while Claude fills the gaps, counts as receiving: the benefit of explaining comes from recall (§6). Count explainers built against problems attempted.
**Fix when:** a topic has been explained and exemplified and the student still hasn't attempted a problem alone; explainers outnumber attempted problems; the student asks for a re-explanation of something they could try instead; no full past paper or timed set has been done with the exam near.
**Remedy:** one clear explanation and a worked example, then a faded example, then problems without help (§5). After the first pass on a topic, most of the remaining time should be the student producing answers (§1). There is no research-backed ideal ratio; "more than half the time producing, once a topic has been introduced" is a rule of thumb.

### 4. Learning science
**Asks:** Are the methods in use ones the evidence supports for retention and exam performance?
**Evidence:** list what is actually being done this session and compare with `learning-science.md`.
**Fix when:** the session leans on low-utility methods (rereading, re-explaining, summarising, highlighting) with no retrieval; practice is all massed in one sitting with nothing returning from earlier days; problems are blocked by type so the student never has to choose the method (two or more lectures studied and no mixed set or surprise question from an earlier one); answers are shown before the student tries; feedback is only "right/wrong".
**Also Fix when:** Claude justifies a choice with an unsupported idea (learning styles, a fixed attention span, "you're a visual learner").
**Remedy:** name the supported replacement and make the swap now: retrieval for rereading, mixed for blocked, attempt-first for answer-first.

### 5. Question difficulty
**Asks:** Are the questions at the level and in the style of the real exam, and aimed at what the student doesn't yet know?
**Evidence:** put two or three questions Claude asked beside two or three from a past exam. Compare: number of steps, parts per question, whether the method is named or must be chosen, how unfamiliar the context is, the verbs ("state" versus "justify" or "design"), marks and minutes per question. Check the student's success rate and the learner record's "secure" list.
**Fix when:** questions are single-step where the exam is multi-step; the method is handed over where the exam makes the student pick it; the student gets nearly everything right first time with little effort (*rule of thumb:* about nine in ten or more means the set is telling you nothing); questions keep landing on topics the learner record marks secure while weak ones go untested; the student asks questions whose answers they already know.
**Also Fix when:** `EXAM_DNA.md` lists mutation rules (`M1..Mk`) and practice is only bare textbook exercises, never the mutated variants the exam uses.
**Remedy:** use real past-exam questions, then questions modelled on them part for part; raise difficulty until the student is working for the answer; move testing to the weak list. Keep one past paper back (normally the most recent; `LOCKED_BLIND` in the spoiler registry): a paper the student has already seen can't tell them how ready they are. Its marks, question types and style are read and used, but its questions are not shown or cloned until the full timed mock. With a single past paper, hold it back the same way and model practice on its question types. Easy questions are fine as a first step on a brand-new topic (§5), and should not be counted as evidence of readiness.

### 6. Explainer quality
**Asks:** Was each explainer needed, helpful, the right kind, and no more complicated than the idea?
**Evidence:** for each explainer this session: what prompted it; whether the student could do a problem afterwards that they couldn't before; its length against the size of the idea; whether one on the same topic already exists in the course folder. Check the kind against `subject-profiles.md`.
**Fix when:** an explainer was produced where a problem attempt would have shown whether one was needed; it duplicates an existing one; it is text where the content is a process, a structure or a relationship that a diagram would carry (or the reverse: a diagram or interactive page where two sentences would do); it adds side material, decoration or advanced cases the exam doesn't need (§8); it introduces the general case before a concrete one; the student needed it re-explained.
**Too few is also a Fix:** the student is failing the same kind of problem repeatedly and has only been given answers, never a different representation of the idea.
**Remedy:** say which kind fits and why (block diagram for a system with signals, flowchart for a decision procedure, worked example for a calculation, table for look-alike cases, interactive model only where changing a number shows something a static figure can't). Cut it to what the exam question needs. Follow it with a problem straight away.

### 7. The plan
**Asks:** Is there a plan, is it built on the points map and the exam date, and is it being followed?
**Evidence:** find the plan (`PROGRESS.md`, a plan file, or the plan stated in chat). Compare its order with the points map and its pace with the days left. Compare what was planned for this session with what happened. Look for changes to the plan and whether a reason was recorded.
**Fix when:** no plan; the plan goes lecture by lecture with equal time regardless of marks; it has no practice papers or leaves them all to the last day; it can't be finished by the exam at the current pace; the session drifted from it with no stated reason; it was changed silently.
**Also Fix when:** `EXAM_TARGETS.md` exists and its named target problems haven't been attempted cold; or a mid-stream revision changed today's block, or has no one-line dated reason.
**OK even when changed:** a plan that moved because of new evidence (a weak spot found, an announcement about scope) and says so.
**Remedy:** reorder by marks, put a timed past paper early enough to act on its results, write the reason for every change in one line.

### 8. Memory
**Asks:** Are mistakes, recurring questions and struggle areas saved, and do they change what is taught and tested?
**Evidence:** count the wrong answers and repeated questions in the session; check each against the mistake logs and `LEARNER_RECORD.md`. Then check the reverse direction: of the questions asked this session, how many targeted logged weak spots, and how many targeted things marked secure?
**Fix when:** mistakes happened and nothing was saved; the same question has been asked in two sessions and isn't recorded as recurring; logged weak spots haven't come back in later practice; most questions hit secure topics; mistakes are logged by topic only, with no step, so a step that fails across several topics is never seen as one weakness. The last one is the false-confidence trap: a run of right answers on known material feels like progress and tells the student nothing about the exam (§7).
**Remedy:** save now (see `records.md`), then pull the next practice set from the weak list, and bring each logged mistake back, with new numbers, until it has been answered correctly without help on two separate days (§2). Have the student say the rule behind each mistake in their own words before you give yours (§6); a rule they wrote is one they are more likely to use.

### 9. Records
**Asks:** Are study files in the course folder, findable and current?
**Evidence:** list `<COURSE>/Claude/`. Check that what was made this session is saved there (not only in the chat or a temporary folder), that index and progress files mention it, that dates on the plan and logs are recent, and that there aren't several competing versions of the same file.
**Fix when:** work exists only in the conversation; a progress file says a lecture is unfinished that the session finished (or the reverse); mistake logs are scattered under different names with no index; two files claim to be the current plan.
**Remedy:** save, update the index and progress file, and name the one current version. Never delete or merge the student's files without asking; list what you would tidy and let them decide.

---

## Additions

These were not in the student's original list. Each is separate so it can be removed: if the student says to drop one, record it under "Removed checks" at the top of `LEARNER_RECORD.md` and skip it from then on.

### 10. Calibration
**Asks:** Does the student's confidence match their results?
**Evidence:** places where the student said they understood, or were sure, and then got it wrong; topics they call "fine" that have no closed-book attempt behind them.
**Fix when:** confidence rests on having followed an explanation rather than on having solved something unaided (§7).
**Remedy:** ask for a confidence call before revealing answers; treat "sure but wrong" as the first thing to revisit (§9).

### 11. Exam conditions
**Asks:** Has the student practised in the form the exam takes?
**Evidence:** the exam's format from the syllabus (length, handwritten or not, allowed aids, calculator); whether any practice was timed, closed-book and done with only the allowed aids.
**Fix when:** the exam is close and all practice has been open-notes, untimed, with Claude available for hints.
**Remedy:** at least one full past paper under real conditions, early enough to act on the result (§1, §10). This is what the held-back paper is for (check 5); if every past paper has already been used for practice, say that the mock will overstate readiness.

### 12. Attempt before answer
**Asks:** Is Claude handing over solutions the student should be producing?
**Evidence:** times Claude gave a full solution before the student tried, or completed a step the student was partway through.
**Fix when:** this is the pattern rather than the exception. This is the best-evidenced risk of studying with an AI: students who could simply ask for answers did better in practice and worse on the exam (§11).
**Remedy:** attempt first, then a hint, then the next step only, then the full solution. If no problems were set at all, that is check 3's finding; rate this one n/a.

### 13. Claude's accuracy
**Asks:** Is what Claude taught correct and consistent with the course?
**Evidence:** recompute one numerical answer from the session; compare one explanation with the slide it came from; check one solved problem against the professor's posted solution if there is one.
**Fix when:** any of the three fails. One wrong fact taught confidently can cost more marks than everything else in the audit. With no course material to compare against, check what you can from first principles, say that is all you did, and rate Can't assess.
**Remedy:** correct it in the open, say what was wrong, and add it to the learner record so it gets re-tested.

### 14. Spacing against the exam date
**Asks:** Will the material come back often enough, and is there time left to do it?
**Evidence:** exam date, days left, topics untouched, and when each studied topic was last retrieved.
**Fix when:** topics studied more than a few days ago have not been retrieved since; the plan leaves no return visits; the remaining days can't cover the untouched high-marks topics (§2).
**Remedy:** open each session with a few mixed questions from earlier topics; cut low-marks topics from the plan rather than cramming everything. Scale the gap between returns to the time left: about every day or two when the exam is within a week or two, about weekly when it is a month or more away (§2). For a cumulative final, material from earlier exams has to keep coming back all term, not only in the last week.

### 15. Follow-through
**Asks:** Did the last audit's fixes happen?
**Evidence:** the previous entry in `AUDIT_LOG.md` against this session.
**Fix when:** the same finding appears in two audits in a row. Say so, and say it is a repeat. On a first audit, rate n/a.
**Remedy:** make the fix the first action of the next session rather than a recommendation.

### 16. Answer format
**Asks:** Are answers being written the way this course gives marks, and is practice marked that way?
**Evidence:** `<COURSE>/Claude/ANSWER_FORMAT.md` (building-study-packs builds it from graded work, marking schemes, posted solutions and the textbook's procedure); mistake-log entries with cause Format or Method; "Lost on presentation" and "Not the course's method" marks on graded exams; whether Claude's own worked examples and keys follow the course's layout; whether the student's practice answers were marked on format or only on the final number.
**Fix when:** a graded exam or mock lost marks on presentation or on using a method the course didn't ask for; or there is no answer format for a course whose exams show work; or Claude's examples model a different layout from the professor's solutions; or practice is marked right/wrong only; or the course's marking model (where its marks sit, follow-through, what an unfinished answer earns) has not been worked out from its marked solutions, so the student can't write for points; or timed practice never includes the exam-day rules (no blank long questions, setup lines first, time by marks).
**Remedy:** build or update `ANSWER_FORMAT.md` (a building-study-packs job; the auditor may add a "marks lost on format" row); for the next few problems, the student lays the answer out from the template and self-marks the format lines separately; Claude marks the student's work the way the professor would, with format marks shown. Format losses are the cheapest marks to win back, so when they are a large share of lost marks this check outranks checks that need new learning.

### 17. Weak-step targeting
**Asks:** When the student keeps failing one step of a method, is that step found and practised on its own?
**Evidence:** read the mistake logs and the learner record's struggle areas across topics and group the entries by the *step* that failed (`method-selection.md` > "Diagnose the step"), not by topic. Look for a step that appears three or more times while the rest of those problems went right. Then check what happened next: a step drill or setup-only drill, or just more full problems and more explanation?
**Fix when:** a step has failed three or more times and practice is still whole problems or re-explanation; the learner record lists the topics but not the step; the student says what they struggle with ("I'm fine with the integration, it's the bounds"; "I can't tell how to set it up") and the method didn't change; worked examples always begin from a written-out setup when setup is the weak step.
**Remedy:** name the step in the learner record (struggle areas, Step column); next session opens with a step drill on it (8–12 items, only that step, checked at once), then one full problem the same day; for setup, setup-only drills and examples faded from the front. Ask building-study-packs for a step trainer if one would save time. Drop it from the drill list once the step is right in full problems on two separate days.

### 18. Coordinator alertness
**Asks:** Did the coordinator actually run, or did the session just follow the student?
**Evidence:** the dates of study work (session notes, handoffs, mistake-log entries, ledgers, files built) against the dates of coordinator lines in `AUDIT_LOG.md`; the learner record's "Updated" date against the newest of those files; places in the session where a pulse should have fired (a repeated step, a run of right answers, a stuck small topic) and whether a note followed.
**Fix when:** study days with no coordinator line; a learner record older than the newest work in the folder; a pattern visible in the logs (repeated step, topic already secure, low-marks sink) that no note named; notes that only ever agree with the student's choice.
**Remedy:** merge the newer files into the learner record now; restart the pulse (SKILL.md > "The pulse"); if sessions happen in other chats or apps, offer the standing coordinator instruction for that project (`records.md`) and ask the student to bring the notes back to the course folder at the end of each session. Rate this check against yourself first: most lapses are the coordinator's, not the student's.

---

## Analogies and links to earlier material

Not rated; suggested where useful, inside the top fixes or the next-session plan.

- **Analogy:** worth offering when a concept has been explained twice without landing, or is abstract with no picture. Use one whose *structure* matches (the same relationships between the parts), state where it breaks down, and follow it with a problem. Comparing two worked cases side by side tends to work better than one analogy told alone (§12).
- **Links back:** when a topic reuses an idea from an earlier lecture or an earlier course, say so by name ("this is the energy balance from SAMPLE 100 with one extra term"). `LEARNER_PROFILE.md` (in the folder above the term folders) lists what the student has taken, how solid each course is and their interests; without it, use the syllabus prerequisites and their other course folders. Have the student recall the old idea first; don't assume a prerequisite was mastered. Note in the audit when an obvious link was missed (a topic taught from scratch that the profile shows they already know) and when a link was forced (a loose match, or an interest used as decoration).
