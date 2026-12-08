/* Injected by `build.py exercise`. Drives every template component and every
   control inside .sim blocks, then appends its report to the page as a pre block (id rl-testout). */
window.addEventListener("load", () => setTimeout(() => {
  const log = [], errs = [];
  window.addEventListener("error", e => errs.push(e.message));
  const fire = (el, t) => el.dispatchEvent(new Event(t, { bubbles: true }));
  const btn = (root, label) => [...root.querySelectorAll("button")].find(b => b.textContent.trim().startsWith(label));
  const text = el => (el ? (el.innerText || el.textContent).replace(/\s*\n\s*/g, " | ").replace(/\s+/g, " ").trim().slice(0, 200) : "");
  const mistakes = () => document.querySelectorAll("#mistakes li").length;
  const step = (name, fn) => { try { fn(); } catch (e) { errs.push(name + ": " + e.message); } };

  document.querySelectorAll(".q").forEach(q => step("q " + q.dataset.id, () => {
    const t = q.dataset.type, a = q.dataset.answer || "", conf = v => { const r = q.querySelector(`input[value="${v}"]`); if (r) r.checked = true; };
    if (t === "self") { btn(q, "Reveal").click(); btn(q, "Got it").click(); log.push(`self ${q.dataset.id}: ${text(q.querySelector(".verdict"))}`); return; }
    if (t === "numeric") q.querySelector("input[type=text]").value = a;
    if (t === "mcq") q.querySelector(`li[data-key="${a}"]`).click();
    if (t === "tf") btn(q, a === "true" ? "True" : "False").click();
    conf("think so"); btn(q, "Check").click();
    const v = text(q.querySelector(".verdict"));
    log.push(`${t} ${q.dataset.id} (answer ${a}): ${v.startsWith("Correct") ? "OK" : "FAIL -> " + v}`);
  }));

  step("wrong-answer path", () => {
    const q = [...document.querySelectorAll('.q[data-type="numeric"]')].pop();
    if (!q) return;
    const before = mistakes(); // reuse the last numeric question with a wrong value
    q.querySelector("input[type=text]").value = String(parseFloat(q.dataset.answer) * 1.7 + 3);
    const r = q.querySelector('input[value="sure"]'); if (r) r.checked = true;
    btn(q, "Check").click();
    const shownWhy = q.querySelectorAll(".explain .why.shown").length;
    log.push(`wrong answer: verdict "${text(q.querySelector(".verdict"))}", mistakes ${before} -> ${mistakes()}, why shown ${shownWhy}`);
    if (q.querySelector(".explain .why") && shownWhy !== 1) errs.push(`q ${q.dataset.id}: expected exactly one "why" for a wrong answer, saw ${shownWhy}`);
  });

  document.querySelectorAll(".sorter").forEach(s => step("sorter", () => {
    s.querySelectorAll(".item").forEach(it => { it.querySelector("select").value = it.dataset.cat; });
    btn(s, "Check").click();
    log.push(`sorter ${s.dataset.id}: ${s.querySelectorAll(".item.right").length}/${s.querySelectorAll(".item").length} right`);
  }));

  document.querySelectorAll(".recall, .guess").forEach(g => step("recall", () => {
    btn(g, "Reveal").click();
    if (!g.querySelector(".reveal.shown")) errs.push("recall " + g.dataset.id + " did not reveal");
  }));
  document.querySelectorAll(".stepper").forEach((s, i) => step("stepper", () => {
    const n = s.querySelectorAll(".step").length;
    const b = btn(s, "Next") || (s.nextElementSibling && s.nextElementSibling.tagName === "BUTTON" ? s.nextElementSibling : null);
    if (n > 1 && !b) { errs.push(`stepper ${i + 1}: no Next button`); return; }
    for (let k = 1; k < n; k++) b.click();
    log.push(`stepper ${i + 1}: ${s.querySelectorAll(".step.shown").length + 1}/${n} steps shown`);
  }));
  document.querySelectorAll(".q").forEach(q => step("q meta", () => {
    const missing = ["bloom", "level", "source", "marks"].filter(k => !q.dataset[k]);
    const ex = q.querySelector(".explain");
    const parts = ex ? ["solution", "scheme", "review"].filter(c => !ex.querySelector("." + c)) : ["explain"];
    if (missing.length || parts.length) log.push(`q ${q.dataset.id}: MISSING ${missing.concat(parts).join(", ")}`);
  }));
  document.querySelectorAll(".q.teachback").forEach(q => step("teachback", () => {
    const pts = q.querySelectorAll(".scheme li").length, sec = q.closest("section");
    const bad = [];
    if (q.dataset.type !== "self") bad.push("not self-marked");
    if (sec && /^t\d/.test(sec.id)) bad.push("inside topic section " + sec.id + " (recap in view)");
    if (pts < 2 || pts > 4) bad.push(`rubric has ${pts} points, want 2-4`);
    log.push(`teachback ${q.dataset.id}: ${bad.length ? "TEACHBACK " + bad.join("; ") : pts + " rubric points OK"}`);
  }));
  document.querySelectorAll(".deck").forEach(d => step("deck", () => { const c0 = text(d.querySelector(".count")); btn(d, "Show answer").click(); btn(d, "Good").click(); log.push(`deck: "${c0}" -> "${text(d.querySelector(".count"))}"`); }));

  document.querySelectorAll(".sim").forEach((sim, i) => step("sim " + (sim.id || i), () => {
    const out = sim.querySelector(".readout");
    sim.querySelectorAll("input[type=range], input[type=number]").forEach(inp => {
      const lo = parseFloat(inp.min || 0), hi = parseFloat(inp.max || 1), orig = inp.value;
      [lo, (lo + hi) / 2, hi].forEach(v => { inp.value = v; fire(inp, "input"); fire(inp, "change"); });
      inp.value = orig; fire(inp, "input"); fire(inp, "change");
    });
    sim.querySelectorAll("select").forEach(sel => { [...sel.options].forEach(o => { sel.value = o.value; fire(sel, "change"); }); });
    sim.querySelectorAll("button").forEach(b => b.click());
    log.push(`sim ${sim.id || i + 1}: controls swept; readout "${text(out)}"`);
  }));

  log.push(`math rendered: ${document.querySelectorAll(".katex").length}; KaTeX errors: ${document.querySelectorAll(".katex-error").length}`);
  log.push(`page errors: ${errs.length}`); errs.forEach(e => log.push("  ERROR " + e));
  const pre = document.createElement("pre"); pre.id = "rl-testout"; pre.textContent = log.join("\n"); document.body.appendChild(pre);
}, 400));
