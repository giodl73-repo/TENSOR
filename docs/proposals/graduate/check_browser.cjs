/** Verify the graduate proposal offline. Same two arguments as check_skillpaks_browser.cjs. */
"use strict";
const assert = require("node:assert/strict");
const {readFile} = require("node:fs/promises");
const {resolve} = require("node:path");
const {pathToFileURL} = require("node:url");
const plan = require("./plan.json");
const url = pathToFileURL(resolve(__dirname, "index.html")).href;
const errors = [];

async function fresh(browser, width, javaScriptEnabled = true, hash = "") {
  const p = await browser.newPage({viewport:{width,height:850},javaScriptEnabled,offline:true});
  p.setDefaultTimeout(5500);
  p.on("pageerror", e => errors.push(e.message));
  p.on("request", r => { if (/^https?:/.test(r.url())) errors.push(r.url()); });
  await p.goto(url + hash);
  return p;
}

async function fit(p) {
  const overflow = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  assert.ok(overflow <= 1,"Horizontal overflow at " + p.viewportSize().width + "px by " + overflow);
}

async function saved(p,button,name) {
  const [file] = await Promise.all([p.waitForEvent("download"),p.click(button)]);
  assert.equal(file.suggestedFilename(),name);
  const data = await readFile(await file.path(),"utf8");
  await file.delete();
  return data;
}

async function results(p,amount) {
  assert.equal(await p.locator(".lesson:not([hidden])").count(),amount);
  assert.ok((await p.textContent("#count")).startsWith(amount + " lesson"));
}

async function desktop(browser) {
  const p = await fresh(browser,1280);
  await results(p,900);
  assert.equal(await p.locator(".revisit a").count(),36);
  const live = p.locator("a.live-lesson");
  const urls = await live.evaluateAll(els => els.map(el => el.href));
  assert.equal(urls.length,200);
  assert.equal(new Set(urls).size,200);
  assert.ok(urls[100].endsWith("/which-error-is-smaller.html"));
  assert.ok(urls[199].endsWith("/workshop-defense-at-the-harbor.html"));
  assert.equal(await p.locator("#lesson-1301 .live-lesson").count(),0);
  assert.equal(await p.locator(".primer p a").count(),27);
  await p.focus("#slider");
  await p.keyboard.press("Home");
  for (let n = 24; n <= 60; n++) {
    const b = plan.belts.find(b => b.first <= n && n <= b.last) || {color:"Black",first:21,last:24};
    const earned = n-b.first+1;
    assert.equal(await p.locator("#rank").textContent(),
      b.color+" "+["","I","II","III","IV","V","VI","VII","VIII"][earned]);
    assert.equal(await p.textContent("#rank-text"),earned + " of " + (b.last-b.first+1) + " stripes");
    assert.equal(await p.locator("#bands rect").count(),earned);
    assert.equal(await p.textContent("#score"),(n*100).toLocaleString("en-US")+" XP");
    assert.equal(await p.getAttribute("#unlock","href"),n===60 ? "#defense" : "#level-"+(n+1));
    if (n < 60) await p.keyboard.press("ArrowRight");
  }
  assert.ok(await p.isDisabled("#next"));
  await p.click("#prev");
  await p.click("#next");
  await p.click("#unlock");
  assert.ok(p.url().endsWith("#defense"));
  await p.click(".finale .closing:first-of-type > summary");
  await p.click(".closing details summary");
  assert.match(await p.innerText(".closing details p"),/1 \+ 2T \+ 5T² and 1 \+ 7T²/);
  await p.click(".finale .closing:last-of-type > summary");
  assert.equal(await p.locator(".closing:last-of-type > p:visible").count(),3);
  await p.click("a[href='#rules']");
  await p.waitForSelector("#rules[open]");
  await p.click("#opening > summary");
  for (const [x,y] of [[0,1],[2,0],[0,-1]]) {
    await p.selectOption("#vector",x+","+y);
    await p.focus("#turns");
    await p.keyboard.press("Home");
    for (let n=0;n<=5;n++) {
      if (n>0) await p.keyboard.press("ArrowRight");
      assert.equal(await p.inputValue("#guess"),"");
      await p.fill("#guess",String(x+y*n));
      await p.press("#guess","Enter");
      assert.match(await p.textContent("#feedback"),/^Correct/);
      assert.ok((await p.textContent("#readout")).includes("ends at ("+(x+y*n)+", "+y+")"));
      assert.equal(await p.getAttribute("#trajectory circle:last-child","cx"),String(220+(x+y*n)*36));
      await p.focus("#turns");
    }
  }
  await p.fill("#guess","1");
  await p.click("#lab button");
  assert.match(await p.textContent("#feedback"),/^Check/);
  await p.click(".source summary");
  assert.equal(await saved(p,"#lean-download","Shear.lean"),
               (await readFile(resolve(__dirname,"Shear.lean"),"utf8")).replace(/\r\n/g,"\n"));
  const csv = await saved(p,"#export","TENSOR-1101-2000.csv");
  const lines = csv.trimEnd().split("\r\n");
  assert.ok(csv.startsWith('\uFEFF"Lesson"'));
  assert.equal(lines.length,901);
  for (const l of plan.levels) for (const u of l.units) {
    for (const [i,lesson] of u.lessons.entries()) {
      const n = 10*u.unit-9+i;
      const line = lines[n-1100];
      assert.ok(line.startsWith('"'+n+'",'));
      assert.ok(line.includes('"'+lesson.slice(2).replace(/"/g,'""')+'"'));
      assert.ok(line.endsWith('"'+l.trial.replace(/"/g,'""')+'"'));
    }
  }
  await p.check("#short");
  await results(p,432);
  for (const [key,n] of [["M",216],["L",130],["R",86]]) {
    await p.selectOption("#track",key);
    await results(p,n);
  }
  await p.click("button[type=reset]");
  await p.check("#workshop");
  await results(p,90);
  await p.click("button[type=reset]");
  for (const [term,n] of [["L28",20],["Level 48",30],["#1101",1],["1101–1200",100],
                         ["2000",1],["1100",0],["2001",0]]) {
    await p.fill("#query",term);
    await results(p,n);
  }
  assert.ok(await p.isDisabled("#export"));
  await p.click("#again");
  await results(p,900);
  for (const term of ["etale","Satake","gln","openai/math"]) {
    await p.fill("#query",term);
    assert.ok(await p.locator(".lesson:visible").count());
  }
  await p.fill("#query","2000");
  const end = await saved(p,"#export","TENSOR-lesson-selection.csv");
  assert.equal(end.trimEnd().split("\r\n").length,2);
  assert.ok(end.includes('"2000","20"'));
  await p.click("button[type=reset]");
  for (const book of plan.books.keys()) {
    await p.selectOption("#book",String(12+book));
    await results(p,100);
  }
  await p.click("button[type=reset]");
  for (const l of plan.levels) {
    await p.selectOption("#level",String(l.number));
    await results(p,l.units.length*10);
    const current = p.locator("#level-"+l.number+"[open]");
    assert.equal(await current.locator(".stripes .earned").count(),
      l.number - plan.belts.find(b => l.number>=b.first && l.number<=b.last).first+1);
    assert.deepEqual(await current.locator(".paks a").allTextContents(),
      l.paks.flatMap(pk=>pk.readings.map(String)));
  }
  for (const [i, b] of plan.belts.entries()) {
    await p.click('[data-belt="'+b.color+'"]');
    await p.waitForFunction(c => document.getElementById("belt").value===c,b.color);
    await results(p,[100,140,160,200,150,150][i]);
  }
  await p.click("button[type=reset]");
  await p.click("#expand");
  assert.equal(await p.locator(".lesson:visible").count(),900);
  await fit(p);
  await p.click("#expand");
  assert.equal(await p.locator(".lesson:visible").count(),0);
  assert.equal(await p.evaluate(()=>localStorage.length),0);
  await p.close();
  console.log("18 shear cases, a negative answer, 37 completed-level previews, 36 levels, 6 belts, 9 volumes, filters, CSV and Lean downloads OK.");
}

async function phone(browser) {
  const p = await fresh(browser,390,true,"#lesson-2000");
  await p.waitForSelector("#lesson-2000");
  await fit(p);
  assert.equal(await p.evaluate(()=>document.activeElement.id),"lesson-2000");
  await p.fill("#query","1103");
  await p.click('#level-25 a[href="#lesson-1101"]');
  await p.waitForSelector("#lesson-1101");
  await results(p,900);
  await p.focus("#level-25 summary");
  await p.keyboard.press("Enter");
  assert.equal(await p.locator("#level-25[open]").count(),0);
  await p.keyboard.press("Space");
  await p.waitForSelector("#lesson-1101");
  await p.evaluate(()=>{
    for (const d of document.querySelectorAll("details")) d.open=true;
  });
  for (const width of [320,390,640,768,1024,1200]) {
    await p.setViewportSize({width,height:810});
    for (const size of ["100%","150%","200%"]) {
      await p.evaluate(s => {document.documentElement.style.fontSize=s;},size);
      await fit(p);
    }
  }
  await p.close();
  const plain = await fresh(browser,360,false);
  await plain.click("#level-60 summary");
  await plain.waitForSelector("#lesson-2000");
  assert.equal(await plain.locator(".lesson").count(),900);
  assert.equal(await plain.locator(".tools:visible").count(),0);
  await fit(plain);
  await plain.close();
  console.log("Direct links, returning from filtered results, keyboard, narrow screens, large text and script-free reading OK.");
}

(async () => {
  const [deps,executablePath] = process.argv.slice(2);
  const {chromium} = require(resolve(deps,"node_modules/playwright"));
  const browser = await chromium.launch({executablePath,headless:true});
  try {
    await desktop(browser);
    await phone(browser);
    assert.deepEqual(errors,[]);
    console.log("No external page requests, script errors or campaign saves.");
  } finally {await browser.close();}
})().catch(e => {console.error(e);process.exitCode=1;});
