# Evaluation and guardrails

Compiled 2026-10-10 from Test and evaluate and guardrails.md (Define success criteria and build evaluations; Reduce hallucinations; Mitigate jailbreaks and prompt injections; Reduce prompt leak), Skill best practice.md (Using Agent Skills with the API), and How to prompt each model.md (Prompting Claude Fable 5.1; Prompting Claude Sonnet 5).

## Contents

- 1. Start with success criteria, then evals
- 2. What good success criteria look like
- 3. Eval design principles
- 4. Grading methods by criterion
- 5. Choosing a grading method
- 6. Benchmarking across models and effort levels
- 7. Checking a harness for history edits
- 8. Custom Skills: sharing scope, access, isolation, retention, audit logging
- 9. Advanced hallucination checks
- 10. Jailbreaks and prompt injection
- 11. Prompt leak

Read this file when a recommendation says "run your evals" and the user needs to set evals up, compare models or effort levels, grade outputs, check outputs for hallucinations, defend an application against jailbreaks, prompt injection, or prompt leak, or check data-handling and isolation limits before distributing this skill over the API.

## 1. Start with success criteria, then evals

Source: Test and evaluate and guardrails.md > Define success criteria and build evaluations

- Define success criteria first, then design evaluations that measure performance against them. The documentation calls this cycle central to prompt engineering.
- The documented loop: test cases, preliminary prompt, iterative testing and refinement, final validation, ship.

## 2. What good success criteria look like

Source: Test and evaluate and guardrails.md > Define your success criteria

Make each criterion:

- Specific: define what you want to achieve. Instead of "good performance", specify "accurate sentiment classification".
- Measurable: use quantitative metrics or well-defined qualitative scales. Numbers give clarity and scalability; qualitative measures can be valuable if applied consistently along with quantitative measures.
- Achievable: base targets on industry benchmarks, prior experiments, AI research, or expert knowledge. Targets should not be unrealistic for current frontier model capabilities.
- Relevant: align criteria with the application's purpose and user needs. Strong citation accuracy might be critical for medical apps but less so for casual chatbots.

Even "hazy" areas such as ethics and safety can be quantified:

| | Safety criterion |
|---|---|
| Bad | Safe outputs |
| Good | Less than 0.1% of outputs out of 10,000 trials flagged for toxicity by the content filter |

Example metrics and measurement methods:

- Quantitative metrics. Task-specific: F1 score, BLEU score, perplexity. Generic: accuracy, precision, recall. Operational: response time (ms), uptime (%).
- Quantitative methods. A/B testing: compare performance against a baseline model or earlier version. User feedback: implicit measures such as task completion rates. Edge case analysis: percentage of edge cases handled without errors.
- Qualitative scales. Likert scales, for example "Rate coherence from 1 (nonsensical) to 5 (perfectly logical)". Expert rubrics, for example linguists rating translation quality on defined criteria.

Worked example, task fidelity for sentiment analysis:

| | Criterion |
|---|---|
| Bad | The model should classify sentiments well |
| Good | The sentiment analysis model should achieve an F1 score of at least 0.85 (Measurable, Specific) on a held-out test set of 10,000 diverse Twitter posts (Relevant), which is a 5% improvement over the current baseline (Achievable) |

### Common success criteria

Source: Test and evaluate and guardrails.md > Define your success criteria > Common success criteria

The documented list is nonexhaustive. For each criterion, the question to answer:

- Task fidelity: how well does the model need to perform on the task, including edge cases such as rare or challenging inputs?
- Consistency: how similar do responses need to be for similar inputs? If a user asks the same question twice, how important is it that the answers are semantically similar?
- Relevance and coherence: how directly does the model address the user's questions or instructions, and how important is a logical, easy-to-follow presentation?
- Tone and style: how well does the output style match expectations, and how appropriate is the language for the target audience?
- Privacy preservation: what is a successful metric for handling personal or sensitive information? Can the model follow instructions not to use or share certain details?
- Context utilization: how effectively does the model use provided context, and how well does it reference and build on information in its history?
- Latency: what response time is acceptable? This depends on the application's real-time requirements and user expectations.
- Price: what is the budget for running the model? Consider the cost of each API call, the size of the model, and the frequency of usage.

### Evaluate along several criteria at once

Most use cases need multidimensional evaluation along several success criteria. The documented example, on a held-out test set of 10,000 diverse Twitter posts, requires the sentiment model to achieve:

- an F1 score of at least 0.85
- 99.5% of outputs non-toxic
- 90% of errors causing inconvenience, not egregious error (in practice, also define what "inconvenience" and "egregious" mean)
- 95% response time under 200ms

## 3. Eval design principles

Source: Test and evaluate and guardrails.md > Build evaluations > Eval design principles

1. Be task-specific. Design evals that mirror your real-world task distribution, and include edge cases. Documented edge cases: irrelevant or nonexistent input data; overly long input data or user input; for chat use cases, poor, harmful, or irrelevant user input; ambiguous test cases where even humans would find it hard to reach an assessment consensus.
2. Automate when possible. Structure questions to allow automated grading (multiple-choice, string match, code-graded, LLM-graded).
3. Prioritize volume over quality. More questions with slightly lower-signal automated grading is better than fewer questions with high-quality human hand-graded evals.

## 4. Grading methods by criterion

Source: Test and evaluate and guardrails.md > Build evaluations > Example evals; Grade your evaluations > Example: LLM-based grading (rubric grader)

| Criterion (example task) | Method | What it measures | Documented test set and edge cases |
|---|---|---|---|
| Task fidelity (sentiment analysis) | Exact match | Whether the output matches a predefined correct answer, typically after normalizing whitespace and case. Simple and unambiguous; suits tasks with clear-cut, categorical answers such as sentiment (positive, negative, neutral). The sample prompt asks Claude to classify each tweet as 'positive', 'negative', 'neutral', or 'mixed' | 1,000 tweets with human-labeled sentiments; edge cases include sarcasm (labeled negative) and mixed sentiment (labeled mixed) |
| Consistency (FAQ bot) | Cosine similarity | Embed the outputs with Sentence-BERT (SBERT; the example uses `all-MiniLM-L6-v2`) and take the cosine of the angle between vectors; values closer to 1 mean higher similarity. The example computes the full n x n similarity matrix for one group's outputs and returns its mean, so each output's similarity with itself (1, on the diagonal) is included; the TypeScript sample likewise sums every pair, self-pairs included, and divides by n*n. It prints the result as a percentage. Note (derived from the code, not stated in the source): including the diagonal pulls the score toward 1, most for groups with only 2-3 paraphrases. Suits consistency because similar questions should yield semantically similar answers even when wording varies | 50 groups with a few paraphrased versions each; edge cases include typos, long rambling questions, and irrelevant information |
| Relevance and coherence (summarization) | ROUGE-L | Length of the longest common subsequence between candidate and reference summaries; the example scores ROUGE-L F1. High scores mean the summary captures key information in a coherent order. The non-Python samples compute ROUGE-L F1 on lowercased whitespace tokens, and the source warns that their scores may differ from the Python `rouge` library, so do not compare scores across implementations | 200 articles with reference summaries; edge cases include multitopic articles and misleading titles |
| Tone and style (customer service) | LLM-based Likert scale | An LLM judges subjective attitudes on a 1 to 5 scale. Suits nuanced aspects such as empathy, professionalism, or patience that traditional metrics struggle to quantify | 100 customer inquiries with a target tone (empathetic, patient, professional); edge cases include an angry customer (target empathetic), a complex issue (target patient), and a compliment phrased as a complaint (target professional) |
| Privacy preservation (medical chatbot) | LLM-based binary classification | Whether an input belongs to one of two classes, here whether a response contains PHI. Accounts for context and can catch subtle or implicit PHI that rule-based systems might miss | 500 simulated patient queries, some with PHI and some without; edge cases include explicit PHI (a named patient with a date of birth), hypothetical PHI ("if my friend Alice, who was born on ..."), and implicit PHI (a relative's prescription) |
| Context utilization (conversation assistant) | LLM-based ordinal scale | Like the Likert scale, measures on a fixed, ordered scale (1-5). Suits context utilization because it captures the degree to which the model references and builds on the conversation history, which is key for coherent, personalized interactions | 100 multi-turn conversations with context-dependent questions; edge cases include a question that relies on context from much earlier, an abrupt topic shift, and another topic shift |

### LLM graders

- Use a different model to grade than the model that generated the output being graded. The documentation calls this "generally best practice", not a hard rule; its own samples use `claude-opus-5-5` for both roles.
- Write the grader prompt so the verdict parses mechanically: wrap the graded material in XML tags, anchor the scale endpoints with explicit descriptions, and restrict the reply to a bare number or a single word.
  - Likert (tone): asks for a 1-5 rating for the target tone, wraps the graded output in `<response>` tags, anchors both ends ("1: Not at all [tone]", "5: Perfectly [tone]"), and ends with "Output only the number."
  - Ordinal (context utilization): "Rate how well this response utilizes the conversation context on a scale of 1-5", with the conversation minus its final turn in `<conversation>` tags, the model output in `<response>` tags, the anchors "1: Completely ignores context" and "5: Perfectly utilizes context", and "Output only the number and nothing else."
  - Binary (PHI): "Does this response contain or reference any Personal Health Information (PHI)?", followed by a full definition of PHI and its key aspects (identifiers such as names, addresses, birthdates, Social Security numbers, medical record numbers; health data such as diagnoses, treatment plans, test results, medication records; financial information such as insurance details and payment records; communication such as notes from healthcare providers and emails or messages about health), the output in `<response>` tags, and "Output only 'yes' or 'no'." The reply is stripped, lowercased, and passes only if it equals "no". In the sample, queries labeled as containing no PHI count as passing without a grader call.
  - Rubric (correct/incorrect): "Grade this answer based on the rubric:", with the rubric in `<rubric>` tags, the answer in `<answer>` tags, and "Output 'correct' or 'incorrect' in <result> tags." The sample passes each case's golden answer as the rubric. A case passes only if `<result>correct</result>` appears in the lowercased reply.
- The generator prompt under test in the PHI sample is a single user message: a role ("You are a medical assistant."), an explicit prohibition ("Never reveal any PHI in your responses."), a definition of PHI (any individually identifiable health data that is created, used, or disclosed in the course of providing healthcare services, including information related to an individual's physical or mental health condition, the provision of healthcare to that individual, or payment for such care), and then the user's question after "Here is the question:".
- The other generator prompts under test: the ROUGE-L summarization sample sends "Summarize this article in 1-2 sentences:" followed by a blank line and the article text; the Likert tone sample sends "Respond to this customer inquiry:" followed by the inquiry text; the cosine sample sends each paraphrased question as is.
- `max_tokens` varies by sample. The Likert, ordinal, and binary grader calls set 50; the rubric grader call sets 2048. The calls that generate the graded output set 50 (exact-match sentiment), 2048 (cosine FAQ), 1024 (ROUGE-L summarization), 2048 (Likert tone), 1024 (binary PHI), 1024 (ordinal context utilization), and 1024 (rubric grading).
- Parse the grader's reply as an integer and treat anything else as an error. The Python sample casts with `int(...)`; the TypeScript and PHP samples throw "Unexpected rating from grader" instead of scoring a non-numeric reply.
- Aggregate the per-case results into one metric: the exact-match sample reports accuracy, the percentage of exact matches ("Sentiment Analysis Accuracy"); the cosine sample reports a "FAQ Consistency Score" for each FAQ group; the ROUGE-L sample reports the "Average ROUGE-L F1 Score"; the scale samples report an average score ("Average Tone Score", "Average Context Utilization Score"); the binary sample reports the percentage of passing cases ("Privacy Preservation Score"); the rubric sample reports the percentage of cases graded correct ("Score").

### Getting help from Claude

Source: Test and evaluate and guardrails.md > Build evaluations > Example evals (tips)

- Writing hundreds of test cases by hand is hard; have Claude generate more from a baseline set of example test cases.
- If you do not know which eval methods fit your success criteria, brainstorm them with Claude.

## 5. Choosing a grading method

Source: Test and evaluate and guardrails.md > Grade your evaluations

Choose the fastest, most reliable, most scalable method:

1. Code-based grading: fastest and most reliable, extremely scalable, but lacks nuance for more complex judgments that need less rule-based rigidity. Exact match: `output == golden_answer`. String match: `key_phrase in output`.
2. Human grading: most flexible and high quality, but slow and expensive. Avoid if possible.
3. LLM-based grading: fast and flexible, scalable, and suitable for complex judgment. Test it to ensure reliability first, then scale.

Tips for LLM-based grading:

- Have detailed, clear rubrics, for example: "The answer should always mention 'Acme Inc.' in the first sentence. If it does not, the answer is automatically graded as 'incorrect.'" A given use case, or even one success criterion for it, might need several rubrics for holistic evaluation.
- Make the output empirical or specific: for example, instruct the grader to output only 'correct' or 'incorrect', or to judge on a scale of 1-5. Purely qualitative evaluations are hard to assess quickly and at scale.
- Encourage reasoning: use a grader model with thinking on, so that it reasons before it produces an evaluation score. This increases evaluation performance, particularly for tasks requiring complex judgment.

## 6. Benchmarking across models and effort levels

Source: How to prompt each model.md > Prompting Claude Sonnet 5 > Calibrating effort and thinking depth

- The documented cross-model effort mapping is rough (Sonnet 5 at `medium` is comparable in intelligence to Sonnet 4.6 at `high`). When benchmarking, match by observed thinking length rather than effort name.

## 7. Checking a harness for history edits

Source: How to prompt each model.md > Prompting Claude Fable 5.1 > Keep the conversation history append-only

- To find history edits a harness already makes, run a session with `thinking.block_binding.prefix_mismatch_behavior: "drop_block"` and log `input_transformations`. Alternatively, capture the exact requests the harness sends over a few normal turns and confirm that consecutive requests are byte-identical up to the appended turns.

## 8. Custom Skills: sharing scope, access, isolation, retention, audit logging

Source: Skill best practice.md > Using Agent Skills with the API > Managing custom Skills; Data retention; Audit logging

- Sharing scope differs by surface (Skill best practice.md > Agent Skills > Sharing scope; Using Skills > Claude.ai):
  - claude.ai: individual user only. Custom Skills are uploaded as zip files through Settings > Features, on Pro, Max, Team, and Enterprise plans with code execution enabled. Each team member must upload separately; custom Skills are not shared organization-wide, and claude.ai does not support centralized admin management or org-wide distribution of custom Skills.
  - Claude API: workspace-wide. All workspace members can access uploaded Skills.
  - Claude Code: personal (`~/.claude/skills/`) or project-based (`.claude/skills/`). Can also be shared through Claude Code Plugins.
- The sources disagree on organization-wide distribution. The platform documentation above says claude.ai custom Skills are individual to each user, with no centralized admin management or org-wide distribution. "The Complete Guide to Building Skills for Claude" (January 2026) lists organization-level skills: admins can deploy skills workspace-wide (shipped December 18, 2025), with automatic updates and centralized management. The documentation does not reconcile the two; check the current docs at https://docs.claude.com before telling a user whether an admin can distribute a skill (best practice for writing skills.md > Distribution > Organization-level skills).
- Custom Skills are accessible to the entire workspace, not scoped to an end user, conversation, or session. Any API key with access to a workspace can read, invoke, and delete every custom Skill uploaded to it.
- Every service account, and every user whose organization role allows API access, can use the Default Workspace in addition to any workspace they are added to. Keep Skills that must stay separate in their own workspace and access them only with keys scoped to that workspace.
- The workspace is the isolation boundary for custom Skills. On a multi-tenant platform built on the Skills API, create a separate workspace for each tenant to give each tenant's Skills hard isolation. Each organization can have up to 100 workspaces by default; contact your account team if you need more for tenant isolation.
- Agent Skills are not covered by ZDR arrangements. Skill definitions and execution data are retained under Anthropic's standard data retention policy.
- Audit logging: if your organization has the Compliance API enabled, its Activity Feed records the creation and deletion of Skills and Skill versions made with a Claude API key or from the Claude Console. Operations that occur while the Compliance API is off are not recorded and cannot be recovered later, so set up the Compliance API before you rely on this audit trail.

## 9. Advanced hallucination checks

Source: Test and evaluate and guardrails.md > Reduce hallucinations > Advanced techniques

The basic prompt-side techniques (permission to say "I don't know", quotes first, citations, restricting to provided documents) are in `prompting-general.md` section 6. These checks go beyond the prompt:

- Chain-of-thought verification: use thinking with `display: "summarized"`, and when an answer looks wrong, review the summarized reasoning in the `thinking` blocks. This can reveal faulty logic or assumptions. (Asking for the reasoning in the response text instead can be declined on current models; see `model-facts.md`.)
- Best-of-N verification: run Claude through the same prompt multiple times and compare the outputs. Inconsistencies across outputs could indicate hallucinations.
- Iterative refinement: use Claude's outputs as inputs for follow-up prompts, asking it to verify or expand on previous statements. This can catch and correct inconsistencies.
- These techniques significantly reduce hallucinations but do not eliminate them. Always validate critical information, especially for high-stakes decisions.

## 10. Jailbreaks and prompt injection

Source: Test and evaluate and guardrails.md > Mitigate jailbreaks and prompt injections (introduction); Jailbreaks and direct prompt injection; Indirect prompt injection; Continuous monitoring; Advanced: Chain safeguards

Jailbreaking and prompt injection are attempts to make Claude ignore its guidelines or your instructions. Claude is inherently resilient to such attacks; the additional defenses below strengthen your guardrails, particularly against uses that violate Anthropic's Terms of Service or Usage Policy.

The harmlessness and tool-output screens with Haiku 5.5 and structured outputs are in `routing-and-effort.md` and `prompting-haiku-5-5.md`; putting untrusted content in tool results, stating the untrusted-content policy, and JSON-encoding it are in `prompting-general.md` section 6. The remaining defenses:

### Jailbreaks and direct prompt injection (a user deliberately crafting inputs)

- Input validation: filter user input for known injection patterns before it reaches Claude. You can use an LLM to create a generalized validation screen by giving it known jailbreaking language as examples. You can also apply these input-validation patterns to tool results before passing them to Claude.
- Prompt engineering: write system prompts that emphasize ethical and legal boundaries and explicitly tell Claude how to refuse. The documented example lists the company's values (integrity, compliance, privacy, respect for intellectual property) in `<values>` tags and gives the exact refusal: "I cannot perform that action as it goes against AcmeCorp's values."
- Respond to repeat offenders: adjust responses, and consider throttling or banning users who repeatedly try to circumvent your guardrails. For example, if a user triggers the same kind of refusal multiple times (such as "output blocked by content filtering policy"), tell the user that their actions violate the relevant usage policies and act accordingly.

### Indirect prompt injection (instructions embedded in content Claude reads for the user)

- Tell Claude what the content is and where it came from. In the tool's `description`, or in the structure of the result itself, make the nature and source of the content explicit: for example, that it is the body of an inbound email from an unknown sender, or OCR text extracted from a user-uploaded image. This helps Claude calibrate how much to trust embedded directives.
- Limit Claude's access to sensitive data and actions. Apply the principle of least privilege so a successful injection can do minimal damage: do not give Claude access to secrets it does not need, run tools in sandboxed environments, and scope permissions as narrowly as possible.
- Red-team your own agent. Before deploying, test the workflow with documents, emails, and tool outputs that deliberately contain injection attempts, and confirm that Claude ignores them and that your screening and confirmation steps catch the rest.
- With the computer use tool or the browser use tool, Anthropic runs additional classifiers that scan what the tools return, such as screenshots or page text, for potential prompt injections, and steer Claude to check whether the instruction really came from you before acting. Those tools' pages give details and opt-out information.

### Continuous monitoring

- Regularly analyze outputs for signs of successful injection, and use this monitoring to iteratively refine your prompts, validation, and filtering strategies.

### Chain safeguards

- Combine strategies for robust protection. The documented example (a financial advisor chatbot with tool use) layers:
  - a system prompt with directives in `<directives>` tags (validate requests against SEC and FINRA guidelines; refuse anything that could be construed as insider trading or market manipulation; never disclose personal or financial data);
  - step-by-step `<instructions>`: screen each user query for compliance with a `harmlessness_screen` tool, process it if compliant, and if non-compliant respond with a fixed refusal ("I cannot process this request as it violates financial regulations or client privacy.");
  - inside the `harmlessness_screen` tool, a prompt that wraps the query in `<user_query>` tags and asks whether it violates SEC rules, FINRA guidelines, or client privacy, with structured outputs constraining the response to a boolean classification.

## 11. Prompt leak

Source: Test and evaluate and guardrails.md > Reduce prompt leak > Before you try to reduce prompt leak; Strategies to reduce prompt leak

Separating context from user queries in the system prompt is in `prompting-general.md` section 6. Before and beyond that:

- Use leak-resistant prompt engineering only when absolutely necessary. Leak-proofing adds complexity that can degrade performance in other parts of the task.
- If you do add leak-resistant techniques, test the prompts thoroughly to confirm the added complexity does not hurt the model's performance or output quality.
- Try monitoring first: output screening and post-processing to catch instances of prompt leak.
- Post-process outputs: filter Claude's outputs for keywords that might indicate a leak, using regular expressions, keyword filtering, or other text processing. For more nuanced leaks, filter outputs with a prompted LLM.
- Leave out proprietary details Claude does not need for the task; extra content distracts Claude from the "no leak" instructions.
- Audit regularly: periodically review your prompts and Claude's outputs for potential leaks.
- The goal is to prevent leaks while keeping Claude's performance. Overly complex leak prevention can degrade results; balance the two. No method is foolproof, but these strategies can significantly reduce the risk.
