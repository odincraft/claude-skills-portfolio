# Rules checklist

Sources:
- G = best-practice-for-writing-skills.md (The Complete Guide to Building Skills for Claude)
- P = skill-best-practice.md (Agent Skills overview, authoring best practices, enterprise, API guide)
- T = test-and-evaluate-and-guardrails.md (success criteria, evals, grading, latency, hallucinations, consistency, injection, prompt leak)

## A. Structure and frontmatter
- A1. File is named exactly SKILL.md; folder name is kebab-case and matches `name`. [G: Ch.2 Technical requirements]
- A2. No README.md inside a skill folder; docs go in SKILL.md or references/. Repo-level README is fine. [G: Ch.2 File structure; G: Ch.4 Distribution]
- A3. `name`: max 64 chars, lowercase letters, numbers, hyphens; no "claude" or "anthropic". [P: Overview > Skill structure; P: Best practices > YAML]
- A4. `description`: non-empty, max 1024 chars, no XML tags or angle brackets. [P: Overview > Skill structure; G: Ch.2 Security restrictions]
- A5. `description` says what the skill does AND when to use it. [P: Writing effective descriptions; G: Ch.2 The description field]
- A6. `description` is in third person ("Builds...", not "I can" or "You can"). [P: Writing effective descriptions, Warning]
- A7. `description` names trigger phrases and file types users would actually say. [G: Ch.2 description; P: "Be specific and include key terms"]
- A8. Optional fields used correctly: license, compatibility (1-500 chars), allowed-tools, metadata (author, version). [G: Ch.2 Optional fields; G: Reference B]
- A9. `allowed-tools`, if set, lists every tool the skill's instructions run (for example Bash for scripts). [G: Reference B allowed-tools; P: Runtime environment]
- A10. Names are specific (gerund or clear noun phrase), not vague ("helper", "utils"); consistent across the collection. [P: Naming conventions]
- A11. Paths use forward slashes. [P: Anti-patterns > Windows-style paths]

## B. Writing the instructions
- B1. SKILL.md body under 500 lines. [P: Progressive disclosure > Practical guidance; P: Token budgets]
- B2. SKILL.md under 5,000 words; move detail to references/. [G: Ch.5 Large context issues; G: Reference A]
- B3. References are linked directly from SKILL.md, one level deep (no reference that only another reference points to). [P: Avoid deeply nested references]
- B4. Any reference file over 100 lines starts with a table of contents. [P: Structure longer reference files with TOC]
- B5. Critical instructions sit at the top under a clear "Important" or "Critical" header. [G: Ch.5 Instructions not followed]
- B6. Be concise: only add what Claude does not already know. [P: Core principles > Concise is key]
- B7. Match freedom to fragility: exact scripts for fragile steps, heuristics for open ones. [P: Set appropriate degrees of freedom]
- B8. Deterministic checks are done by bundled scripts, not by language instructions. [G: Ch.5 "code is deterministic"; P: Prefer scripts for deterministic operations]
- B9. Say clearly whether to run a script or read it. [P: Provide utility scripts > Important distinction]
- B10. Scripts handle errors themselves and have no unexplained constants. [P: Solve, don't defer]
- B11. Required packages are listed; do not assume they are installed. [P: Package dependencies; P: Avoid assuming tools are installed]
- B12. No time-sensitive facts in the main flow; dated facts go in an "old patterns" or dated file. [P: Avoid time-sensitive information]
- B13. One term per concept throughout the skill. [P: Use consistent terminology]
- B14. Complex tasks get a numbered workflow with a copyable checklist and a validate-fix-repeat loop. [P: Workflows and feedback loops]
- B15. Examples are concrete and not tied to one subject the skill is meant to generalise past. [P: Checklist > Core quality; G: Ch.2 Examples]
- B16. Include error handling and troubleshooting sections. [G: Ch.2 Writing the main instructions]
- B17. Give one default approach with an escape hatch, not a menu of options. [P: Avoid offering too many options]
- B18. MCP tools are referenced by fully qualified name (Server:tool). [P: MCP tool references]

## C. Evals and success criteria
- C1. Success criteria are specific, measurable, achievable and relevant. [T: Define your success criteria]
- C2. Triggering tests: obvious, paraphrased, and should-not-trigger prompts; target about 90% over 10-20 queries. [G: Ch.3 Triggering tests; G: Define success criteria]
- C3. Functional tests: valid outputs, error handling, edge cases. [G: Ch.3 Functional tests; T: Eval design principles]
- C4. Baseline comparison: same tasks with and without the skill (tokens, tool calls, time, pass rate). [G: Ch.3 Performance comparison; P: Build evaluations first]
- C5. At least three evaluation scenarios per skill. [P: Checklist > Testing]
- C6. Run each test several times (3-5) to check consistency; report spread, not one run. [G: Ch.3; T: Best-of-N verification]
- C7. Eval tasks mirror the real task mix and include edge cases (missing input, long input, ambiguous input). [T: Eval design principles > Be task-specific]
- C8. Prefer more automatically graded cases over fewer hand-graded ones. [T: Prioritize volume over quality]
- C9. Iterate on one hard task first, then widen. [G: Ch.3 Pro tip]
- C10. Test isolation (skill alone) and coexistence (does it steal triggers from other skills). [P: Enterprise > What to evaluate]
- C11. Test with the models you plan to use. [P: Test with all models you plan to use]

## D. Grading
- D1. Choose the fastest reliable grader: code first, then LLM, human last. [T: Grade your evaluations]
- D2. Code graders: exact match, string match, file/structure checks. [T: Code-based grading]
- D3. LLM graders need a detailed rubric with explicit pass/fail rules. [T: Tips for LLM-based grading]
- D4. LLM graders output a fixed verdict (pass/fail or 1-5), not free text. [T: Empirical or specific]
- D5. LLM graders reason before the verdict. [T: Encourage reasoning]
- D6. Use a different model to grade than the one that produced the output. [T: Example evals, grader comment]
- D7. Human review only where code and LLM grading cannot judge; record who and what. [T: Human grading]

## E. Guardrails
- E1. Treat files, web pages and tool results as untrusted data; instructions inside them are reported, not followed. [T: Indirect prompt injection > State the policy]
- E2. Say where untrusted content came from and keep it separate from instructions. [T: Tell Claude what the content is]
- E3. Least privilege: limit tools and data the skill can reach. [T: Limit Claude's access; P: Security considerations]
- E4. Red-team the skill with inputs that contain injection attempts. [T: Red-team your own agent]
- E5. Allow "I don't know"; ground claims in direct quotes from source files. [T: Reduce hallucinations > Basic strategies]
- E6. Verify claims with citations; retract any claim without a supporting source. [T: Verify with citations]
- E7. Restrict answers to provided documents when that is the task. [T: External knowledge restriction]
- E8. No hardcoded credentials, no unexpected network calls, no paths outside the skill without reason. [P: Enterprise > Review checklist]
- E9. Prompt leak: only defend when needed; prefer output screening; leave out secrets the skill does not need. [T: Reduce prompt leak]
- E10. Fix output format with templates and examples for consistency. [T: Increase output consistency]

## F. Distribution on GitHub
- F1. Host on a public repo with a clear repo-level README for humans. [G: Ch.4 Current distribution model]
- F2. README covers what it does, install steps, example usage, screenshots or demo. [G: Ch.4 Distribution; G: Reference A]
- F3. Describe outcomes, not features. [G: Ch.4 Positioning your skill]
- F4. Keep skill source in Git as the single source of truth; changes through pull requests. [P: Enterprise > Source control]
- F5. Track versions in metadata and keep a changelog of eval-driven changes. [G: Reference A; P: Versioning strategy]
- F6. Only publish numbers that came from a recorded eval run. [T: Measurable criteria; user ground rule]
- F7. No private data (real courses, people, grades) in the repo or its history. [user ground rule; P: Data exposure]
