/** Capture the visible TENSOR search results for the optional CHARTER SEARCH check. */
const assert = require("node:assert/strict");
const {execFileSync} = require("node:child_process");
const {mkdirSync, readFileSync, writeFileSync} = require("node:fs");
const {join, resolve} = require("node:path");
const {pathToFileURL} = require("node:url");

const plan = JSON.parse(readFileSync(join(__dirname, "docs/search/plan.json"), "utf8"));
const surfaces = {
  lesson: {file:"curriculum.html", search:"#lesson-find", rows:"[data-lessons] ol > li", status:"[data-study] output"},
  concept: {file:"index.html", search:"#find", rows:"[data-concept]", status:"#matches"},
};

async function observe(page, surface, query) {
  await page.locator(surface.search).fill(query);
  const result = await page.evaluate(({surface, limit}) => {
    const rows = Array.from(document.querySelectorAll(surface.rows)).filter(el => el.getClientRects().length);
    const hits = rows.slice(0, limit).map(row => {
      const link = row.querySelector("a");
      return {id:link.getAttribute("href"), disambiguator:link.innerText.trim()};
    });
    return {query:document.querySelector(surface.search).value, total:rows.length, hits};
  }, {surface, limit:plan.window});
  const status = await page.locator(surface.status).innerText();
  const reported = status.match(/(\d+) (?:match|concept)/);
  assert(reported && Number(reported[1]) === result.total, query + ": " + status);
  return result;
}

async function main() {
  const [deps, executablePath] = process.argv.slice(2);
  if (!deps || !executablePath) throw Error("Usage: node capture_search.cjs DEPENDENCY_ROOT BROWSER_EXE");
  const git = (...args) => execFileSync("git", args, {cwd:__dirname, encoding:"utf8"}).trim();
  const revision = git("rev-parse", "HEAD");
  const sources = ["index.html", "curriculum.html", "study.js", "course.css", "study.css", "docs/search/plan.json"];
  git("diff", "--quiet", revision, "--", ...sources);
  const {chromium} = require(resolve(deps, "node_modules/playwright"));
  const browser = await chromium.launch({executablePath});
  const observations = [];
  try {
    const pages = {};
    const errors = [];
    for (const [name, surface] of Object.entries(surfaces)) {
      const page = await browser.newPage({viewport:{width:390,height:850}});
      page.on("pageerror", e => errors.push(e.message));
      await page.goto(pathToFileURL(join(__dirname, surface.file)).href);
      assert.equal(await page.locator(surface.rows).count(), 1200);
      pages[name] = page;
    }
    for (const {id, query, filters} of plan.cases) {
      const name = id.split("-")[0];
      assert(Object.hasOwn(surfaces, name), id);
      assert(!filters, "The course has no facet controls");
      const result = await observe(pages[name], surfaces[name], query);
      observations.push({id, ...result});
      console.log(id, result.total, result.hits[0]?.id ?? "(empty)");
    }
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
  git("diff", "--quiet", revision, "--", ...sources);
  const out = join(__dirname, ".local/search");
  mkdirSync(out, {recursive:true});
  const capture = {schema:"charter.search-results.v1", revision,
    command:"node capture_search.cjs DEPENDENCY_ROOT BROWSER_EXE", cases:observations};
  writeFileSync(join(out, "results.json"), JSON.stringify(capture, null, 2) + "\n");
}

main().catch(error => { console.error(error); process.exitCode = 1; });
