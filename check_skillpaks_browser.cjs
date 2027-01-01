/** Play all 20 levels in a fresh browser profile. Use the course Playwright installation. */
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

async function fresh(browser, options = {}, prepare) {
  const page = await browser.newPage({viewport: {width: 1280, height: 900}, reducedMotion: "reduce", ...options});
  page.setDefaultTimeout(7000);
  page.on("pageerror", e => errors.push(e.message));
  page.on("requestfailed", request => errors.push(request.url()));
  page.on("response", response => { if (response.status() >= 400) errors.push(response.url()); });
  if (prepare) await page.addInitScript(prepare);
  await page.goto(url);
  return page;
}

async function layout(page) {
  const issues = await page.evaluate(async () => {
    const bad = [];
    if (document.documentElement.scrollWidth > innerWidth + 1) bad.push("body");
    for (const img of document.images) await img.decode();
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
        expect(g.xp(visited) === n*100 && g.stripes(visited, g.region(n)) === (i%4)+1, "stripe " + n);
      }
      expect(g.belt(visited) === "Black", "Black Belt");
    }
    const start = g.blank();
    expect(g.pass(start, "R8", key("R8")) === start, "practice in the future");
    expect(g.correct(-2, "−2") && !g.correct(0, " ") && !g.correct(1, "1e0"), "integer input");
    for (const data of [null, {}, {...start, paks:["F","F"]}, {...start, paks:["R8"]},
      {...start, trials:[{check:"solo",note:""}]}, {...start, stamps:[101]}, {...start, name:3}]) {
      let failed = false;
      try { g.restore(data); } catch { failed = true; }
      expect(failed, "invalid save");
    }
    let explorer = start;
    for (let i = 0; i < 100; i++) {
      const {unit, face} = g.detour(explorer, 1, () => (i%20)/20+.01);
      expect(face === i%20+1 && !!g.die[face-1], "d20");
      explorer = g.stamp(explorer, unit);
      expect(g.stamp(explorer, unit) === explorer, "duplicate stamp");
    }
    expect(explorer.stamps.length === 100 && g.xp(explorer) === 0, "side quests");
    return errors;
  });
  assert.deepEqual(result, []);
  console.log("All class recommendations, gates, 100 stamps and invalid-save controls passed.");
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
  const icon = page.locator('link[rel="icon"]');
  await icon.evaluate(async link => {
    const image = new Image();
    image.src = link.href;
    await image.decode();
  });
  await model(page);
  const {levels, keys, exams} = await page.evaluate(() => ({
    levels: course.levels, keys:Object.fromEntries(Object.entries(encounters).map(([id, c]) => [id, c[1]])),
    exams: trials.map(t => t[4])
  }));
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
      await answer(page, keys[id], {wrong:id === "F" || id === "T4", party:n%2 === 0});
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
    await answer(page, exams[i], {wrong:n === 1, note, party:n%2 === 1});
    const state = await saved(page);
    assert.equal(state.trials[i].note, note);
    assert.equal(state.trials[i].check, n%2 ? "party" : "solo");
    assert.equal(state.paks.length, n*3);
    if (n%4 === 0) {
      const belt = ["Gold", "Green", "Blue", "Purple", "Black"][n/4-1];
      assert.equal(await page.locator("#panel-title").textContent(), belt + " Belt earned!");
      console.log("Graduated at level " + n + " to " + belt + " · " + await xp(page) + " XP.");
    }
    if (n === 20) {
      assert.equal(await panel(page).locator("a").getAttribute("href"), "../docs/proposals/grand-unified-seminar.html");
      await btn(panel(page), "character").click();
    } else {
      await btn(panel(page), "resume").press("Enter");
      assert.equal(await page.locator(".pin.selected .marker").innerText(), String(n+1));
    }
  }
  assert.equal(await page.locator(".journal-log details").count(), 20);
  assert.equal(await page.locator(".note b").count(), 0, "Notes are text");
  assert.equal(await page.evaluate(key => localStorage.getItem(key), readKey), "1");
  await page.reload();
  assert.equal(await xp(page), 2000);
  await btn(page, "trial:20").click();
  await btn(panel(page), "replay:20").click();
  await answer(page, exams[19], {practice:true});
  assert.equal(await xp(page), 2000);
  await page.close();
}

async function explore(browser) {
  const page = await fresh(browser);
  const go = name => btn(page, name).first().press("Enter");
  for (const [width, zoom] of [[320,1],[390,1],[720,2],[768,2],[1024,1],[1440,1]]) {
    await page.setViewportSize({width, height: 890});
    await page.evaluate(n => document.documentElement.style.fontSize = (100*n)+"%", zoom);
    await go("map");
    for (let i = 0; i < 5; i++) {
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
    await go("path:R");
    await layout(page);
    await page.keyboard.press("Escape");
  }
  await go("library");
  await page.locator(".paths summary").press("Enter");
  for (const name of "FTPLAGSCR") {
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
      [401,"pak:L1",5],[999,"unit:100",20],[1000,"pak:R8",20]]) {
    await search.fill("#" + n);
    assert.equal(await page.locator(".shelf li").count(), 1);
    assert(await btn(page.locator(".shelf"), command).isVisible());
    assert(await btn(page.locator(".shelf"), "jump:"+level).isVisible());
  }
  await go("jump:20");
  assert.equal(await page.locator(".pin.selected .marker").innerText(), "20");
  await go("roll");
  assert.equal(await panel(page).locator(".reading").count(), 10);
  await panel(page).locator("#stamp input").check();
  await panel(page).locator("#stamp button").press("Enter");
  assert.equal((await saved(page)).stamps.length, 1);
  assert.equal(await xp(page), 0);
  await go("close");
  await page.close();
  console.log("Five maps, six viewports including 200% text, eight paths, First Class, search and side quest passed.");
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
    await journey(browser);
    assert.deepEqual(errors, []);
    console.log("SkillPaks browser checks passed.");
  } finally {
    await browser.close();
  }
}
main().catch(e => { console.error(e); process.exitCode = 1; });
