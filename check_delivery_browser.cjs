/** Check the served edition or the extracted course at a file:/// directory URL. */
const assert = require("node:assert/strict");
const {createHash} = require("node:crypto");
const {resolve} = require("node:path");

async function checkDownload(page, site) {
  const download = page.locator("a[download]");
  const file = new URL(await download.getAttribute("href"), site);
  assert.equal(file.href, new URL("TENSOR-1300.zip", site).href);
  const guide = page.locator('a[href$="/docs/proposals/grand-unified-seminar.html"]');
  assert(await guide.isVisible());
  assert(await page.locator('a[href="synthesis-book.html"]').first().isVisible());
  const exam = await page.request.get(new URL("output/pdf/defend-the-probes.pdf", site).href);
  const proof = await page.request.get(new URL("proofs/Seminar.lean", site).href);
  assert(exam.ok() && proof.ok());
  assert.equal((await exam.body()).subarray(0,5).toString(), "%PDF-");
  assert.equal((await proof.text()).match(/^theorem /gm).length, 20);
  assert(await page.locator('a[href="recovery-book.html"]').first().isVisible());
  const recovery = await page.request.get(new URL("output/pdf/defend-the-reconstruction.pdf", site).href);
  const labs = await page.request.get(new URL("proofs/Recovery.lean", site).href);
  assert(recovery.ok() && labs.ok());
  assert.equal((await recovery.body()).subarray(0,5).toString(), "%PDF-");
  assert.equal((await labs.text()).match(/^theorem /gm).length, 49);
  assert(await page.locator('a[href="reciprocity-book.html"]').first().isVisible());
  const splitting = await page.request.get(new URL("output/pdf/defend-the-splitting-rule.pdf", site).href);
  const reciprocity = await page.request.get(new URL("proofs/Reciprocity.lean", site).href);
  assert(splitting.ok() && reciprocity.ok());
  assert.equal((await splitting.body()).subarray(0,5).toString(), "%PDF-");
  assert.equal((await reciprocity.text()).match(/^theorem /gm).length, 59);
  const name = file.pathname.split("/").pop();
  const archive = await page.request.get(file.href);
  const receipt = await page.request.get(new URL(name + ".sha256", site).href);
  assert(archive.ok() && receipt.ok());
  const digest = createHash("sha256").update(await archive.body()).digest("hex");
  assert.equal((await receipt.text()).trim(), digest + "  " + name);
  console.log(name, digest);
}

async function checkView(browser, site, width, js) {
  const page = await browser.newPage({viewport:{width, height:860}, javaScriptEnabled:js});
  const issues = [];
  page.on("pageerror", e => issues.push(e.message));
  page.on("response", r => {
    if (r.status() >= 400) issues.push([r.status(), r.url()]);
  });
  const layout = async stage => {
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), stage);
  };
  page.setDefaultTimeout(15000);
  const disk = site.startsWith("file:");
  if (disk) {
    await page.route(/^https?:/, route => {
      issues.push(["network while offline", route.request().url()]);
      return route.abort();
    });
  }
  await page.goto(disk ? new URL("index.html", site).href : site);
  assert.equal(await page.locator("[data-concept]").count(), 1300);
  await layout("home");
  if (disk) assert.equal(await page.locator("a[download]").count(), 0);
  else if (width === 390) await checkDownload(page, site);
  if (js) await page.locator("#find").fill("cofinite");
  const link = page.locator('a[href$="#cofinite-matching"]');
  assert(await link.isVisible());
  await link.press("Enter");
  await page.waitForURL("**/concepts/book-reciprocity-source.html#cofinite-matching");
  assert(await page.locator("#cofinite-matching").isVisible());
  await layout("concept");
  await page.goBack();
  await page.locator('a[href="one-curve.html"]').first().press("Enter");
  await page.waitForURL("**/one-curve.html");
  await layout("one curve");
  if (js) {
    for (const p of [7, 5]) {
      await page.locator('input[name="prime"][value="' + p + '"]').press("Space");
      assert.equal(await page.locator("#finite-x option").count(), p);
      assert.equal(await page.locator("#finite-total").innerText(), "7 grid points. The completed curve has 8 points.");
      assert((await page.locator("#finite-desc").textContent()).includes("modulo " + p + "."));
    }
  }
  await page.goBack();
  await page.locator('a[href="curriculum.html"]').first().press("Enter");
  await page.waitForURL("**/curriculum.html");
  // Volume I has the same list structure as the other books without data-terms.
  const items = "[data-lessons] ol > li";
  assert.equal(await page.locator(items).count(), 1300);
  if (js) {
    const filter = page.locator("#lesson-find");
    const results = page.locator(items + ":visible");
    await filter.fill("grand-unified-no-match");
    assert.equal(await results.count(), 0);
    for (const n of ["1","100","101","500","999","1000","1001","1099","1101","1199","1200","1201","1251","1299","1300","1100"]) {
      await filter.fill(n);
      assert(await results.count() >= 1, n);
    }
    assert.equal(await results.count(), 1);
  }
  await layout("curriculum");
  const finale = page.locator('a[href="workshop-defend-the-probes.html"]').last();
  assert(await finale.isVisible());
  await finale.press("Enter");
  await page.waitForURL("**/workshop-defend-the-probes.html");
  await layout("seminar workshop");
  assert.match(await page.locator("h1").innerText(), /two primes/i);
  await page.locator("details.compare summary").press("Enter");
  if (js) {
    await page.locator("select").last().selectOption("-52");
    assert.match(await page.locator("output").innerText(), /Correct.*−52/);
    await page.locator(".lab button").press("Enter");
    assert.match(await page.locator("output").innerText(), /Sealed/);
  } else {
    assert.match(await page.locator(".static-answer").innerText(), /Candidates 1.*Sealed/);
  }
  await page.locator('main a[href="the-second-input.html"]').press("Enter");
  await page.waitForURL("**/the-second-input.html");
  assert.match(await page.locator("h1").innerText(), /which vector/i);
  await layout("first Recovery problem");
  await page.locator('a[href="recovery-book.html#unit-111"]').press("Enter");
  await page.waitForURL("**/recovery-book.html#unit-111");
  await layout("Recovery placement");
  for (const refresher of ["minus-in-characteristic-two", "one-proof-for-every-integer-trace",
                           "workshop-defend-the-probes"]) {
    assert(await page.locator('main a[href="' + refresher + '.html"]').isVisible(), refresher);
  }
  await page.locator('a[href="workshop-what-traces-determine.html"]').last().press("Enter");
  await page.waitForURL("**/workshop-what-traces-determine.html");
  assert.match(await page.locator("h1").innerText(), /reconstruction theorem/i);
  await page.locator("details.compare summary").press("Enter");
  if (js) {
    await page.locator(".lab select").last().selectOption("1");
    assert.match(await page.locator(".lab output").innerText(), /Refuted.*fixed dimensions differ/);
    await page.locator(".lab button").press("Enter");
    assert.match(await page.locator(".lab output").innerText(), /Supported.*trivial/);
  } else {
    assert.match(await page.locator(".static-answer").innerText(), /Supported.*trivial/);
  }
  await page.locator("details.solution summary").press("Enter");
  assert(await page.locator("details.solution p").first().isVisible());
  await layout("reconstruction defense");
  await page.locator('main a[href="which-error-is-smaller.html"]').press("Enter");
  await page.waitForURL("**/which-error-is-smaller.html");
  assert.match(await page.locator("h1").innerText(), /approximation to a root/i);
  await page.locator("details.compare summary").press("Enter");
  if (js) {
    await page.locator(".lab select").last().selectOption("4");
    assert.match(await page.locator(".lab output").innerText(), /Depths 1 and 0.*first guess wins/);
    await page.locator(".lab button").press("Enter");
    assert.match(await page.locator(".lab output").innerText(), /Depths 1 and 2.*second guess wins/);
  } else {
    assert.match(await page.locator(".static-answer").innerText(), /Depths 1 and 2.*second guess wins/);
  }
  await layout("first Reciprocity problem");
  await page.locator('a[href="reciprocity-book.html#unit-121"]').press("Enter");
  await page.waitForURL("**/reciprocity-book.html#unit-121");
  for (const refresher of ["one-more-residue-digit", "invariants-after-tensoring",
                           "workshop-audit-the-artin-target"]) {
    assert(await page.locator('main a[href="' + refresher + '.html"]').isVisible(), refresher);
  }
  await layout("Reciprocity placement");
  await page.locator('a[href="workshop-defense-at-the-harbor.html"]').last().press("Enter");
  await page.waitForURL("**/workshop-defense-at-the-harbor.html");
  assert.match(await page.locator("h1").innerText(), /global splitting rule/i);
  await page.locator("details.compare summary").press("Enter");
  assert.match(await page.locator("details.compare").innerText(), /split 2 and an inert 3/);
  await page.locator("details.solution summary").press("Enter");
  assert.match(await page.locator("details.solution").innerText(), /2 and 5 are inert while 7 splits/);
  await layout("global splitting defense");
  await page.locator('main a[href="which-error-is-smaller.html"]').press("Enter");
  await page.waitForURL("**/which-error-is-smaller.html");
  await page.locator('main a[href="workshop-what-traces-determine.html"]').press("Enter");
  await page.waitForURL("**/workshop-what-traces-determine.html");
  await page.locator('main a[href="the-second-input.html"]').press("Enter");
  await page.waitForURL("**/the-second-input.html");
  await page.locator('main a[href="workshop-defend-the-probes.html"]').press("Enter");
  await page.waitForURL("**/workshop-defend-the-probes.html");
  await page.locator('main a[href="two-curves-one-archive.html"]').press("Enter");
  await page.waitForURL("**/two-curves-one-archive.html");
  await page.locator('main a[href="workshop-defend-the-quartic.html"]').press("Enter");
  await page.waitForURL("**/workshop-defend-the-quartic.html");
  assert.match(await page.locator("h1").innerText(), /quartic/i);
  await layout("return to Volume X");
  assert.deepEqual(issues, []);
  console.log(width + " px, scripts " + (js ? "on" : "off") + ", concept, curve and three defenses passed.");
  await page.close();
}

async function main() {
  const [deps, executablePath, site] = process.argv.slice(2);
  if (!deps || !executablePath || !site || !site.endsWith("/")) {
    throw Error("Usage: node check_delivery_browser.cjs DEPENDENCY_ROOT BROWSER_EXE SITE_URL/");
  }
  const {chromium} = require(resolve(deps, "node_modules/playwright"));
  const browser = await chromium.launch({executablePath});
  try {
    for (const view of [[390,true],[1250,true],[360,false]]) await checkView(browser, site, ...view);
  } finally {
    await browser.close();
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
