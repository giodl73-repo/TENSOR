/** Play all 32 levels in a fresh browser profile. Use the course Playwright installation. */
"use strict";
const assert = require("node:assert/strict");
const {readFile} = require("node:fs/promises");
const {resolve} = require("node:path");
const {pathToFileURL} = require("node:url");

const root = process.argv[4] || pathToFileURL(__dirname + "/").href;
const url = new URL("skillpaks/index.html", root).href;
const errors = [];
const btn = (page, name) => page.locator('[data-action="' + name + '"]');
const panel = page => page.locator("#panel");
const saved = page => page.evaluate(() => JSON.parse(localStorage.getItem(campaign.key)));
const xp = page => page.evaluate(() => campaign.xp(JSON.parse(localStorage.getItem(campaign.key)) || campaign.blank()));

async function checkIcon(page) {
  await page.locator('link[rel="icon"]').evaluate(async link => {
    const image = new Image();
    image.src = link.href;
    await image.decode();
  });
}

async function fresh(browser, {hash = "", ...options} = {}, prepare) {
  const page = await browser.newPage({viewport: {width: 1280, height: 900}, reducedMotion: "reduce", ...options});
  page.setDefaultTimeout(7000);
  page.on("pageerror", e => errors.push(e.message));
  page.on("requestfailed", request => errors.push([page.url(), request.url(), request.failure()?.errorText]));
  page.on("response", response => { if (response.status() >= 400) errors.push(response.url()); });
  if (prepare) await page.addInitScript(prepare);
  await page.goto(url + hash);
  await checkIcon(page);
  return page;
}

async function layout(page) {
  const issues = await page.evaluate(async () => {
    const bad = [];
    if (document.documentElement.scrollWidth > innerWidth + 1) bad.push("body");
    for (const img of document.images) await img.decode();
    for (const label of document.querySelectorAll(".belt-row span, .belt-row small")) {
      if (label.clientHeight > parseFloat(getComputedStyle(label).lineHeight) + 1) bad.push(label.outerHTML);
    }
    for (const el of document.querySelectorAll("p,h1,h2,button:not(.pin),.place,.marker,a:not(.skip),legend,dialog,fieldset,summary,select,label")) {
      const {left, right, width} = el.getBoundingClientRect();
      // The map's decorative selection ring is intentionally outside its round pin.
      const clipped = !el.matches(".marker") && el.scrollWidth > el.clientWidth + 2;
      if (el.clientWidth && (clipped || left < -1 || right > innerWidth + 1)) {
        bad.push([el.outerHTML.slice(0, 62), left, width, el.scrollWidth]);
      }
    }
    return bad;
  });
  assert.deepEqual(issues, [], "Overflow at " + page.viewportSize().width + "px " + JSON.stringify(issues));
}

async function model(page) {
  const result = await page.evaluate(() => {
    const g = campaign;
    const errors = [];
    function expect(ok, label) { if (!ok) errors.push(label); }
    const key = id => Array.isArray(encounters[id][1]) ? encounters[id][1][0] : encounters[id][1];
    for (let role = 0; role < 3; role++) {
      const s = g.blank();
      s.role = role;
      let visited = s;
      for (const [i, level] of course.levels.entries()) {
        const n = i+1;
        expect(g.specialty(g.next(visited, n)) === role, "class at " + n);
        const answer = trials[i][4];
        expect(g.graduate(visited, n, answer, "solo", "") === visited, "early trial");
        for (const id of level) {
          expect(g.pass(visited, id, "incorrect") === visited, "miss " + id);
          const next = g.pass(visited, id, key(id));
          expect(g.xp(next) === g.xp(visited)+25, "credit " + id);
          expect(g.pass(next, id, key(id)) === next, "replay " + id);
          visited = next;
        }
        expect(g.graduate(visited, n, answer+1, "solo", "") === visited, "wrong trial " + n);
        visited = g.graduate(visited, n, answer, "party", "Defense");
        expect(g.graduate(visited, n, answer, "party", "") === visited, "repeat trial " + n);
        expect(g.earnedBlack(visited) === (n >= 20), "permanent belt at " + n);
        if (n >= 20) expect(g.belt(visited) === (n < 24 ? "Black" : n < 28 ? "Red" : "Copper"), "rank at " + n);
        if (n >= 24) expect(g.stripes(visited, 5) === 4, "all Black stripes at " + n);
        if (n >= 28) expect(g.stripes(visited, 6) === 4 && g.stripes(visited, 7) === n - 28, "Red to Copper " + n);
        expect(g.xp(visited) === n*100 && g.stripes(visited, g.region(n)) === (i%4)+1, "stripe " + n);
      }
      expect(g.belt(visited) === "Copper" && g.level(visited) === 32 && g.xp(visited) === 3200,
             "Copper IV complete");
      expect(g.first(7) === 29 && g.end(7) === 32 && g.capacity(7) === 6 &&
             !g.completesBelt(32) && g.region(33) === -1, "Copper remains open");
      expect(g.graduate(visited, 33, 0, "solo", "") === visited, "no extra trial");
      expect(g.pass(visited, "U12", key("U12")) === visited, "no extra credit");
    }
    const start = g.blank();
    expect(g.pass(start, "R8", key("R8")) === start, "practice in the future");
    expect(g.correct(-2, "−2") && !g.correct(0, " ") && !g.correct(1, "1e0"), "integer input");
    for (const data of [null, {}, {...start, paks:["F","F"]}, {...start, paks:["R8"]},
      {...start, trials:[{check:"solo",note:""}]}, {...start, stamps:[131]}, {...start, paks:["W1"]}, {...start, paks:["V1"]}, {...start, paks:["U1"]}, {...start, name:3}]) {
      let failed = false;
      try { g.restore(data); } catch { failed = true; }
      expect(failed, "invalid save");
    }
    let explorer = start;
    for (let i = 0; i < 130; i++) {
      const {unit, face} = g.detour(explorer, 1, () => (i%20)/20+.01);
      expect(face === i%20+1 && !!g.die[face-1], "d20");
      explorer = g.stamp(explorer, unit);
      expect(g.stamp(explorer, unit) === explorer, "duplicate stamp");
    }
    expect(explorer.stamps.length === 130 && g.xp(explorer) === 0, "side quests");
    return errors;
  });
  assert.deepEqual(result, []);
  console.log("All class recommendations, gates, 130 stamps and invalid-save controls passed.");
}

async function answer(page, key, {wrong = false, note = "", practice = false, party = false} = {}) {
  const form = page.locator("#attempt");
  const before = await xp(page);
  if (wrong) {
    if (Array.isArray(key)) await form.getByLabel(key[1], {exact:true}).check();
    else await form.locator("input").fill(String(key+1));
    await form.locator("button.primary").press("Enter");
    assert(await form.locator("#feedback").isVisible());
    assert.equal(await xp(page), before);
  }
  if (Array.isArray(key)) await form.getByLabel(key[0], {exact:true}).check();
  else await form.locator("input").fill(String(key).replace("-", "−"));
  await form.locator("button.primary").press("Enter");
  if (note) await page.locator("textarea").fill(note);
  await btn(panel(page), "compare").press("Enter");
  assert.equal(await xp(page), before);
  if (!practice) {
    await page.locator("#claim .primary").press("Enter");
    assert.equal(await xp(page), before, "No credit without a defense");
    await page.locator('#claim input[value="' + (party ? "party" : "solo") + '"]').press("Space");
  }
  await page.locator("#claim .primary").press("Enter");
  assert.equal(await xp(page), before + (practice ? 0 : 25));
}

async function journey(browser) {
  const page = await fresh(browser);
  await model(page);
  const {levels, keys, exams} = await page.evaluate(() => ({
    levels: course.levels, keys:Object.fromEntries(Object.entries(encounters).map(([id, c]) => [id, c[1]])),
    exams: trials.map(t => t[4])
  }));
  assert.equal(levels.length, 32);
  assert.equal(Object.keys(keys).length, 96);
  await btn(page, "belt:7").click();
  await btn(page, "level:32").click();
  await btn(page, "pak:W12").click();
  await btn(panel(page), "challenge:W12").click();
  await answer(page, keys.W12, {practice:true});
  assert.equal(await xp(page), 0);
  await btn(page, "belt:6").click();
  await btn(page, "level:28").click();
  await btn(page, "pak:V12").click();
  await btn(panel(page), "challenge:V12").click();
  await answer(page, keys.V12, {practice:true});
  assert.equal(await xp(page), 0);
  await btn(page, "belt:5").click();
  await btn(page, "level:24").click();
  await btn(page, "pak:U12").click();
  await btn(panel(page), "challenge:U12").click();
  await answer(page, keys.U12, {practice:true});
  assert.equal(await xp(page), 0);
  await btn(page, "belt:0").click();
  await btn(page, "trial:1").click();
  assert.match(await panel(page).innerText(), /trial locked/i);
  await page.keyboard.press("Escape");
  await btn(page, "belt:4").click();
  await btn(page, "level:20").click();
  await btn(page, "pak:R8").click();
  await btn(panel(page), "challenge:R8").click();
  await answer(page, keys.R8, {practice:true});
  assert.equal(await xp(page), 0);
  await page.locator(".next").click();
  const readKey = "tensor.study.v1.one-curve.html";
  await page.evaluate(key => localStorage.setItem(key, "1"), readKey);
  for (const [i, ids] of levels.entries()) {
    const n = i+1;
    await page.setViewportSize({width:[1280, 390, 760, 320][i%4], height:835});
    await layout(page);
    for (const id of ids) {
      await page.locator(".quests [data-action='pak:" + id + "']").click();
      if (id === "W1") {
        const first = panel(page).locator(".reading").first();
        const [lesson] = await Promise.all([page.waitForEvent("popup"), first.click()]);
        await lesson.waitForLoadState();
        assert.equal(lesson.url(), new URL("which-error-is-smaller.html#reciprocity-track", root).href);
        assert(await lesson.locator("header #reciprocity-track").isVisible());
        await lesson.close();
      }
      if (id === "V1") {
        const first = panel(page).locator(".reading").first();
        const [lesson] = await Promise.all([page.waitForEvent("popup"), first.click()]);
        await lesson.waitForLoadState();
        assert.equal(lesson.url(), new URL("the-second-input.html#recovery-track", root).href);
        assert(await lesson.locator("header #recovery-track").isVisible());
        await lesson.close();
      }
      if (id === "U1") {
        const first = panel(page).locator(".reading").first();
        const [lesson] = await Promise.all([page.waitForEvent("popup"), first.click()]);
        await lesson.waitForLoadState();
        assert.equal(lesson.url(), new URL("two-curves-one-archive.html#synthesis-track", root).href);
        assert(await lesson.locator("header #synthesis-track").isVisible());
        await lesson.close();
      }
      if (id === "F") {
        assert.equal(await panel(page).locator(".checked").count(), 1);
        const first = panel(page).locator(".reading").first();
        const [lesson] = await Promise.all([page.waitForEvent("popup"), first.click()]);
        await lesson.waitForLoadState();
        assert.equal(lesson.url(), new URL("one-curve.html", root).href);
        await lesson.close();
        assert.equal(await xp(page), 0);
      }
      await layout(page);
      await btn(panel(page), "challenge:" + id).press("Enter");
      await layout(page);
      await answer(page, keys[id], {wrong:["F","T4","U7","U12","V1","V12","W1","W6","W11","W12"].includes(id), party:n%2 === 0});
      await btn(panel(page), "resume").press("Enter");
      if (id === "F") {
        await page.reload();
        assert.equal(await xp(page), 25);
        await page.locator(".quests [data-action='pak:F']").click();
        await btn(panel(page), "challenge:F").press("Enter");
        await answer(page, 0, {practice:true});
        assert.equal(await xp(page), 25);
      }
    }
    assert.equal(await xp(page), 100*i+75);
    assert.match(await page.locator(".rank b").textContent(), new RegExp(" " + ["I", "II", "III", "IV"][i%4] + "$"));
    await page.locator(".next").click();
    await layout(page);
    const note = "Trial " + n + " · <b>evidence</b>";
    await answer(page, exams[i], {wrong:[1,24,25,28,29,32].includes(n), note, party:n%2 === 1});
    const state = await saved(page);
    assert.equal(state.trials[i].note, note);
    assert.equal(state.trials[i].check, n%2 ? "party" : "solo");
    assert.equal(state.paks.length, n*3);
    if (n%4 === 0 && n <= 20) {
      const belt = ["Gold", "Green", "Blue", "Purple", "Black"][n/4-1];
      assert.equal(await page.locator("#panel-title").textContent(), belt + " Belt earned!");
      console.log("Graduated at level " + n + " to " + belt + " · " + await xp(page) + " XP.");
    }
    if (n === 20) {
      assert.equal(await panel(page).locator("a").getAttribute("href"), "../synthesis-book.html");
      assert.equal(await xp(page), 2000);
      assert.match(await panel(page).innerText(), /optional/);
    }
    if (n === 24) {
      assert.equal(await page.locator("#panel-title").textContent(), "Seminar defended!");
      assert.equal(await panel(page).locator("a").first().getAttribute("href"), "../output/pdf/defend-the-probes.pdf");
      assert.match(await panel(page).innerText(), /eclipse dial/);
      assert.equal(await xp(page), 2400);
    }
    if (n === 28) {
      assert.equal(await page.locator("#panel-title").textContent(), "Recovery defended!");
      assert.match(await panel(page).innerText(), /ruby prism/);
      assert.equal(await panel(page).locator("a").first().getAttribute("href"), "../output/pdf/defend-the-reconstruction.pdf");
      assert.equal(await xp(page), 2800);
    }
    if (n === 32) {
      assert.equal(await page.locator("#panel-title").textContent(), "Reciprocity defended!");
      assert.match(await panel(page).innerText(), /four of six Copper stripes/);
      assert.doesNotMatch(await panel(page).innerText(), /keepsake|Level 33|null|undefined/);
      assert.equal(await panel(page).locator("a").first().getAttribute("href"), "../output/pdf/defend-the-splitting-rule.pdf");
      assert.equal(await panel(page).locator(".stripes i").count(), 6);
      assert.equal(await panel(page).locator(".stripes i.earned").count(), 4);
      await layout(page);
      await btn(panel(page), "character").click();
    } else {
      await btn(panel(page), "resume").press("Enter");
      assert.equal(await page.locator(".pin.selected .marker").innerText(), String(n+1));
    }
  }
  assert.equal(await page.locator(".journal-log details").count(), 32);
  assert.match(await page.locator(".seminar-rank").innerText(), /Level 20.*Level 24.*Red IV at Level 28.*Copper IV at Level 32/);
  assert.equal(await page.locator(".note b").count(), 0, "Notes are text");
  assert.equal(await page.evaluate(key => localStorage.getItem(key), readKey), "1");
  await page.reload();
  assert.equal(await xp(page), 3200);
  assert.equal(await page.locator(".rank b").innerText(), "Copper IV");
  await btn(page, "black").click();
  assert.match(await panel(page).innerText(), /96 \/ 96 SkillPaks/);
  await page.keyboard.press("Escape");
  for (const n of [32,28,24,20]) {
    await btn(page, "belt:" + (n/4-1)).click();
    await btn(page, "level:" + n).click();
    await btn(page, "trial:" + n).click();
    await btn(panel(page), "replay:" + n).click();
    await answer(page, exams[n-1], {practice:true});
    assert.equal(await xp(page), 3200);
  }
  console.log("32 trials, 96 SkillPaks and four of six Copper stripes at 3,200 XP passed.");
  await page.close();
}

async function explore(browser) {
  // Start on the invalid URL itself. Reloading immediately after a fragment
  // change can cancel Chrome's independent request for the tab icon.
  const visitor = await fresh(browser, {hash:"#level-33"});
  assert.equal(await visitor.locator(".pin.current.selected .marker").innerText(), "1");
  assert.equal(await saved(visitor), null);
  await visitor.goto(url + "#level-21");
  await visitor.locator('[data-action="level:21"].selected').waitFor();
  await checkIcon(visitor);
  assert.equal(await saved(visitor), null);
  await visitor.close();

  const page = await fresh(browser, {hash:"#level-21"});
  const go = name => btn(page, name).first().press("Enter");
  await page.locator('[data-action="level:21"].selected').waitFor();
  assert.equal(await page.locator(".rank b").innerText(), "Black I");
  assert.match(await page.locator(".next").innerText(), /Resume Level 1/);
  assert.equal(await saved(page), null);
  await page.locator(".next").click();
  assert.equal(new URL(page.url()).hash, "#level-1");
  assert.equal(await page.locator(".pin.current.selected .marker").innerText(), "1");
  assert.equal(await saved(page), null);
  for (const [width, zoom] of [[320,1],[390,1],[720,2],[768,2],[721,1],[921,1],[1024,1],[1101,1],[1440,1]]) {
    await page.setViewportSize({width, height: 890});
    await page.evaluate(n => document.documentElement.style.fontSize = (100*n)+"%", zoom);
    await go("map");
    for (let i = 0; i < 8; i++) {
      await go("belt:" + i);
      assert.equal(await page.locator(".pin").count(), 4);
      await layout(page);
    }
    await go("help");
    await layout(page);
    await page.keyboard.press("Escape");
    assert(await btn(page, "help").evaluate(el => document.activeElement === el));
    await go("character");
    await layout(page);
    await go("edit");
    await layout(page);
    await page.keyboard.press("Escape");
    await go("library");
    await layout(page);
    await page.locator(".paths summary").press("Enter");
    await layout(page);
    await go("path:U");
    await layout(page);
    await page.keyboard.press("Escape");
  }
  await go("library");
  await page.locator(".paths summary").press("Enter");
  for (const name of "FTPLAGSCRUVW") {
    await go("path:" + name);
    const ids = await page.evaluate(code => campaign.paks.filter(id => id[0] === code), name);
    const stops = await panel(page).locator(".path-stops button.text").evaluateAll(els => els.map(e => e.dataset.action));
    assert.deepEqual(stops, ids.map(id => "pak:"+id));
    const pdf = panel(page).locator('a[href$=".pdf"]');
    assert.equal(await pdf.count(), "FT".includes(name) ? 0 : 1);
    if (await pdf.count()) assert.match(await pdf.getAttribute("href"), /^\.\.\/output\/pdf\//);
    await page.keyboard.press("Escape");
  }
  const search = page.locator("#search");
  await search.fill("unlikely-to-match");
  assert.equal(await page.locator(".shelf li").count(), 0);
  await go("clear");
  await go("more");
  assert.match(await page.locator("#results p").innerText(), /^13–24/);
  await go("prev");
  for (const [n, command, level] of [[1, "unit:1",1],[27,"pak:F",1],[400, "pak:P4",4],
      [401,"pak:L1",5],[999,"unit:100",20],[1000,"pak:R8",20],
      [1001,"pak:U1",21],[1032,"unit:104",22],[1058,"pak:U8",23],
      [1099,"unit:110",24],[1100,"pak:U12",24],[1101,"pak:V1",25],[1135,"pak:V5",26],
      [1175,"unit:118",27],[1199,"pak:V12",28],[1200,"unit:120",28],
      [1201,"pak:W1",29],[1230,"pak:W4",30],[1256,"pak:W7",31],
      [1297,"pak:W12",32],[1300,"unit:130",32]]) {
    await search.fill("#" + n);
    assert.equal(await page.locator(".shelf li").count(), 1);
    assert(await btn(page.locator(".shelf"), command).isVisible());
    assert(await btn(page.locator(".shelf"), "jump:"+level).isVisible());
  }
  await go("jump:32");
  assert.equal(await page.locator(".pin.selected .marker").innerText(), "32");
  await go("library");
  await search.fill("#1200");
  await go("jump:28");
  assert.equal(await page.locator(".pin.selected .marker").innerText(), "28");
  await go("library");
  await search.fill("#1100");
  await go("jump:24");
  assert.equal(await page.locator(".pin.selected .marker").innerText(), "24");
  await go("roll");
  assert.equal(await panel(page).locator(".reading").count(), 10);
  await panel(page).locator("#stamp input").check();
  await panel(page).locator("#stamp button").press("Enter");
  assert.equal((await saved(page)).stamps.length, 1);
  assert.equal(await xp(page), 0);
  await go("close");
  await page.close();
  console.log("Eight maps, nine viewports including 200% text, eleven paths, First Class, search and side quest passed.");
}

async function legacy(browser) {
  // A complete character in the original v1 format, independent of the new catalog.
  const page = await fresh(browser, {acceptDownloads:true}, () => {
    const paks = ("F T1 P1 T2 T3 P2 T4 T5 P3 T6 T7 P4 L1 L2 L3 L4 L5 L6 L7 L8 " +
      "A1 A2 A3 A4 A5 A6 A7 A8 G1 G2 G3 G4 G5 G6 G7 G8 S1 S2 S3 S4 S5 S6 S7 S8 " +
      "C1 C2 C3 C4 C5 C6 C7 C8 R1 R2 R3 R4 R5 R6 R7 R8").split(" ");
    const trials = Array.from({length:20}, (_,i) => ({check:"party", note:"Original note " + (i+1)}));
    const save = {version:1, name:"River", role:2, paks, trials, stamps:[1,41,100]};
    localStorage.setItem("tensor.skillpaks.v1", JSON.stringify(save));
  });
  const original = await saved(page);
  assert.equal(await xp(page), 2000);
  assert.equal(await page.locator(".rank b").innerText(), "Black I");
  assert.equal(await page.locator(".pin.current .marker").innerText(), "21");
  assert.equal(await page.locator(".suggested").getAttribute("data-action"), "pak:U3");
  await btn(page,"black").click();
  assert.equal(await page.locator("#panel-title").innerText(), "Black Belt earned");
  await btn(panel(page),"character").click();
  assert.match(await page.locator(".seminar-rank").innerText(), /Black Belt earned at Level 20/);
  await page.locator(".journal-log summary").last().click();
  assert.equal(await page.locator(".journal-log .note").last().innerText(), "Original note 20");
  const [oldFile] = await Promise.all([page.waitForEvent("download"), btn(page,"export").click()]);
  const buffer = await readFile(await oldFile.path());
  assert.deepEqual(JSON.parse(buffer), original);
  // An existing Black Belt may arrive on a fresh device with only their v1 file.
  const imported = await fresh(browser);
  await btn(imported.locator("nav"), "character").click();
  await imported.locator("#save-file").setInputFiles({name:"belt.json", mimeType:"application/json", buffer});
  assert.equal(await saved(imported), null);
  await btn(imported, "replace").click();
  await imported.reload();
  await checkIcon(imported);
  assert.deepEqual(await saved(imported), original);
  assert.equal(await xp(imported), 2000);
  assert.equal(await imported.locator(".pin.current.selected .marker").innerText(), "21");
  // A seminar graduate imports a version-one character without redoing a trial.
  const graduate = {...original, stamps:[1,41,100,110],
    paks:[...original.paks, ..."U1 U2 U3 U4 U5 U6 U7 U8 U9 U10 U11 U12".split(" ")],
    trials:[...original.trials, ...[21,22,23,24].map(n => ({check:"solo", note:"Seminar " + n}))]};
  await btn(imported.locator("nav"), "character").click();
  await imported.locator("#save-file").setInputFiles({name:"seminar.json", mimeType:"application/json",
    buffer:Buffer.from(JSON.stringify(graduate))});
  assert.deepEqual(await saved(imported), original);
  await btn(imported, "replace").click();
  await imported.reload();
  assert.deepEqual(await saved(imported), graduate);
  assert.equal(await xp(imported), 2400);
  assert.equal(await imported.locator(".pin.current.selected .marker").innerText(), "25");
  assert.equal(await imported.locator(".rank b").innerText(), "Red I");
  assert.equal(await imported.locator(".land-title h1").innerText(), "The Hall of Mirrors");
  assert.match(await imported.locator(".landscape").getAttribute("alt"), /Vermilion Canyon/);
  await btn(imported, "black").click();
  assert.match(await panel(imported).innerText(), /eclipse dial/);
  await btn(panel(imported), "character").click();
  assert.match(await imported.locator(".seminar-rank").innerText(), /Level 20.*Level 24/);
  await imported.locator(".journal-log summary").last().click();
  assert.equal(await imported.locator(".journal-log .note").last().innerText(), "Seminar 24");
  await btn(imported.locator("main"), "resume").click();
  await btn(imported,"pak:V1").click();
  await btn(panel(imported),"challenge:V1").click();
  await answer(imported,-31);
  assert.equal(await xp(imported), 2425);
  assert.deepEqual(await saved(imported), {...graduate, paks:[...graduate.paks,"V1"]});
  await btn(panel(imported), "resume").click();
  // A Red graduate keeps every version-one field. No Copper trial is pre-awarded.
  const red = {...graduate, stamps:[1,41,100,110,120],
    paks:[...graduate.paks, ..."V1 V2 V3 V4 V5 V6 V7 V8 V9 V10 V11 V12".split(" ")],
    trials:[...graduate.trials, ...[25,26,27,28].map(n => ({check:"party", note:"Recovery " + n}))]};
  await btn(imported.locator("nav"), "character").click();
  await imported.locator("#save-file").setInputFiles({name:"red.json", mimeType:"application/json",
    buffer:Buffer.from(JSON.stringify(red))});
  assert.equal(await xp(imported), 2425);
  await btn(imported, "replace").click();
  await imported.reload();
  assert.deepEqual(await saved(imported), red);
  assert.equal(await xp(imported), 2800);
  assert.equal(await imported.locator(".pin.current.selected .marker").innerText(), "29");
  assert.equal(await imported.locator(".rank b").innerText(), "Copper I");
  assert.match(await imported.locator(".rank").innerText(), /0 \/ 6 stripes/);
  assert.equal(await imported.locator(".land-title h1").innerText(), "The Harbor of Bells");
  await btn(imported, "black").click();
  assert.match(await panel(imported).innerText(), /ruby prism/);
  await btn(panel(imported), "character").click();
  assert.match(await imported.locator(".seminar-rank").innerText(), /Level 20.*Level 24.*Level 28/);
  await imported.locator(".journal-log summary").last().click();
  assert.equal(await imported.locator(".journal-log .note").last().innerText(), "Recovery 28");
  await btn(imported.locator("main"), "resume").click();
  await btn(imported, "trial:29").click();
  assert.match(await panel(imported).innerText(), /trial locked/i);
  // The locked trial and the map each offer W1. Closing a dialog queues the
  // close event that removes its shortcuts, even once the dialog is hidden.
  const shortcut = btn(panel(imported), "pak:W1");
  assert(await shortcut.isVisible());
  await imported.keyboard.press("Escape");
  await shortcut.waitFor({state:"detached"});
  await btn(imported.locator(".quests"), "pak:W1").click();
  await btn(panel(imported),"challenge:W1").click();
  await answer(imported,3);
  assert.equal(await xp(imported), 2825);
  assert.deepEqual(await saved(imported), {...red, paks:[...red.paks,"W1"]});
  await imported.close();
  console.log("Level 28 save resumed at 29 with Red IV, ruby prism, XP, class, stamps and notes intact.");
  console.log("Level 24 save resumed at 25 with Black Belt, eclipse dial, XP, class, stamps and notes intact.");
  await btn(page.locator("main"),"resume").click();
  await btn(page,"pak:U1").click();
  await btn(panel(page),"challenge:U1").click();
  await answer(page,52);
  const resumed = await saved(page);
  assert.deepEqual(resumed, {...original, paks:[...original.paks,"U1"]});
  assert.equal(await xp(page), 2025);
  await page.close();
  console.log("Original Level 20 save resumed at 21 with Black Belt, XP, class, stamps and notes intact.");
}

async function saves(browser) {
  const page = await fresh(browser, {acceptDownloads: true});
  await btn(page.locator("nav"), "character").click();
  await btn(page, "edit").click();
  const nickname = '<b>River</b>';
  await page.fill("#profile input[name=name]", nickname);
  await page.check('#profile input[value="2"]');
  await page.locator("#profile .primary").click();
  assert.equal(await page.locator("h1").innerText(), nickname);
  assert.equal(await page.locator("h1 *").count(), 0);
  await btn(page.locator("main"), "resume").click();
  assert.equal(await page.locator(".suggested").getAttribute("data-action"), "pak:P1");
  await page.locator(".suggested").click();
  await btn(panel(page), "challenge:P1").click();
  await answer(page, 5);
  await btn(panel(page), "resume").click();
  await btn(page.locator("nav"), "character").click();
  const start = await saved(page);
  const [download] = await Promise.all([page.waitForEvent("download"), btn(page, "export").click()]);
  const data = await readFile(await download.path());
  assert.deepEqual(JSON.parse(data), start);
  const other = await fresh(browser);
  await btn(other.locator("nav"), "character").click();
  const upload = buffer => other.locator("#save-file").setInputFiles({name:"copy.json", mimeType:"application/json", buffer});
  await upload(Buffer.from('{"version":1,"trials":[20]}'));
  await other.locator("#io").getByText(/unable to import/i).waitFor();
  assert.equal(await saved(other), null);
  await upload(data);
  await panel(other).getByRole("button", {name:"Cancel"}).click();
  assert.equal(await saved(other), null);
  await upload(data);
  await btn(other, "replace").click();
  await other.reload();
  assert.deepEqual(await saved(other), start);
  await btn(other.locator("nav"), "character").click();
  await other.emulateMedia({media:"print"});
  assert(await other.locator(".stats").isVisible());
  assert(!(await other.locator(".saves").isVisible()));
  assert(!(await other.locator(".journal-log").isVisible()));
  await other.emulateMedia({media:"screen"});
  await btn(other, "fresh").click();
  await panel(other).getByRole("button", {name:"Cancel"}).click();
  assert.deepEqual(await saved(other), start);
  await btn(other, "fresh").click();
  await other.locator("#fresh input").check();
  await other.locator("#fresh .primary").click();
  assert.equal(await xp(other), 0);
  await other.close();
  await page.close();

  const blocked = await fresh(browser, {}, () => {
    Object.defineProperty(window, "localStorage", {get() { throw Error("Storage denied"); }});
  });
  assert(await blocked.locator("#notice").isVisible());
  await btn(blocked.locator("nav"), "character").press("Enter");
  assert(await btn(blocked, "export").isEnabled());
  await blocked.close();
  const broken = await fresh(browser, {}, () => localStorage.setItem("tensor.skillpaks.v1", "invalid"));
  assert(await broken.locator("#notice").isVisible());
  assert.equal(await broken.evaluate(() => localStorage.getItem(campaign.key)), "invalid");
  await broken.close();
  console.log("Class, safe imports, export, reload, print, denied storage and invalid saved data passed.");
}

async function entry(browser) {
  const offline = await fresh(browser, {viewport:{width:320,height:750}, javaScriptEnabled:false});
  assert.equal(await offline.locator("main ol li").count(), 3);
  assert(await offline.locator('main a[href="../curriculum.html"]').isVisible());
  await layout(offline);
  await offline.close();
  if (process.argv[4]) {
    const home = await browser.newPage();
    await home.goto(root);
    const link = home.locator('a[href="skillpaks/"]');
    assert(await link.isVisible());
    await link.click();
    assert.equal(home.url(), new URL("skillpaks/", root).href);
    // The click can finish while the deferred catalog and game are still loading.
    const map = home.locator(".landscape");
    await map.waitFor({state:"visible"});
    await map.evaluate(img => img.decode());
    assert.equal(await home.locator(".pin").count(), 4);
    await home.close();
  }
}

async function main() {
  const [deps, executablePath] = process.argv.slice(2);
  if (!deps || !executablePath) throw Error("Usage: node check_skillpaks_browser.cjs DEPENDENCY_ROOT BROWSER_EXE [COURSE_URL]");
  const {chromium} = require(resolve(deps, "node_modules/playwright"));
  const browser = await chromium.launch({executablePath});
  try {
    await entry(browser);
    await explore(browser);
    await saves(browser);
    await legacy(browser);
    await journey(browser);
    assert.deepEqual(errors, []);
    console.log("SkillPaks browser checks passed.");
  } finally {
    await browser.close();
  }
}
main().catch(e => { console.error(e); process.exitCode = 1; });
