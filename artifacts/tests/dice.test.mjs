// Logic tests for artifacts/dice.html. Run: node --test artifacts/tests/
//
// 1. Parity: the same scripted dice go through tools/roll.py (via roll_reference.py) and through
//    the engine inside dice.html; every log record, public line, initiative table and error must
//    match. Hand-written cases cover each command; a seeded fuzzer adds a few hundred more.
// 2. Randomness: the crypto die is uniform (chi-square) on d20, d6 and d7.
// 3. Data freshness: the embedded blocks match what embed_data.py would generate now.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";
import vm from "node:vm";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "../..");
const html = readFileSync(path.join(here, "../dice.html"), "utf8");

const block = (id) => JSON.parse(html.match(new RegExp(`<script type="application/json" id="data-${id}">([\\s\\S]*?)</script>`))[1]);
const C = block("roll-constants");
const TABLES = block("random-tables");
const engineSrc = html.match(/<script id="engine">([\s\S]*?)<\/script>/)[1];
const createEngine = vm.runInNewContext(engineSrc + "\ncreateEngine;", { crypto: globalThis.crypto });

// ---- scripted dice -------------------------------------------------------------------
function scriptedEngine(u) {
  const faces = [];
  let i = 0;
  const die = (f) => { faces.push(f); const v = u[i % u.length]; i += 1; return Math.floor(v * f) + 1; };
  return { E: createEngine(C, { die }), faces };
}

function mulberry32(seed) {
  return () => {
    seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// ---- the same case as argv (for roll.py) and as an args object (for the engine) -------
const CTX = { campaign: "parity", session: 3, checkpoint: 7 };
const opt = (flag, v) => (v === null || v === undefined || v === "" ? [] : [flag, String(v)]);
const flag = (f, v) => (v ? [f] : []);
const vis = (a) => [...flag("--secret", a.secret), ...flag("--private", a.private)];
const common = (a) => [...opt("--transparency", a.transparency), ...(a.tag || []).flatMap((t) => ["--tag", t]),
  "--campaign", CTX.campaign, "--session", String(CTX.session), "--checkpoint", String(CTX.checkpoint)];

function toArgv(cmd, a) {
  switch (cmd) {
    case "check": case "save":
      return [cmd, ...a.expr, ...opt("--dc", a.dc), ...opt("--label", a.label), ...(a.actor || []).flatMap((x) => ["--actor", x]),
        ...(cmd === "check" ? [...opt("--map", a.map_step), ...opt("--dc-label", a.dc_label)] : []), ...vis(a), ...common(a)];
    case "damage":
      return ["damage", ...a.expr, ...flag("--crit", a.crit), ...opt("--type", a.dtype), ...opt("--label", a.label),
        ...(a.actor || []).flatMap((x) => ["--actor", x]), ...vis(a), ...common(a)];
    case "flat":
      return ["flat", String(a.dc), ...opt("--label", a.label), ...opt("--actor", a.actor), ...vis(a), ...common(a)];
    case "recovery":
      return ["recovery", "--dying", String(a.dying), ...opt("--bonus", a.bonus), ...opt("--actor", a.actor), ...opt("--label", a.label), ...vis(a), ...common(a)];
    case "init":
      return ["init", "--actors", a.actors, ...opt("--party", a.party), ...opt("--default-mod", a.default_mod), ...common(a)];
    case "fortune": case "misfortune":
      return [cmd, a.expr, ...opt("--dc", a.dc), ...opt("--label", a.label), ...opt("--actor", a.actor), ...opt("--dc-label", a.dc_label), ...vis(a), ...common(a)];
    case "table":
      return ["table", a.file, a.name, ...opt("--count", a.count), ...vis(a), ...common(a)];
    case "expr":
      return ["expr", ...a.expression, ...opt("--label", a.label), ...opt("--actor", a.actor), ...vis(a), ...common(a)];
    case "batch":
      return ["batch", "--json-arg", a.payload, ...common(a)];
    default: throw new Error(cmd);
  }
}

function runEngine(cmd, a, u) {
  const { E, faces } = scriptedEngine(u);
  let rolls, table = null;
  try {
    switch (cmd) {
      case "check": rolls = E.cmdCheck(a, "check"); break;
      case "save": rolls = E.cmdCheck(a, "save"); break;
      case "damage": rolls = E.cmdDamage(a); break;
      case "flat": rolls = E.cmdFlat(a); break;
      case "recovery": rolls = E.cmdRecovery(a); break;
      case "init": ({ rolls, table } = E.cmdInit(a)); break;
      case "fortune": case "misfortune": rolls = E.cmdFortune(a, cmd); break;
      case "table": rolls = E.cmdTable(a, TABLES); break;
      case "expr": rolls = E.cmdExpr(a); break;
      case "batch": rolls = E.cmdBatch(a); break;
    }
  } catch (e) {
    return { rc: 2, error: e, dice: e.name === "DiceError", stderr: e.name === "DiceError" ? `roll.py: ${e.message}` : `roll.py: bad input: ${e.message}`, faces };
  }
  // JSON round trip: the engine runs in a vm realm, and export serialises the same way.
  const plain = (x) => JSON.parse(JSON.stringify(x));
  const records = plain(rolls.map((r, i) => E.logRecord(r, { seq: i + 1, ...CTX })));
  return { rc: 0, records, public: plain(rolls.map(E.publicLine)), table: plain(table), faces: plain(faces) };
}

const VOLATILE = ["ts", "tool_version", "rng"];
const strip = (r) => Object.fromEntries(Object.entries(r).filter(([k]) => !VOLATILE.includes(k)));

function compare(c, py, js) {
  const where = `${c.cmd} ${JSON.stringify(c.args)}`;
  if (py.rc !== 0 || js.rc !== 0) {
    assert.equal(js.rc, py.rc, `${where}: exit status (py stderr: ${py.stderr}; js: ${js.stderr})`);
    if (js.dice) assert.equal(js.stderr, py.stderr, `${where}: error message`);
    return;
  }
  assert.deepEqual(js.faces, py.faces, `${where}: dice requested`);
  assert.equal(js.records.length, py.records.length, `${where}: record count`);
  js.records.forEach((r, i) => {
    assert.deepEqual(Object.keys(r), Object.keys(py.records[i]), `${where}: field order of record ${i}`);
    const a = strip(r), b = strip(py.records[i]);
    for (const k of Object.keys(b)) {
      assert.deepEqual(a[k], b[k], `${where}: record ${i} field ${k}: js=${JSON.stringify(a[k])} py=${JSON.stringify(b[k])}`);
    }
  });
  assert.deepEqual(js.public, py.public, `${where}: public lines`);
  if (c.cmd === "init") assert.deepEqual(js.table, py.table, `${where}: initiative order`);
}

function runParity(cases) {
  const payload = cases.map((c) => ({ argv: toArgv(c.cmd, c.args), u: c.u }));
  const out = execFileSync("python3", [path.join(here, "roll_reference.py")], {
    input: JSON.stringify(payload), maxBuffer: 1 << 28, cwd: root,
  });
  const ref = JSON.parse(out.toString("utf8"));
  const stats = { cases: cases.length, rolled: 0, errors: 0, records: 0 };
  cases.forEach((c, i) => {
    const js = runEngine(c.cmd, c.args, c.u);
    compare(c, ref[i], js);
    if (js.rc === 0) { stats.rolled += 1; stats.records += js.records.length; } else stats.errors += 1;
  });
  return stats;
}

// ---- hand-written cases: one or more per roll.py command and rule ------------------------
const TF = "system/16-random-tables.md";
const U = (...faces20) => faces20.map((f) => (f - 0.5) / 20); // u values that make a d20 show these faces
const HAND = [
  { cmd: "check", args: { expr: ["1d20+13"], dc: 21, label: "Strike (longsword)", actor: ["Kaelen"], map_step: 0, dc_label: "AC" }, u: U(8) },
  { cmd: "check", args: { expr: ["1d20+13"], dc: 21, label: "nat 20 bump", actor: ["Kaelen"] }, u: U(20) },
  { cmd: "check", args: { expr: ["1d20+13"], dc: 21, label: "nat 1 drop" }, u: U(1) },
  { cmd: "check", args: { expr: ["1d20+30"], dc: 21, label: "nat 1 on a crit" }, u: U(1) },
  { cmd: "check", args: { expr: ["1d20-5"], dc: 30, label: "nat 20 on a crit fail" }, u: U(20) },
  { cmd: "check", args: { expr: ["1d20+9"], dc: 24, secret: true, label: "Recall Knowledge (Religion)" }, u: U(12) },
  { cmd: "check", args: { expr: ["1d20+8"], dc: 21, map_step: 1, private: true, actor: ["Ghoul A"], transparency: "mystery" }, u: U(15) },
  { cmd: "check", args: { expr: ["1d20+8", "1d20+8", "1d20+6"], dc: 18, actor: ["A", "B", "C"], label: "Multi" }, u: U(3, 10, 19) },
  { cmd: "check", args: { expr: ["1d20+8", "1d20+8"], actor: ["A", "B", "C"] }, u: U(3) },
  { cmd: "check", args: { expr: ["1d20"], label: "no DC" }, u: U(7) },
  { cmd: "save", args: { expr: ["1d20+11", "1d20+11", "1d20+9"], dc: 22, actor: ["Ghoul A", "Ghoul B", "Ghast"], label: "Fortitude vs Fireball", private: true }, u: U(2, 11, 20) },
  { cmd: "save", args: { expr: ["1d20+11"], dc: 22, private: true, transparency: "glass" }, u: U(2) },
  { cmd: "damage", args: { expr: ["1d8+4"], crit: true, dtype: "slashing", label: "Longsword crit" }, u: [0.3] },
  { cmd: "damage", args: { expr: ["2d6+1d4-1"], dtype: "fire" }, u: [0.1, 0.9, 0.5] },
  { cmd: "damage", args: { expr: ["6d6"], private: true, label: "Fireball", transparency: "mystery" }, u: [0.1, 0.2, 0.3, 0.4, 0.5, 0.6] },
  { cmd: "flat", args: { dc: 11, label: "Persistent bleed recovery" }, u: U(11) },
  { cmd: "flat", args: { dc: 5 }, u: U(4) },
  { cmd: "recovery", args: { dying: 2 }, u: U(20) },
  { cmd: "recovery", args: { dying: 1 }, u: U(15) },
  { cmd: "recovery", args: { dying: 3 }, u: U(1) },
  { cmd: "recovery", args: { dying: 2, bonus: 2, actor: "Kaelen" }, u: U(9) },
  { cmd: "recovery", args: { dying: 0 }, u: U(9) },
  { cmd: "init", args: { actors: "kaelen:+7,ghoul-a:+5,ghoul-b:+5", party: "kaelen" }, u: U(10, 12, 12, 5, 17) },
  { cmd: "init", args: { actors: "a:+2,b:+2,c,d:+1", party: "a,b", default_mod: 2 }, u: U(10, 10, 10, 11, 4, 4, 9) },
  { cmd: "init", args: { actors: "x:seven", party: "" }, u: U(1) },
  { cmd: "fortune", args: { expr: "1d20+13", dc: 21, label: "Hero Point reroll" }, u: U(4, 18) },
  { cmd: "misfortune", args: { expr: "1d20+13", dc: 21, label: "Misfortune effect", dc_label: "AC" }, u: U(4, 18) },
  { cmd: "fortune", args: { expr: "2d6+3" }, u: [0.5] },
  { cmd: "fortune", args: { expr: "2d20+1d20" }, u: U(3, 4, 5, 6) },
  { cmd: "table", args: { file: TF, name: "Urban Rumors" }, u: [0.42] },
  { cmd: "table", args: { file: TF, name: "What Goes Wrong", count: 3 }, u: [0.1, 0.5, 0.99] },
  { cmd: "table", args: { file: TF, name: "weather" }, u: [0.5] },
  { cmd: "table", args: { file: TF, name: "nosuchtable" }, u: [0.5] },
  { cmd: "table", args: { file: TF, name: "oracle actions", secret: true }, u: [0.77] },
  { cmd: "expr", args: { expression: ["3d6+2", "4d6kh3", "2d8kl1r2", "1d20r1"] }, u: [0.0, 0.3, 0.6, 0.95, 0.04, 0.5, 0.2, 0.7, 0.1, 0.05, 0.9, 0.01, 0.5] },
  { cmd: "batch", args: { payload: JSON.stringify([
    { kind: "save", expr: "1d20+11", dc: 22, actor: "Ghoul A", label: "Fort vs Fireball", private: true },
    { kind: "damage", expr: "6d6", type: "fire", label: "Fireball" },
    { kind: "check", expr: "1d20+8", dc: 21, actor: "Ghoul A", label: "Claw", map: 1, private: true },
    { kind: "flat", expr: "1d20", dc: 11, label: "flat in a batch" },
    { kind: "check", expr: "1d20+5", dc: 15, fortune: true, tags: ["x"] },
    { kind: "damage", expr: "1d8+4", crit: true },
  ]) }, u: [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.05, 0.15, 0.25] },
  { cmd: "batch", args: { payload: JSON.stringify({ expr: "1d20+1", dc: 10 }) }, u: [0.5] },
  { cmd: "batch", args: { payload: JSON.stringify([{ kind: "check", dc: 10 }]) }, u: [0.5] },
  ...["1d20+", "abc", "2d6kh3", "d0", "1d20r20", "1d20kh1kl1", "0d6", "1d1001", "1001d6", "+-3", "4d6kh", "1d20R1+2D20KH1", "1d20++3", "5", "+d6"]
    .map((e) => ({ cmd: "expr", args: { expression: [e] }, u: [0.5] })),
  { cmd: "fortune", args: { expr: "1d12+3" }, u: [0.5] },
  { cmd: "check", args: { expr: ["1d20+4"], dc: 15, tag: ["t1", "t2"], transparency: "glass", secret: true }, u: U(15) },
];

test("hand-written cases match tools/roll.py exactly", (t) => {
  const s = runParity(HAND);
  t.diagnostic(JSON.stringify(s));
  assert.ok(s.rolled > 0 && s.errors > 0);
});

// ---- fuzz ------------------------------------------------------------------------------
function fuzzCases(n, seed) {
  const R = mulberry32(seed);
  const pick = (xs) => xs[Math.floor(R() * xs.length)];
  const int = (lo, hi) => lo + Math.floor(R() * (hi - lo + 1));
  const term = () => {
    if (R() < 0.3) return String(int(0, 15));
    const count = R() < 0.2 ? "" : String(int(1, 6));
    const faces = pick([2, 3, 4, 6, 7, 8, 10, 12, 20, 20, 20, 100]);
    let t = `${count}d${faces}`;
    const c = count === "" ? 1 : +count;
    if (R() < 0.3) t += `${pick(["kh", "kl", "KH"])}${R() < 0.2 ? "" : int(1, c + (R() < 0.1 ? 1 : 0))}`;
    if (R() < 0.2) t += `r${int(1, faces - (R() < 0.1 ? 0 : 1))}`;
    return t;
  };
  const expr = () => {
    let e = R() < 0.5 ? `1d20` : term();
    for (let k = int(0, 3); k > 0; k--) e += pick(["+", "-"]) + term();
    return e.startsWith("-") ? "1" + e : e;
  };
  const names = ["Kaelen", "Ghoul A", "Ghoul B", "Shavi", "Kelda", "Ghast"];
  const visArgs = () => ({ secret: R() < 0.2, private: R() < 0.3, transparency: pick(["standard", "glass", "mystery", undefined]) });
  const headings = TABLES.tables.map(([k]) => k);
  const out = [];
  for (let i = 0; i < n; i++) {
    const u = Array.from({ length: 64 }, () => R());
    const cmd = pick(["check", "check", "save", "damage", "flat", "recovery", "init", "fortune", "misfortune", "table", "expr", "batch"]);
    let args;
    switch (cmd) {
      case "check": case "save": {
        const k = int(1, 3);
        args = { expr: Array.from({ length: k }, expr), dc: cmd === "save" || R() < 0.8 ? int(5, 40) : undefined,
          label: R() < 0.7 ? pick(["Strike", "Stealth", "Fort"]) : undefined,
          actor: R() < 0.5 ? Array.from({ length: R() < 0.8 ? k : 1 }, () => pick(names)) : [],
          map_step: cmd === "check" && R() < 0.4 ? int(0, 2) : undefined, dc_label: R() < 0.3 ? "AC" : undefined, ...visArgs() };
        break;
      }
      case "damage": args = { expr: [expr()], crit: R() < 0.4, dtype: R() < 0.6 ? pick(["fire", "slashing"]) : undefined, ...visArgs() }; break;
      case "flat": args = { dc: int(2, 20), label: R() < 0.5 ? "Flat" : undefined, ...visArgs() }; break;
      case "recovery": args = { dying: int(1, 4), bonus: R() < 0.3 ? int(-2, 3) : undefined, ...visArgs() }; break;
      case "init": {
        const k = int(1, 6);
        const who = Array.from({ length: k }, (_, j) => (R() < 0.1 ? pick(names) : `${pick(names)}${j}`));
        args = { actors: who.map((w) => (R() < 0.8 ? `${w}:${pick(["+", "-", ""])}${int(0, 2)}` : w)).join(","),
          party: who.filter(() => R() < 0.4).join(","), default_mod: R() < 0.5 ? int(0, 3) : undefined,
          transparency: pick(["standard", "mystery", "glass"]) };
        u.forEach((_, j) => { u[j] = Math.floor(R() * 4) / 20 + 0.5; }); // force plenty of ties
        break;
      }
      case "fortune": case "misfortune": args = { expr: R() < 0.9 ? expr() : "2d6+1", dc: R() < 0.7 ? int(5, 40) : undefined, ...visArgs() }; break;
      case "table": {
        const h = pick(headings);
        args = { file: TF, name: R() < 0.6 ? h : h.toLowerCase().slice(0, int(3, 8)), count: int(1, 3), ...visArgs() };
        break;
      }
      case "expr": args = { expression: Array.from({ length: int(1, 3) }, expr), ...visArgs() }; break;
      case "batch": args = { payload: JSON.stringify(Array.from({ length: int(1, 4) }, () => ({
        kind: pick(["check", "save", "damage", "flat"]), expr: expr(), dc: R() < 0.7 ? int(5, 30) : undefined,
        crit: R() < 0.3, map: R() < 0.3 ? int(0, 2) : undefined, private: R() < 0.3, secret: R() < 0.1,
        fortune: R() < 0.1, actor: R() < 0.5 ? pick(names) : undefined }))) }; break;
    }
    out.push({ cmd, args, u });
  }
  return out;
}

test("400 fuzzed cases match tools/roll.py exactly", (t) => {
  const s = runParity(fuzzCases(400, 20261204));
  t.diagnostic(JSON.stringify(s));
  assert.ok(s.rolled > 300 && s.errors > 0);
});

// ---- the real random source -------------------------------------------------------------
test("crypto die is uniform (chi-square, d20/d6/d7)", () => {
  const E = createEngine(C);
  // Critical values at p = 0.001 for df = 19, 5, 6.
  for (const [faces, crit] of [[20, 43.82], [6, 20.52], [7, 22.46]]) {
    const n = 120000, counts = new Array(faces).fill(0);
    for (let i = 0; i < n; i++) {
      const r = E.rollExpression(`1d${faces}`).total;
      assert.ok(r >= 1 && r <= faces);
      counts[r - 1] += 1;
    }
    const exp = n / faces;
    const chi = counts.reduce((s, c) => s + (c - exp) ** 2 / exp, 0);
    assert.ok(chi < crit, `d${faces} chi-square ${chi.toFixed(2)} exceeds ${crit}`);
  }
});

test("embedded data blocks are current", () => {
  execFileSync("python3", [path.join(root, "artifacts/scripts/embed_data.py"), "--check"], { cwd: root });
});

test("no external resources or network calls in the file", () => {
  assert.doesNotMatch(html, /<script[^>]+src=/i);
  assert.doesNotMatch(html, /<link[^>]+href=/i);
  assert.doesNotMatch(html, /\b(fetch|XMLHttpRequest|WebSocket|EventSource|sendBeacon)\s*\(/);
  assert.match(html, /connect-src 'none'/);
});
