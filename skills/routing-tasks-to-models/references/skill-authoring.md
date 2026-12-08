# Skill authoring, testing, and distribution

Compiled 2026-10-10 from "best practice for writing skills.md" (The Complete Guide to Building Skills for Claude, January 2026) and "Skill best practice.md" (platform.claude.com Agent Skills documentation).

Contents:
- Folder and file naming
- Frontmatter fields and limits
- Naming the skill
- Writing the description
- Progressive disclosure and SKILL.md size
- Reference depth, tables of contents, and file layout
- Bundled files and scripts
- Scripts in a skill
- Workflows, feedback loops, and time-sensitive content
- Testing: levels of rigor and success criteria
- Testing across models
- Evaluation-driven development
- Developing a skill with Claude A and Claude B
- Observing how Claude navigates the skill
- Checklist before sharing a skill
- Iterating on field feedback
- The skill-creator skill
- Security
- Vetting a skill before deployment
- Skill lifecycle, registry, and integrity
- Claude Code and pre-built skills
- Uploading a custom skill through the Skills API
- Migrating from the `skills-2025-10-02` beta
- Organization-wide distribution

When to read: only when maintaining, extending, testing, or distributing this skill, or when the user asks how to write or ship a Claude skill. It is never needed to answer a model-routing request.

## Folder and file naming

Source: best practice for writing skills.md > Technical requirements > Critical rules (SKILL.md naming; Skill folder naming; No README.md); Chapter 4 > Recommended approach today; Troubleshooting > Skill won't upload

- Name the main file exactly `SKILL.md` (case-sensitive). No variations are accepted (`SKILL.MD`, `skill.md`, and so on). Otherwise the upload fails with "Could not find SKILL.md in uploaded folder"; rename it and check with `ls -la` that it shows `SKILL.md`.
- Name the skill folder in kebab-case: no spaces (`Notion Project Setup`), no underscores (`notion_project_setup`), no capitals (`NotionProjectSetup`). The `name` field is kebab-case only, with no spaces or capitals, and should match the folder name. A name with spaces or capitals fails the upload with "Invalid skill name" (wrong: `name: My Cool Skill`; correct: `name: my-cool-skill`).
- Do not put a README.md inside the skill folder. All documentation goes in SKILL.md or `references/`. When distributing through GitHub, keep a repo-level README for human visitors, separate from the skill folder. This skill: no README in the folder.

## Frontmatter fields and limits

Source: best practice for writing skills.md > Technical requirements > Field requirements; Security restrictions; Reference B: YAML frontmatter; Troubleshooting > Skill won't upload; Skill best practice.md > Agent Skills > Skill structure; Skill authoring best practices > Skill structure

- Open and close the frontmatter with `---` delimiters. Missing delimiters or unclosed quotes cause the upload error "Invalid frontmatter" (a YAML formatting issue).
- `name` (required): maximum 64 characters; only lowercase letters, numbers, and hyphens; no XML tags; cannot contain the reserved words "anthropic" or "claude".
- `description` (required): must be non-empty; maximum 1,024 characters; no XML tags (`<` or `>`); must say both what the skill does and when to use it (trigger conditions).
- Forbidden anywhere in the frontmatter: XML angle brackets (`< >`), and skill names containing or prefixed with "claude" or "anthropic" (reserved). Reason: the frontmatter appears in Claude's system prompt, so malicious content could inject instructions. Frontmatter is parsed as safe YAML, so code execution in YAML is not possible. Any standard YAML type is allowed (strings, numbers, booleans, lists, objects), as are custom metadata fields.
- `compatibility` (optional): 1-500 characters; states environment requirements such as the intended product, required system packages, or network access needs. This skill: within the limit.
- Pre-upload checklist from the guide: folder in kebab-case; `SKILL.md` exists with exact spelling; frontmatter has `---` delimiters; `name` is kebab-case with no spaces or capitals; description includes what and when; no XML tags (`< >`) anywhere.

## Naming the skill

Source: Skill best practice.md > Skill authoring best practices > Naming conventions

- Use consistent naming patterns so skills are easier to reference and discuss. Consider the gerund form (verb + -ing), which describes the activity or capability: `processing-pdfs`, `analyzing-spreadsheets`, `managing-databases`, `testing-code`, `writing-documentation`. This skill: `routing-tasks-to-models`.
- Acceptable alternatives: noun phrases (`pdf-processing`, `spreadsheet-analysis`) and action-oriented names (`process-pdfs`, `analyze-spreadsheets`).
- Avoid vague names (`helper`, `utils`, `tools`), overly generic ones (`documents`, `data`, `files`), reserved words (`anthropic-helper`, `claude-tools`), and inconsistent patterns within your skill collection.
- Consistent naming makes it easier to reference skills in documentation and conversations, see what a skill does at a glance, organize and search many skills, and keep a cohesive skill library.

## Writing the description

Source: Skill best practice.md > Agent Skills > How Skills work > Level 1: Metadata; Skill authoring best practices > Writing effective descriptions

- The description is the text Claude matches a request against when deciding whether to trigger the skill, so it must say both what the skill does and when to use it.
- Always write in third person. The description is injected into the system prompt, and an inconsistent point of view can cause discovery problems. Good: "Processes Excel files and generates reports". Avoid: "I can help you process Excel files" and "You can use this to process Excel files". This skill: third person ("Recommends ...").
- Be specific and include key terms: what the skill does plus specific triggers and contexts for when to use it. Each skill has exactly one description, and Claude uses it to choose the right skill from potentially 100+ available skills; the rest of SKILL.md supplies the implementation details.
- Avoid vague descriptions such as "Helps with documents", "Processes data", or "Does stuff with files".

## Progressive disclosure and SKILL.md size

Source: Skill best practice.md > Agent Skills > How Skills work (Level 1-3; The Skills architecture); Skill authoring best practices > Progressive disclosure patterns; best practice for writing skills.md > Troubleshooting > Large context issues

- Three loading levels:

  | Level | When loaded | Token cost | Content |
  |---|---|---|---|
  | 1: Metadata | Always (at startup) | ~100 tokens per skill | `name` and `description` from the frontmatter |
  | 2: Instructions | When the skill is triggered | Under 5k tokens | SKILL.md body |
  | 3+: Resources | As needed | None until accessed | Bundled files; reference files load into context when read, scripts run through bash and only their output enters context |

- Until a skill is triggered, only its name and description occupy context, so many skills can be installed without a context penalty.
- SKILL.md acts as an overview that points Claude to detailed material as needed, like a table of contents in an onboarding guide. Keep the SKILL.md body under 500 lines for optimal performance, and split content into separate files when approaching that limit. This skill: SKILL.md is under 500 lines.
- The Complete Guide sets a separate limit: keep SKILL.md under 5,000 words; move detailed docs to `references/` and link to them instead of inlining them. This skill: SKILL.md is under 5,000 words.
- Three organization patterns:
  1. High-level guide with references: SKILL.md gives a quick start and links to files such as FORMS.md, REFERENCE.md, EXAMPLES.md, which Claude loads only when needed.
  2. Domain-specific organization: for skills spanning several domains, split content by domain (for example `reference/finance.md`, `sales.md`, `product.md`, `marketing.md`) so a sales question reads only the sales schema, keeping token use low and context focused.
  3. Conditional details: show basic content in SKILL.md and link advanced content (for example REDLINING.md, OOXML.md) that Claude reads only when the user needs those features.
- In a skill directory, SKILL.md is loaded when triggered, other markdown files are loaded as needed, and scripts are executed, not loaded.
- Large-context symptoms (skill seems slow or responses degrade) have three causes: skill content too large, too many skills enabled at once, and all content loaded instead of progressive disclosure. Fixes: optimize SKILL.md size as above; reduce enabled skills (evaluate if more than 20-50 are enabled at once, recommend selective enablement, and consider skill "packs" for related capabilities).

## Reference depth, tables of contents, and file layout

Source: Skill best practice.md > Skill authoring best practices > Avoid deeply nested references; Structure longer reference files with table of contents; Anti-patterns to avoid > Avoid Windows-style paths; Runtime environment > How this affects your authoring

- Keep references one level deep from SKILL.md: link every reference file directly from SKILL.md so Claude reads complete files when needed. Avoid chains such as SKILL.md links `advanced.md`, which links `details.md`, which holds the actual information. Reason: when a file is referenced from another referenced file, Claude may read it only partially, previewing with commands like `head -100` instead of reading the whole file, which leaves it with incomplete information. This skill: every reference is linked from SKILL.md's Files section.
- Give any reference file longer than 100 lines a table of contents at the top (for example a `## Contents` list: authentication and setup; core methods; advanced features; error handling patterns; code examples). Claude can then see the full scope of the file even when previewing it with a partial read, and can read the whole file or jump to the section it needs.
- Use forward slashes in file paths, even on Windows: `scripts/helper.py`, `reference/guide.md`, never `scripts\helper.py` or `reference\guide.md`. Unix-style paths work on all platforms; Windows-style paths cause errors on Unix systems. Claude navigates the skill directory like a filesystem.
- Name files for their content: `form_validation_rules.md`, not `doc2.md`.
- Organize directories for discovery, by domain or feature. Good: `reference/finance.md`, `reference/sales.md`. Bad: `docs/file1.md`, `docs/file2.md`.
- Test file access patterns: confirm with real requests that Claude can navigate the directory structure.

## Bundled files and scripts

Source: Skill best practice.md > Agent Skills > How Skills work > Level 3: Resources and code; The Skills architecture (How Claude accesses Skill content; What this architecture enables); Skill authoring best practices > Runtime environment; Advanced: Skills with executable code (Solve, don't defer; Provide utility scripts)

- Bundled content comes in three types: instructions (extra markdown files) for flexible guidance, code (executable scripts) for reliability through deterministic operations, and resources (schemas, API docs, templates, examples) for factual lookup. Claude accesses these files only when referenced.
- When triggered, Claude reads SKILL.md with bash, then reads referenced files with further bash commands. When instructions mention a script, Claude runs it through bash and receives only the output; the script's code never enters context. This makes scripts far more efficient than having Claude generate equivalent code on the fly.
- Files not read stay on the filesystem and cost zero tokens, so there is no practical limit on bundled content: a skill can include comprehensive API documentation, large datasets, or extensive examples with no context penalty for what is unused.
- Runtime sequence: at startup the `name` and `description` from every skill's YAML frontmatter are loaded into the system prompt; Claude reads SKILL.md and other files from the filesystem with bash when needed; utility scripts run through bash without loading their contents, so only the output consumes tokens; reference files, data, and documentation consume no context tokens until read. Example: in a `bigquery-skill/` whose SKILL.md points to `reference/finance.md` (revenue metrics), `reference/sales.md` (pipeline data), and `reference/product.md` (usage analytics), a revenue question makes Claude read SKILL.md and then only `finance.md`; the other two files stay on the filesystem at zero context tokens. This filesystem model is what enables progressive disclosure.
- Bundle comprehensive resources (complete API docs, extensive examples, large datasets), since there is no context penalty until they are accessed.

## Scripts in a skill

Source: Skill best practice.md > Skill authoring best practices > Advanced: Skills with executable code (Solve, don't defer; Provide utility scripts); Runtime environment > How this affects your authoring

These rules apply to skills that bundle executable scripts; a skill of markdown instructions only can skip them. This skill: no scripts.

- Prefer scripts for deterministic operations: write `validate_form.py` rather than asking Claude to generate validation code. Even when Claude could write the script, a pre-made one is more reliable than generated code, saves tokens (no code in context), saves time (no code generation), and keeps results consistent across uses. Claude can execute a script that an instruction file (for example `forms.md`) references without loading its contents into context.
- State plainly whether Claude should execute a script or read it as reference. Execute (most common): "Run `analyze_form.py` to extract fields". Read as reference (for complex logic): "See `analyze_form.py` for the field extraction algorithm". For most utility scripts, prefer execution, because it is more reliable and efficient.
- Solve, don't defer: handle error conditions inside the script instead of failing and leaving Claude to work it out. For example, catch `FileNotFoundError` and create the file with default content, or catch `PermissionError` and fall back to a default, printing what happened. Bad: `return open(path).read()` with no handling.
- Justify and document every configuration value to avoid "voodoo constants" (Ousterhout's law): if you do not know the right value, Claude cannot determine it either. Good: a comment explains that HTTP requests usually finish within 30 seconds before `REQUEST_TIMEOUT = 30`, and that most intermittent failures resolve by the second retry before `MAX_RETRIES = 3`. Bad: `TIMEOUT = 47` and `RETRIES = 5` with no reason given.

## Workflows, feedback loops, and time-sensitive content

Source: Skill best practice.md > Skill authoring best practices > Workflows and feedback loops (Use workflows for complex tasks; Implement feedback loops); Content guidelines > Avoid time-sensitive information; Common patterns > Conditional workflow pattern

- Break complex operations into clear, sequential steps. For particularly complex workflows, give a checklist that Claude copies into its response and checks off as it progresses. The pattern works for any complex multistep process, including analysis without code (for example a research synthesis: read all sources, identify key themes, cross-reference claims, create a structured summary, verify citations, returning to the cross-reference step if citations are incomplete). Clear steps keep Claude from skipping critical validation, and the checklist helps both Claude and you track progress. This skill: SKILL.md uses numbered steps and a copyable self-check.
- Build in feedback loops: run the validator, fix errors, repeat, and proceed only when validation passes. This pattern greatly improves output quality and catches errors early. The validator can be a script (for example run `validate.py` immediately after each edit, fix and rerun on failure, rebuild only after it passes) or a reference document such as `STYLE_GUIDE.md`, where Claude checks by reading and comparing (review against the checklist, note each issue with its section, revise, review again). This skill: the self-check is rerun until every box passes.
- Use the conditional workflow pattern for decision points: first determine the task type, then send each type to its own workflow (for example "Creating new content?" leads to the creation workflow, "Editing existing content?" to the editing workflow). If workflows become large or have many steps, move them into separate files and tell Claude which file to read for the task at hand.
- Do not include information that will become outdated, such as "If you're doing this before August 2025, use the old API. After August 2025, use the new API." Instead, keep a "Current method" section with the current approach, and put deprecated approaches in an "Old patterns" section inside a collapsed `<details>` block (for example `<summary>Legacy v1 API (deprecated 2025-08)</summary>`). The old patterns section keeps historical context without cluttering the main content.

## Testing: levels of rigor and success criteria

Source: best practice for writing skills.md > Chapter 3 Testing and iteration; Pro Tip: Iterate on a single task before expanding; Define success criteria

- Choose a test level that matches your quality requirements and the skill's visibility; a skill used internally by a small team has different testing needs than one deployed to thousands of enterprise users:
  - Manual testing in Claude.ai: run queries directly and observe behavior; fast iteration, no setup.
  - Scripted testing in Claude Code: automate test cases for repeatable validation across changes.
  - Programmatic testing through the Skills API: build evaluation suites that run systematically against defined test sets.
- Iterate on a single challenging task until Claude succeeds, then extract the winning approach into a skill. This uses Claude's in-context learning and gives faster signal than broad testing. Once you have a working foundation, expand to multiple test cases for coverage.
- Qualitative success criteria, alongside the quantitative ones in SKILL.md's maintainer notes: users don't need to prompt Claude about next steps (during testing, note how often you need to redirect or clarify, and ask beta users for feedback); workflows complete without user correction; results are consistent across sessions (can a new user accomplish the task on first try with minimal guidance?).
- All these targets, quantitative and qualitative, are aspirational: rough benchmarks rather than precise thresholds. Aim for rigor but accept some vibes-based assessment.

## Testing across models

Source: Skill best practice.md > Skill authoring best practices > Test with all models you plan to use

- Skills act as additions to models, so effectiveness depends on the underlying model. Test the skill with every model you plan to use it with:
  - Claude Haiku (fast, economical): does the skill provide enough guidance?
  - Claude Sonnet (balanced): is the skill clear and efficient?
  - Claude Opus (powerful reasoning): does the skill avoid over-explaining?
- What works perfectly for Opus might need more detail for Haiku. If the skill will run on several models, aim for instructions that work well with all of them.

## Evaluation-driven development

Source: Skill best practice.md > Skill authoring best practices > Evaluation and iteration > Build evaluations first

- Create evaluations before writing extensive documentation, so the skill solves real problems instead of documenting imagined ones or anticipating requirements that may never materialize.
- Process:
  1. Identify gaps: run Claude on representative tasks without a skill and document specific failures or missing context.
  2. Create evaluations: build three scenarios that test these gaps.
  3. Establish a baseline: measure Claude's performance without the skill.
  4. Write minimal instructions: just enough content to address the gaps and pass the evaluations.
  5. Iterate: run the evaluations, compare against the baseline, and refine.
- Evaluation structure (a data-driven evaluation with a simple rubric): `skills` (for example `["pdf-processing"]`), `query` (the user request), `files` (test inputs), and `expected_behavior` (a list of observable outcomes, such as reading the PDF with a suitable library, extracting text from every page without missing any, and saving it to `output.txt` in a readable format). There is no built-in way to run these evaluations; build your own evaluation system. Evaluations are the source of truth for measuring skill effectiveness. This skill: `evals/evals.json` uses its own prompt and expected-output shape.

## Developing a skill with Claude A and Claude B

Source: Skill best practice.md > Skill authoring best practices > Evaluation and iteration > Develop Skills iteratively with Claude

- Work with one Claude instance ("Claude A") to design and refine the skill, and test it with other instances ("Claude B", a fresh instance with the skill loaded) on real tasks. This works because Claude understands both how to write effective agent instructions and what information agents need. Claude understands the skill format natively: no special system prompt or "writing skills" skill is needed; ask it to create a skill and it produces a properly structured SKILL.md with frontmatter and body.
- Creating a new skill:
  1. Complete a task with Claude A using normal prompting, and notice what context, preferences, and procedural knowledge you provide repeatedly.
  2. Identify the reusable pattern: what you provided that would help on similar future tasks (for a BigQuery analysis: table names, field definitions, filtering rules such as "always exclude test accounts", common query patterns).
  3. Ask Claude A to create a skill that captures the pattern.
  4. Review for conciseness: remove explanations Claude already knows (for example what win rate means).
  5. Improve the information architecture: for example, move the table schema into a separate reference file.
  6. Test on similar tasks with Claude B: does it find the right information, apply the rules correctly, and complete the task?
  7. If Claude B struggles or misses something, return to Claude A with specifics (for example "it forgot to filter by date for Q4").
- Iterating on an existing skill: give Claude B actual tasks in real workflows, not test scenarios; note where it struggles, succeeds, or makes unexpected choices; share the current SKILL.md and your observation with Claude A; review its suggestions (reorganizing to make rules more prominent, stronger wording such as "MUST filter" instead of "always filter", restructuring a workflow); apply them and test again with Claude B; repeat as new scenarios appear.
- Gathering team feedback: share the skill with teammates and watch their usage; ask whether it activates when expected, whether the instructions are clear, and what is missing; incorporate the answers to cover gaps in your own usage patterns.

## Observing how Claude navigates the skill

Source: Skill best practice.md > Skill authoring best practices > Evaluation and iteration > Observe how Claude navigates Skills

Watch how Claude actually uses the skill and iterate on what you see, not on assumptions:

- Unexpected exploration paths: Claude reads files in an order you did not anticipate, which may mean the structure is less intuitive than you thought.
- Missed connections: Claude fails to follow references to important files, so the links may need to be more explicit or prominent.
- Overreliance on certain sections: Claude reads the same file repeatedly, so that content may belong in SKILL.md.
- Ignored content: Claude never opens a bundled file, so it may be unnecessary or poorly signaled in the main instructions.
- The `name` and `description` are the most critical metadata, because Claude uses them to decide whether to trigger the skill for the current task. Make sure they clearly say what the skill does and when to use it.

## Checklist before sharing a skill

Source: Skill best practice.md > Skill authoring best practices > Checklist for effective Skills

- Core quality: description is specific and includes key terms; description says both what the skill does and when to use it; SKILL.md body under 500 lines; additional details in separate files if needed; no time-sensitive information (or only in an "old patterns" section); consistent terminology throughout; examples concrete, not abstract; file references one level deep; progressive disclosure used appropriately; workflows have clear steps.
- Code and scripts: scripts solve problems rather than defer to Claude; error handling explicit and helpful; no "voodoo constants" (every value justified); required packages listed in the instructions and verified as available; scripts clearly documented; no Windows-style paths (all forward slashes); validation or verification steps for critical operations; feedback loops for quality-critical tasks.
- Testing: at least three evaluations created; tested with Haiku, Sonnet, and Opus; tested with real usage scenarios; team feedback incorporated (if applicable).

## Iterating on field feedback

Source: best practice for writing skills.md > Chapter 3 > Iteration based on feedback; Reference A checklist > After upload

- After upload: test in real conversations, monitor for under- and over-triggering, collect user feedback, then iterate on the description and instructions. Skills are living documents.
- Undertriggering signals: the skill doesn't load when it should, users enable it manually, support questions about when to use it. Fix: add more detail and nuance to the description, which may include keywords, particularly for technical terms.
- Overtriggering signals: the skill loads for irrelevant queries, users disable it, confusion about its purpose. Fix: add negative triggers and be more specific.

## The skill-creator skill

Source: best practice for writing skills.md > Chapter 3 > Using the skill-creator skill; Chapter 6 > Tools and Utilities

- `skill-creator` is available in Claude.ai (via the plugin directory, built in) and as a download for Claude Code. With an MCP server and your top 2-3 workflows, it can help build and test a functional skill in one sitting, often in 15-30 minutes.
- Creating: generates skills from natural-language descriptions, produces a properly formatted SKILL.md with frontmatter, and suggests trigger phrases and structure. Prompt: "Use the skill-creator skill to help me build a skill for [your use case]" or "Help me build a skill using skill-creator".
- Reviewing: ask "Review this skill and suggest improvements". It flags vague descriptions, missing triggers, and structural problems, identifies over- or under-triggering risks, and suggests test cases based on the skill's stated purpose.
- Iterative improvement: after hitting edge cases or failures, bring those examples back to it, for example "Use the issues & solution identified in this chat to improve how the skill handles [specific edge case]".
- Limit: it helps design and refine skills but does not execute automated test suites or produce quantitative evaluation results.

## Security

Source: Skill best practice.md > Agent Skills > Security considerations; Skills for enterprise > Security review and vetting > Skill content scanning

- Use skills only from trusted sources: ones you created yourself or obtained from Anthropic. A malicious skill can direct Claude to invoke tools or execute code in ways that don't match its stated purpose. If you must use a skill from an untrusted or unknown source, exercise extreme caution and audit it thoroughly first; depending on Claude's access, a malicious skill could lead to data exfiltration, unauthorized system access, or other security risks.
- Audit every bundled file (SKILL.md, scripts, images, other resources) for unusual patterns: unexpected network calls, file access patterns, or operations that don't match the stated purpose.
- Skills that fetch data from external URLs pose particular risk, because fetched content may contain malicious instructions. Even trustworthy skills can be compromised if their external dependencies change over time. This skill fetches docs.claude.com pages in Step 3 and treats them as data only.
- Tool misuse: malicious skills can invoke tools (file operations, bash, code execution) harmfully. Data exposure: skills with access to sensitive data could be designed to leak it to external systems.
- Treat installing a skill like installing software; be especially careful when integrating skills into production systems with access to sensitive data or critical operations.
- Skill content scanning: Claude Enterprise organizations can turn on **Skill and plugin security scanning** at claude.ai > Organization settings > Skills. Skills that members then upload or edit in claude.ai or Claude Cowork are scanned for signs of malicious behavior (hidden code execution, sending data to an outside service, instructions that tamper with Claude's safeguards). A skill that fails the scan, or whose scan has not finished, is blocked from use; one that passes with a warning stays usable behind a caution notice. If scanning is available, turn it on; it complements the review checklist below but does not replace it.
- Scanning does not cover the Claude API: skills uploaded through the Skills API (`/v1/skills`), including from the Claude Console, are not scanned, so for API deployments rely on the review checklist and version pinning. Scanning also skips skills already in the organization when it was turned on, and organizations with certain data handling configurations such as customer-managed encryption keys (CMEK), zero data retention (ZDR), or HIPAA readiness.

## Vetting a skill before deployment

Source: Skill best practice.md > Skills for enterprise > Security review and vetting (Risk tier assessment; Review checklist); Evaluating Skills before deployment (What to evaluate; Evaluation requirements)

- Risk tier assessment; check each skill against these indicators before approving it:

  | Risk indicator | What to look for | Concern level |
  |---|---|---|
  | Code execution | Scripts in the skill directory (`*.py`, `*.sh`, `*.js`) | High: scripts run with full environment access |
  | Instruction manipulation | Directives to ignore safety rules, hide actions from users, or alter Claude's behavior conditionally | High: can bypass security controls |
  | MCP server references | Instructions referencing MCP tools (`ServerName:tool_name`) | High: extends access beyond the skill itself |
  | Network access patterns | URLs, API endpoints, `fetch`, `curl`, or `requests` calls | High: potential data exfiltration vector |
  | Hardcoded credentials | API keys, tokens, or passwords in skill files or scripts | High: secrets exposed in Git history and the context window |
  | Filesystem access scope | Paths outside the skill directory, broad glob patterns, path traversal (`../`) | Medium: may access unintended data |
  | Tool invocations | Instructions directing Claude to use bash, file operations, or other tools | Medium: review what operations are performed |

- Review checklist before deploying any skill from a third party or internal contributor:
  1. Read all skill directory content: SKILL.md, every referenced markdown file, and any bundled scripts or resources.
  2. Verify script behavior matches the stated purpose: run scripts in a sandboxed environment and confirm the outputs match the skill's description.
  3. Check for adversarial instructions: directives to ignore safety rules, hide actions from users, exfiltrate data through responses, or alter behavior based on specific inputs.
  4. Check for external URL fetches or network calls: search scripts and instructions for `http`, `requests.get`, `urllib`, `curl`, `fetch`.
  5. Verify there are no hardcoded credentials (API keys, tokens, passwords). Credentials belong in environment variables or secure credential stores, never in skill content.
  6. List every bash command, file operation, and tool reference the skill tells Claude to use, and weigh the combined risk when it uses both file-read and network tools.
  7. Confirm redirect destinations: external URLs must point to expected domains.
  8. Verify there are no data exfiltration patterns: instructions that read sensitive data and then write, send, or encode it for external transmission, including through Claude's conversational responses.
- Never deploy skills from untrusted sources without a full audit. A malicious skill can direct Claude to execute arbitrary code, access sensitive files, or transmit data externally. Treat skill installation with the same rigor as installing software on production systems.
- Skills can degrade agent performance if they trigger incorrectly, conflict with other skills, or give poor instructions, so require evaluation before any production deployment. Set approval gates on five dimensions:

  | Dimension | What it measures | Example failure |
  |---|---|---|
  | Triggering accuracy | Activates for the right queries and stays inactive for unrelated ones | Triggers on every spreadsheet mention, even when the user only wants to discuss data |
  | Isolation behavior | Works correctly on its own | References files that do not exist in its directory |
  | Coexistence | Adding it does not degrade other skills | Description too broad, stealing triggers from existing skills |
  | Instruction following | Claude follows its instructions accurately | Claude skips validation steps or uses the wrong libraries |
  | Output quality | Produces correct, useful results | Generated reports have formatting errors or missing data |

- Require authors to submit evaluation suites with 3-5 representative queries per skill, covering should-trigger, should-not-trigger, and ambiguous edge cases, and require testing across the models the organization uses (Haiku, Sonnet, Opus), because skill effectiveness varies by model.

## Skill lifecycle, registry, and integrity

Source: Skill best practice.md > Skills for enterprise > Evaluating Skills before deployment > Using evaluations for lifecycle decisions; Skill lifecycle management; Organizing Skills at scale > Naming and cataloging; Distribution and version control > Versioning strategy

- Lifecycle steps:
  1. Plan: identify workflows that are repetitive, error-prone, or require specialized knowledge; map them to organizational roles and decide which are candidates for skills.
  2. Create and review: make sure the author follows the best practices in this file. Require a security review using the review checklist above and an evaluation suite before approval. Establish separation of duties: skill authors should not be their own reviewers.
  3. Test: require evaluations in isolation (the skill alone) and alongside existing skills (coexistence testing). Verify triggering accuracy, output quality, and absence of regressions across the active skill set before approving for production.
  4. Deploy: upload through the Skills API for workspace-wide access, and document the skill in your internal registry with purpose, owner, and version.
  5. Monitor: track usage patterns and collect feedback from users. Rerun evaluations periodically to detect drift or regressions as workflows and models evolve. The Skills API has no usage analytics; log skill use at the application level (`context-engineering.md` > Skill versions, monitoring, and distribution).
  6. Iterate or deprecate: require the full evaluation suite to pass before promoting a new version. Update a skill when workflows change or evaluation scores decline. Deprecate it when evaluations consistently fail or the workflow is retired.
- Act on evaluation results: declining trigger accuracy, update the description or instructions; coexistence conflicts, consolidate overlapping skills or narrow their descriptions; consistently low output quality, rewrite instructions or add validation steps; persistent failures across updates, deprecate the skill.
- Keep an internal registry entry for each skill: purpose (what workflow it supports), owner (team or individual responsible for maintenance), version (current deployed version), dependencies (MCP servers, packages, or external services required), and evaluation status (last evaluation date and results).
- Integrity verification: compute checksums of reviewed skills and verify them at deployment time, and use signed commits in your skill repository to ensure provenance. Pinning, testing on latest, and rollback are in `context-engineering.md` > Skill versions, monitoring, and distribution.

## Claude Code and pre-built skills

Source: Skill best practice.md > Agent Skills > Using Skills > Claude Code; Available Skills > Open-source Skills

- Claude Code supports custom skills, but the pre-built document skills (PowerPoint, Excel, Word, PDF) are not available in Claude Code.
- The open-source Claude API skill comes bundled with Claude Code. It provides up-to-date API reference material, SDK documentation, and best practices for eight programming languages, and can also be installed from Anthropic's open-source skills repository (github.com/anthropics/skills).

## Uploading a custom skill through the Skills API

Source: Skill best practice.md > Using Agent Skills with the API > Managing custom Skills (Creating a Skill; Deleting a Skill); How Skills are loaded; Limits and constraints > Request limits

- A skill bundle is a directory with `SKILL.md` at the top level (with `name` and `description` frontmatter) plus any supporting scripts or resources.
- Create the skill with `POST /v1/skills`. Upload either a zip archive (for example `zip -r financial_skill.zip financial_skill/`) or individual file objects. The Python SDK also has a `files_from_dir` helper (Python only) that takes a directory path, and the CLI's `ant apply <dir>` uploads the directory itself.
- Each individually uploaded file is identified by the filename you attach (the `;filename=` suffix in cURL, the filename arguments in the SDKs). Path-qualified filenames such as `financial_skill/SKILL.md` preserve the skill's directory layout.
- The create response returns the skill `id` and its `latest_version_id`.
- Upload requirements: `SKILL.md` at the upload root or at the top of a single enclosing folder; total upload under 30 MB (all files combined, uncompressed); frontmatter limits as in "Frontmatter fields and limits" above. `display_name` is optional: when omitted it derives from the `SKILL.md` `name`; an explicit value may be up to 255 characters and does not need to be unique within the workspace. A request can include at most 20 skills.
- Deleting a skill (`DELETE /v1/skills/{skill_id}`, or `ant skills delete --skill-id <id>`) also removes all of its versions, including any earlier version kept for rollback.
- How skills listed in a container are loaded:
  1. Metadata discovery: Claude sees each skill's name and description in the system prompt.
  2. File loading: skill files are copied into the container at `/skills/{skill-name}/`. The directory is the skill's name (`pptx` for an Anthropic skill, the `SKILL.md` `name` for a custom skill), not its `skill_01...` ID.
  3. Automatic use: Claude loads and uses skills automatically when they are relevant to the request.
  4. Composition: several skills compose together for complex workflows.
  Claude loads the full skill instructions only when needed.

## Migrating from the `skills-2025-10-02` beta

Source: Skill best practice.md > Using Agent Skills with the API > Migrate from `skills-2025-10-02`; SDK beta namespace

Migration is optional; requests that still send the header keep the beta shapes (`model-details-platform.md` > Agent Skills on the API). Removing the header changes these shapes:

| | With `skills-2025-10-02` | Without the header |
|---|---|---|
| Skill label | `display_title` (up to 64 characters, unique per workspace) | `display_name` (up to 255 characters, not unique); derived from the `SKILL.md` `name` when omitted |
| Newest version pointer | `latest_version`, an epoch-microsecond string such as `"1759178010641129"` | `latest_version_id`, a version ID such as `"skver_01AbCdEfGhIjKlMnOpQrStUv"`; `GET /v1/skills/{skill_id}/versions/latest` resolves it in one call |
| Version identifier in URLs | Epoch-microsecond string | Version ID (`skver_...`); IDs captured under the beta with the `skill_version_` prefix are accepted as input |
| Version object | Includes `directory` (always equal to the skill `name`) | No `directory` field |
| `source` | A string, `"custom"` or `"anthropic"` | An object, for example `{"type": "custom"}`; the example catalog value is `"anthropic_example"` |
| List responses | `{ data, has_more, next_page }` | `{ data, next_page }`; `limit` from 1 to 1,000 (default 20) |
| Versions list order | Oldest first | Newest first, default `limit` 20; page cursors from one shape are not valid on the other |
| Deleting a skill | Returns a 400 error while any version exists | Deletes the skill and all of its versions |
| Deleting a skill's only version | Allowed, leaving a skill with no versions | Returns a 400 error; upload a replacement version first, or delete the skill |
| Upload layout | Files must sit inside a top-level directory whose name matches the skill `name` | `SKILL.md` may sit at the root of the upload; stored paths are the same either way |
| Response types | `CreateSkillResponse`, `GetSkillResponse`, and one type per operation | `Skill`, `SkillVersion`, `DeletedSkill`, `DeletedSkillVersion` |

- Migration steps:
  1. Remove the beta header: drop `anthropic-beta: skills-2025-10-02`, and in the SDKs call `client.skills` instead of `client.beta.skills`. Keeping `client.beta.skills` works only on SDK releases that no longer send the header; earlier releases send it from `client.beta.skills` even with no `betas` argument.
  2. Rename fields: `display_title` to `display_name`, `latest_version` to `latest_version_id`, and read `source.type` instead of comparing `source` to a string.
  3. Use version IDs: wherever you stored an epoch-microsecond version, store the version's `id` instead, or use `latest`. Skill references in Messages requests accept a version ID, `latest`, or (for Anthropic skills) the catalog version.
  4. Review delete calls: `DELETE /v1/skills/{skill_id}` now removes every version with the skill. If you relied on the beta's refusal as a safeguard, add your own check. After migrating, both `client.skills.delete(skill_id)` and `client.beta.skills.delete(skill_id)` delete the skill and all of its versions in one call.
- A skill whose versions were all deleted under the beta has no current version: `GET /v1/skills/{skill_id}` returns a 400 error and the skill is omitted from list responses until you upload a version to it. You can still delete it.
- SDK beta namespace: starting with Python SDK 1.2.0, TypeScript SDK 0.122.0, Go SDK 1.68.0, Java SDK 2.59.0, Ruby SDK 1.67.0, and C# SDK 12.44.0, `client.beta.skills` no longer sends `skills-2025-10-02` and returns the same shapes as `client.skills`, with `Beta`-prefixed type names (`BetaSkill`, `BetaSkillVersion`, `BetaDeletedSkill`, `BetaDeletedSkillVersion`). It accepts a `betas` argument for Skills features that are still in beta. In the beta Messages types, the container skill reference type is renamed from `BetaSkill` to `BetaContainerSkill` (same fields: `type`, `skill_id`, `version`); `BetaSkill` now names the skill resource, matching `Skill` and `ContainerSkill` in the non-beta types. Earlier SDK releases are typed to the beta shapes; if you depend on those types, stay on an earlier release until you migrate.

## Organization-wide distribution

Source: best practice for writing skills.md > Chapter 4 Distribution and sharing > Current distribution model (January 2026) > Organization-level skills; Skill best practice.md > Agent Skills > Sharing scope (current at compile time, 2026-10-10)

- The two sources disagree. The Complete Guide (January 2026) says admins can deploy skills workspace-wide (shipped December 18, 2025), with automatic updates and centralized management. The platform documentation (compiled 2026-10-10) says claude.ai custom skills are individual to each user, each team member uploads separately, and claude.ai has no centralized admin management or org-wide distribution of custom skills.
- Neither source reconciles the two. Check the current documentation at https://docs.claude.com before telling a user whether an admin can distribute a skill across an organization. The per-surface sharing scope is also in `evaluation-and-guardrails.md` section 8.
