/** Exercise the oral companion to lessons 1001–1010, including the student print view. */
const assert = require("node:assert/strict");
const {join, resolve} = require("node:path");
const {pathToFileURL} = require("node:url");

function curve(p, scale) {
  const points = [];
  for (let x = 0; x < p; x++) {
    for (let y = 0; y < p; y++) {
      if ((y*y - x*x*x + scale*x) % p === 0) points.push([x, y]);
    }
  }
  const a = p - points.length;
  // check_seminar.py also counts these extensions directly.
  return {points, counts:[points.length + 1, (p+1)**2 - a*a, p**3 + 1 - a**3 + 3*p*a]};
}

async function checkPlots(page, prime) {
  const input = page.locator('input[value="' + prime + '"]');
  await input.press("Space");
  assert(await input.isChecked());
  const curves = [curve(prime, 1), curve(prime, 121)];
  for (const [j, data] of curves.entries()) {
    const fig = page.locator("figure").nth(j);
    assert.equal(await fig.locator(".numbers b").innerText(), data.counts[0] + " points");
    const dots = await fig.locator("circle,rect").evaluateAll((nodes, p) => nodes.map(node => {
      const {x,y,width,height} = node.getBBox();
      return [0 + Math.round((x + width/2 - 45) * (p-1)/173),
              0 + Math.round((190 - y - height/2) * (p-1)/173)];
    }), prime);
    assert.deepEqual(dots, data.points);
  }
  await page.locator("#reveal summary").press("Enter");
  assert(await page.locator("#counts").isVisible());
  for (let k = 0; k < 3; k++) {
    const row = await page.locator("#counts tr").nth(k).locator("th,td").allInnerTexts();
    const [a,b] = curves.map(c => c.counts[k]);
    assert.deepEqual(row.map(x => Number(x.replaceAll(",", "").replace("−", "-"))),
                     [prime**(k+1), a, b, a-b]);
  }
}

async function layout(page) {
  const overflow = await page.evaluate(() => {
    const problems = document.documentElement.scrollWidth > innerWidth + 1 ? ["page"] : [];
    for (const el of document.querySelectorAll("p,button,table,.tablebox,summary,figcaption,span,h1,h2,h3,legend,fieldset,a,.reads")) {
      if (el.clientWidth && el.scrollWidth > el.clientWidth + 2) problems.push(el.outerHTML.slice(0,90));
    }
    return problems;
  });
  assert.deepEqual(overflow, []);
}

async function checkView(browser, url, width, js, scale) {
  const page = await browser.newPage({viewport:{width,height:880}, javaScriptEnabled:js});
  page.setDefaultTimeout(8000);
  const errors = [];
  page.on("pageerror", e => errors.push(e.message));
  page.on("requestfailed", r => errors.push(r.url()));
  await page.goto(url);
  if (scale !== 1) await page.evaluate(n => document.documentElement.style.fontSize = 100*n + "%", scale);
  assert.equal(await page.locator(".meeting").count(), 10);
  assert.equal(await page.locator(".reads a").count(), 20);
  const lessons = page.locator(".meeting .eyebrow a");
  assert.deepEqual(await lessons.allTextContents(), Array.from({length:10}, (_,i) => "Lesson " + (1001+i)));
  assert.equal(await page.locator("figure").count(), 2);
  await layout(page);
  if (js) {
    for (const prime of [5,7,17,13]) {
      await checkPlots(page, prime);
      await layout(page);
    }
    await page.locator("#reset").press("Enter");
    assert(await page.locator('input[value="5"]').isChecked());
    await page.locator("#expand").press("Enter");
    assert.equal(await page.locator(".task[open]").count(), 10);
    assert.equal(await page.locator(".key[open]").count(), 0);
  } else {
    assert(!(await page.locator("#controls").isVisible()));
    for (const el of await page.locator(".task>summary").all()) await el.press("Enter");
  }
  for (const el of await page.locator(".paper>summary,.key>summary,.clue>summary").all()) await el.press("Enter");
  assert(await page.locator(".clue p").isVisible());
  for (const key of await page.locator(".key>div").all()) assert(await key.isVisible());
  await layout(page);
  if (js && width === 1250) {
    await page.evaluate(() => { window.print = () => { window.hadPrint = true; }; });
    await page.locator("#print").click();
    assert(await page.evaluate(() => window.hadPrint));
    await page.emulateMedia({media:"print"});
    for (const el of ["#plan","#lab",".clue",".marking","footer"]) assert(!(await page.locator(el).isVisible()), el);
    assert(await page.locator("ol.questions").isVisible());
    await page.evaluate(() => dispatchEvent(new Event("afterprint")));
    await page.emulateMedia({media:"screen"});
    assert(await page.locator(".marking").isVisible());
  }
  await page.locator(".reads a").first().click();
  await page.waitForURL("**/one-curve.html");
  await page.waitForLoadState("load");
  assert.deepEqual(errors, []);
  await page.close();
  console.log(width + " px, scripts " + (js ? "on" : "off") + ", text " + scale * 100 + "% passed.");
}

async function main() {
  const [deps, executablePath, site] = process.argv.slice(2);
  if (!deps || !executablePath) throw Error("Usage: node check_seminar_browser.cjs DEPENDENCY_ROOT BROWSER_EXE [SITE_URL]");
  const {chromium} = require(resolve(deps, "node_modules/playwright"));
  const guide = "docs/proposals/grand-unified-seminar.html";
  const url = site ? new URL(guide, site).href : pathToFileURL(join(__dirname, guide)).href;
  const browser = await chromium.launch({executablePath});
  try {
    for (const view of [[1250,true,1],[360,true,1],[320,false,1],[720,true,2],[375,false,1],[1280,false,1]]) {
      await checkView(browser, url, ...view);
    }
  } finally {
    await browser.close();
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
