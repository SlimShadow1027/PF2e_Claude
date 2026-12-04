// Browser smoke test for artifacts/dice.html. Skips itself when Playwright is not installed.
// Run: node --test artifacts/tests/
import { test } from "node:test";
import assert from "node:assert/strict";
import { createRequire } from "node:module";
import { execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { fileURLToPath, pathToFileURL } from "node:url";
import path from "node:path";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "../..");
const url = pathToFileURL(path.join(here, "../dice.html")).href;

let chromium = null;
try { ({ chromium } = createRequire(import.meta.url)("playwright")); } catch { /* not installed */ }

test("dice.html works in a real browser, offline, and its log feeds analyze.py", { skip: !chromium && "playwright not installed" }, async (t) => {
  const browser = await chromium.launch();
  try {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, acceptDownloads: true, colorScheme: "dark" });
    const page = await ctx.newPage();
    const errors = [], requests = [];
    page.on("console", (m) => { if (m.type() === "error") errors.push(m.text()); });
    page.on("pageerror", (e) => errors.push(String(e)));
    page.on("request", (r) => { if (!r.url().startsWith("file:") && !r.url().startsWith("blob:") && !r.url().startsWith("data:")) requests.push(r.url()); });
    await page.goto(url);

    // Check with a DC
    await page.fill("#check-expr", "1d20+13");
    await page.fill("#check-dc", "21");
    await page.fill("#check-label", "Strike (longsword)");
    await page.click("#go-check");
    const line = await page.textContent("#out .line");
    assert.match(line, /^🎲 Strike \(longsword\): 1d20\+13 → \[\d+\] \+13 = \d+ vs DC 21 → (CRITICAL )?(SUCCESS|FAILURE)/);

    // Secret roll is withheld, then shown in GM view
    await page.fill("#check-label", "Recall Knowledge");
    await page.check("#check-secret");
    await page.click("#go-check");
    assert.match(await page.textContent("#out .line"), /\(secret\) Recall Knowledge — rolled, result withheld/);
    assert.equal(await page.locator("#out .gm").count(), 0);
    await page.uncheck("#check-secret");

    // Tabs: damage crit, recovery, initiative, a table
    await page.click('#tabs button[data-id="damage"]');
    await page.check("#damage-crit");
    await page.click("#go-damage");
    assert.match(await page.textContent("#out .line"), /x2 = \d+ \(critical\)$/);

    await page.click('#tabs button[data-id="recovery"]');
    await page.fill("#rec-dying", "2");
    await page.click("#go-recovery");
    assert.match(await page.textContent("#out .line"), /→ dying 2 [+-]\d = dying \d/);

    await page.click('#tabs button[data-id="init"]');
    const names = page.locator('#init-rows input[data-f="name"]');
    await names.nth(0).fill("Kaelen");
    await page.locator('#init-rows input[data-f="mod"]').nth(0).fill("+7");
    await names.nth(1).fill("Ghoul A");
    await page.click("#go-init");
    assert.equal(await page.locator("table.init tbody tr").count(), 2);

    await page.click('#tabs button[data-id="table"]');
    await page.fill("#table-filter", "rumor");
    await page.click("#go-table");
    assert.match(await page.textContent("#out .line"), /Urban Rumors \[\d+\] → /);

    // Bad input shows an error instead of throwing
    await page.click('#tabs button[data-id="expr"]');
    await page.fill("#expr-expr", "2d6kh3");
    await page.click("#go-expr");
    assert.equal(await page.textContent("#out .error"), "roll: '2d6kh3' keeps 3 of 2 dice");

    // Persistence across reload
    const before = await page.textContent("#log-count");
    assert.equal(before, "7"); // check, secret check, damage, recovery, 2 initiative, table
    // Chromium may hand a reloaded page a stale localStorage snapshot for a moment; the app must
    // not overwrite stored rolls in that window, so a later reload still finds all of them.
    let after = null;
    for (let i = 0; i < 20 && after !== before; i++) {
      await page.reload();
      after = await page.textContent("#log-count");
      if (after !== before) await page.waitForTimeout(250);
    }
    assert.equal(after, before);
    assert.equal(await page.getAttribute('#tabs button[data-id="expr"]', "aria-selected"), "true");

    // Export the .jsonl log and hand it to tools/analyze.py
    const dir = mkdtempSync(path.join(tmpdir(), "dice-ui-"));
    const [dl] = await Promise.all([page.waitForEvent("download"), page.click("#btn-jsonl")]);
    const logPath = path.join(dir, "rolls.jsonl");
    await dl.saveAs(logPath);
    const recs = readFileSync(logPath, "utf8").trim().split("\n").map((l) => JSON.parse(l));
    assert.equal(recs.length, 7);
    assert.deepEqual(recs.map((r) => r.seq), [1, 2, 3, 4, 5, 6, 7]);
    const report = execFileSync("python3", [path.join(root, "tools/analyze.py"), "--log", logPath, "--no-write"], { cwd: root }).toString();
    t.diagnostic(`analyze.py read the export: ${report.split("\n").find((l) => /d20 faces|verdict|chi/i.test(l)) || report.slice(0, 80)}`);

    // Export state, wipe, import it back
    const [dl2] = await Promise.all([page.waitForEvent("download"), page.click("#btn-export")]);
    const statePath = path.join(dir, "state.json");
    await dl2.saveAs(statePath);
    await page.evaluate(() => { localStorage.clear(); });
    for (let i = 0; i < 20 && (await page.textContent("#log-count")) !== "0"; i++) {
      await page.waitForTimeout(250);
      await page.reload();
    }
    assert.equal(await page.textContent("#log-count"), "0");
    page.once("dialog", (d) => d.accept());
    await page.setInputFiles("#file-import", statePath);
    await page.waitForFunction(() => document.getElementById("log-count").textContent === "7");

    // Corrupt import is refused without touching state
    const bad = path.join(dir, "bad.json");
    writeFileSync(bad, "{not json\n");
    await page.setInputFiles("#file-import", bad);
    await page.waitForSelector("#out .error");
    assert.match(await page.textContent("#out .error"), /^Import failed — .*Nothing was changed\.$/);
    assert.equal(await page.textContent("#log-count"), "7");

    // Large tap targets on a phone viewport
    const small = await page.$$eval("button:visible", (bs) => bs.filter((b) => b.getBoundingClientRect().height < 44).map((b) => b.textContent));
    assert.deepEqual(small, []);

    await page.screenshot({ path: path.join(dir, "dice-dark-mobile.png"), fullPage: false });
    t.diagnostic(`screenshot: ${path.join(dir, "dice-dark-mobile.png")}`);

    assert.deepEqual(errors, []);
    assert.deepEqual(requests, []);
  } finally {
    await browser.close();
  }
});
