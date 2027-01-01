/** Exercise the study guides and the advanced books with Playwright, using only local files. */
const assert = require("node:assert/strict");
const {readFileSync} = require("node:fs");
const {join, resolve, relative, isAbsolute, sep} = require("node:path");

// A numeric address avoids repeated host lookups. The test intercepts every request.
const origin = "http://127.0.0.1:18858/";
const metadata = JSON.parse(readFileSync(join(__dirname, "study-routes.json"), "utf8"));

async function freshPage(browser, width, javaScriptEnabled, errors) {
  const page = await browser.newPage({viewport:{width, height:890}, javaScriptEnabled});
  page.setDefaultTimeout(6000);
  page.on("pageerror", err => errors.push(err.message));
  // A single intercepted origin gives every guide the same isolated progress store.
  await page.route("**/*", async route => {
    const url = new URL(route.request().url());
    if (url.origin + "/" !== origin) return route.abort();
    const file = resolve(__dirname, "." + decodeURIComponent(url.pathname));
    const rel = relative(__dirname, file);
    if (isAbsolute(rel) || rel.startsWith(".." + sep)) return route.abort();
    if (rel === "favicon.ico") return route.fulfill({status:204});
    return route.fulfill({path:file});
  });
  return page;
}

async function followPath(page, path, js) {
  const track = "#" + path.id.replace(/-path$/, "-track");
  const numbers = path.stops.flatMap(s => s.lessons);
  await page.goto(origin + path.id + ".html");
  const list = page.locator("[data-lessons] ol li");
  assert.equal(await list.count(), numbers.length);
  await list.locator("a").first().click();
  for (const [i, n] of numbers.entries()) {
    const header = page.locator(track);
    await header.waitFor();
    assert((await header.innerText()).includes((i+1) + " of " + numbers.length), path.id + " " + n);
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth+1), "width at " + n);
    const footer = page.locator("main .tensor-track");
    if (js) await footer.locator("input").check();
    if (i+1 < numbers.length) {
      const next = (js ? footer : header).locator("a[aria-label^=Next]");
      assert.equal(await next.innerText(), "Next · " + numbers[i+1]);
      await next.click();
    }
  }
  await page.locator(track + " a").first().click();
  await page.waitForURL(origin + path.id + ".html#stage-" + path.stops.length);
  if (js) {
    assert.equal(await list.locator("input:checked").count(), numbers.length);
    // Check that the main course recognizes a completion made on this shorter path.
    await page.goto(origin + "curriculum.html");
    for (const n of [numbers[0], numbers.at(-1)]) {
      await page.locator("#lesson-find").fill(String(n));
      const match = page.locator("[data-lessons] li:visible");
      assert.equal(await match.count(), 1);
      assert(await match.locator("input").isChecked());
    }
  }
}

function layoutProblems() {
  const problems = [];
  if (document.documentElement.scrollWidth > innerWidth+1) problems.push("page overflow");
  const formula = document.querySelector("main .math");
  const math = formula.querySelector("math");
  if (!math || math.scrollWidth > formula.clientWidth+1) problems.push("equation width");
  if (math && parseFloat(getComputedStyle(math).fontSize)<15) problems.push("small math");
  const svgs = document.querySelectorAll("main svg");
  if (svgs.length<2) problems.push("missing comparison");
  for (const svg of svgs) {
    const frame = svg.viewBox.baseVal, seen = [];
    if (svg.clientWidth<210 || !svg.getAttribute("aria-label")) problems.push("diagram size or label");
    for (const text of svg.querySelectorAll("text")) {
      const box = text.getBBox();
      if (box.x < -1 || box.y < -1 || box.x+box.width > frame.width+1 || box.y+box.height > frame.height+1)
        problems.push("label clipped at " + text.textContent);
      if (seen.some(b => box.x+1 < b.x+b.width && b.x+1 < box.x+box.width &&
          box.y+1 < b.y+b.height && b.y+1 < box.y+box.height))
        problems.push("label overlap at " + text.textContent);
      seen.push(box);
    }
  }
  return problems;
}

async function checkBook(page, width, errors, file, first) {
  await page.goto(origin + file);
  const list = page.locator("[data-lessons] li a");
  const hrefs = await list.evaluateAll(items => items.map(a => a.href));
  assert.equal(hrefs.length, 100);
  assert.equal(new Set(hrefs).size, 100);
  await page.locator("#lesson-find").fill(String(first+99));
  assert.equal(await page.locator("[data-lessons] li:visible").count(), 1);
  await page.locator("[data-next]").click();
  assert.equal(page.url(), hrefs.at(-1));
  for (const [i,url] of hrefs.entries()) {
    await page.goto(url);
    assert.equal(await page.locator("main details[open]").count(), 0, url);
    const concept = page.locator("main .premise a");
    assert(await concept.isVisible(), url);
    await concept.click();
    const card = page.locator("article:target");
    assert(await card.locator(".illustration").isVisible(), url);
    assert((await card.locator("a").innerText()).includes("· " + (i+first) + " ·"), url);
    await card.locator("a").click();
    await page.waitForURL(url);
    assert.equal(await page.locator(".tensor-track:visible").count(), 0, url);
    for (const kind of ["compare","hint","solution"]) {
      await page.locator("details."+kind+" summary").focus();
      await page.keyboard.press("Enter");
    }
    assert.equal(await page.locator("main details[open]").count(), 3, url);
    for (const problem of await page.evaluate(layoutProblems)) errors.push([width, i+first, problem]);
  }
  console.log(width + " px · " + hrefs.length + " lessons from " + first + ", visible concept links and keyboard reveals");
}

async function main() {
  const [folio, executablePath] = process.argv.slice(2);
  if (!folio || !executablePath) throw Error("Usage: node check_study_browser.cjs FOLIO_CHECKOUT BROWSER_EXE");
  const {chromium} = require(resolve(folio, "node_modules/playwright"));
  const browser = await chromium.launch({executablePath});
  const errors = [];
  const paths = Object.values(metadata).filter(entry => entry.stops);
  const books = ["proof-book.html", "correspondence-book.html", "local-global-book.html",
                 "geometry-book.html",
                 "spectra-book.html",
                 "convolution-book.html",
                 "research-book.html", "synthesis-book.html", "recovery-book.html",
                 "reciprocity-book.html"];
  const size = 100 + metadata.units.length * 10;
  assert.equal(books.length * 100, size - 300);
  try {
    for (const js of [true,false]) {
      const page = await freshPage(browser, 375, js, errors);
      for (const path of paths) await followPath(page, path, js);
      await page.goto(origin + "index.html#unifying-theory");
      await page.locator('#unifying-theory a[href="openai-math.html"]').click();
      assert.equal(await page.locator("#scope .row").count(), 11);
      const example = page.locator("#five details").first();
      await example.locator("summary").focus();
      await page.keyboard.press("Enter");
      assert((await example.innerText()).includes("predict 27"));
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
      await page.locator('#five a[href="frobenius.html"]').click();
      await page.locator('main a[href="openai-math.html#five"]').click();
      assert.equal(page.url(), origin + "openai-math.html#five");
      await page.locator('a[href="#return"]').click();
      const returns = page.locator("#return details");
      assert.equal(await returns.count(), 5);
      await returns.last().locator("summary").press("Enter");
      await returns.last().locator('a[href="workshop-defend-the-quartic.html"]').click();
      assert.equal(page.url(), origin + "workshop-defend-the-quartic.html");
      await page.locator('main a[href="two-curves-one-archive.html"]').press("Enter");
      assert.equal(page.url(), origin + "two-curves-one-archive.html");
      await page.locator('main a[href="workshop-defend-the-quartic.html"]').press("Enter");
      assert.equal(page.url(), origin + "workshop-defend-the-quartic.html");
      await page.locator('main a[href="twelve-pairs-over-five.html"]').press("Enter");
      assert.equal(page.url(), origin + "twelve-pairs-over-five.html");
      await page.goto(origin + "workshop-defend-the-probes.html");
      await page.locator('main a[href="the-second-input.html"]').press("Enter");
      assert.equal(page.url(), origin + "the-second-input.html");
      await page.locator('main a[href="workshop-defend-the-probes.html"]').press("Enter");
      assert.equal(page.url(), origin + "workshop-defend-the-probes.html");
      await page.locator('main a[href="two-curves-one-archive.html"]').press("Enter");
      assert.equal(page.url(), origin + "two-curves-one-archive.html");
      await page.goto(origin + "teach-the-dictionary.html");
      await page.locator('main a[href="seven-columns.html"]').click();
      assert.equal(page.url(), origin + "seven-columns.html");
      await page.goto(origin + "workshop-prove-the-prime-match.html");
      await page.locator('main a[href="five-breaks-the-pair.html"]').click();
      assert.equal(page.url(), origin + "five-breaks-the-pair.html");
      await page.goto(origin + "workshop-a-family-of-matches.html");
      await page.locator('main a[href="two-zeros-two-fibers.html"]').click();
      assert.equal(page.url(), origin + "two-zeros-two-fibers.html");
      await page.goto(origin + "a-central-value-defense.html");
      await page.locator('main a[href="where-x-stops-working.html"]').click();
      assert.equal(page.url(), origin + "where-x-stops-working.html");
      await page.goto(origin + "workshop-delete-a-setting.html");
      await page.locator('main a[href="two-scales-at-seven.html"]').click();
      assert.equal(page.url(), origin + "two-scales-at-seven.html");
      await page.goto(origin + "workshop-defend-the-spectrum.html");
      await page.locator('main a[href="a-line-of-intermediate-lattices.html"]').click();
      assert.equal(page.url(), origin + "a-line-of-intermediate-lattices.html");
      await page.goto(origin + "workshop-defend-the-three-legs.html");
      await page.locator('main a[href="twelve-pairs-over-five.html"]').click();
      assert.equal(page.url(), origin + "twelve-pairs-over-five.html");
      await page.goto(origin + "index.html#concepts");
      assert.equal(await page.locator("[data-concept]").count(), size);
      if (js) {
        await page.locator('input[type="search"]').fill("cofinite");
        assert(await page.locator('a[href$="#cofinite-matching"]').isVisible());
      }
      console.log(paths.length + " paths and " + size + " concepts with JavaScript " + (js ? "on" : "off"));
      await page.close();
    }
    for (const width of [360,1250]) {
      const page = await freshPage(browser, width, true, errors);
      for (const [i, file] of books.entries()) {
        await checkBook(page, width, errors, file, 301 + 100*i);
      }
      await page.close();
    }
  } finally {
    await browser.close();
  }
  assert.deepEqual(errors.slice(0,10), []);
}

main().catch(error => { console.error(error); process.exitCode = 1; });
