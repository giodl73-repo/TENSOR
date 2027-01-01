(() => {
  "use strict";
  const one = (s, root = document) => root.querySelector(s);
  const all = (s, root = document) => Array.from(root.querySelectorAll(s));
  const byId = id => document.getElementById(id);
  const regions = all(".region");
  const colors = {Black:"#394647", Red:"#db4138", Copper:"#c77640", Teal:"#14948b",
                  Amber:"#e4a128", Indigo:"#7064c4", Platinum:"#b8c6d2"};
  const roman = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII"];
  const slider = byId("slider");
  function preview(n) {
    const card = regions.find(el => n >= +el.dataset.first && n <= +el.dataset.last);
    const color = card ? card.dataset.belt : "Black";
    const start = card ? +card.dataset.first : 21;
    const total = (card ? +card.dataset.last : 24) - start + 1;
    const stripe = n - start + 1;
    slider.value = String(n);
    byId("done").textContent = n;
    byId("rank").textContent = color + " " + roman[stripe];
    byId("rank-text").textContent = stripe + " of " + total + " stripes";
    byId("score").textContent = (n*100).toLocaleString("en-US") + " XP";
    byId("preview").style.setProperty("--thread", colors[color]);
    slider.setAttribute("aria-valuetext", "Level " + n + " complete, " + color + ", " + byId("rank-text").textContent);
    const bands = byId("bands");
    bands.replaceChildren();
    for (let i = 0; i < stripe; i++) {
      const mark = document.createElementNS("http://www.w3.org/2000/svg", "rect");
      mark.setAttribute("x", -i*12);
      mark.setAttribute("width", "8");
      mark.setAttribute("height", "38");
      if (color === "Platinum" || color === "Amber") mark.setAttribute("fill", "#233839");
      bands.append(mark);
    }
    byId("prev").disabled = n === 24;
    byId("next").disabled = n === 60;
    byId("unlock").href = n === 60 ? "#defense" : "#level-" + (n+1);
    byId("unlock").textContent = n === 60 ? "Defense checklist →" : "Next · Level " + (n+1) + " →";
  }
  slider.oninput = () => preview(+slider.value);
  byId("prev").onclick = () => preview(+slider.value - 1);
  byId("next").onclick = () => preview(+slider.value + 1);
  byId("rank").setAttribute("aria-live", "polite");
  preview(25);
  one(".sim").hidden = byId("simulation-note").hidden = false;

  // A finite coordinate experiment. The proof for every natural exponent is in Shear.lean.
  const plot = (tag, attributes) => {
    const item = document.createElementNS("http://www.w3.org/2000/svg",tag);
    for (const [k,v] of Object.entries(attributes)) item.setAttribute(k,v);
    return item;
  };
  const xAt = x => 220 + x*36, yAt = y => 100 - y*54;
  for (let i=-5;i<=5;i++) {
    const x = xAt(i);
    const mark = plot("text",{x,y:126});
    mark.textContent = i;
    byId("ticks").append(plot("path",{d:"M"+x+" 96v8",stroke:"#52736a"}),mark);
  }
  function tryShear(reveal = false) {
    const [x,y] = byId("vector").value.split(",").map(Number);
    const n = +byId("turns").value;
    const answer = x+n*y;
    byId("steps").textContent = n;
    byId("origin").setAttribute("cx",xAt(x));
    byId("origin").setAttribute("cy",yAt(y));
    const route = byId("trajectory");
    route.replaceChildren();
    const caption = "The identity stays at ("+x+", "+y+"). ";
    let message = caption+"Check your prediction to see the shear.";
    const status = byId("feedback");
    if (reveal) {
      const correct = byId("guess").valueAsNumber === answer;
      route.append(plot("line",{x1:xAt(x),x2:xAt(answer),y1:yAt(y),y2:yAt(y),
        stroke:"#bc563b","stroke-width":2}));
      for (let i=1;i<n;i++) {
        route.append(plot("circle",{cx:xAt(x+i*y),cy:yAt(y),r:"3.5",fill:"#bc563b"}));
      }
      route.append(plot("circle",{cx:xAt(answer),cy:yAt(y),r:5,fill:"#a03027"}));
      message = caption+"The shear ends at ("+answer+", "+y+"). Both powers have trace 2.";
      const why = n === 0 ? "Zero steps leave the start unchanged." :
        y===0 ? "The second coordinate is zero, so every step fixes this vector." :
        "Each step adds "+y+" to the first coordinate. After "+n+(n===1?" step":" steps")+" it is "+answer+".";
      status.textContent = (correct ? "Correct. " : "Check the first coordinate again. ") + why;
    } else {
      byId("guess").value = "";
      status.textContent = "Give it a try. This example awards no XP.";
    }
    byId("plot-desc").textContent = byId("readout").textContent = message;
  }
  for (const id of ["turns","vector"]) byId(id).oninput = () => tryShear();
  byId("lab").onsubmit = e => {e.preventDefault(); tryShear(true);};
  tryShear();
  byId("experiment").hidden = false;

  const form = one(".tools");
  const volumes = all(".volume");
  const levels = all(".level");
  const units = all(".unit");
  const normalize = s => s.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase()
    .replace(/[–—]/g, "-").replace(/₂/g, "2").replace(/₃/g, "3");
  const rows = all(".lesson").map(el => {
    const level = el.closest(".level"), book = el.closest(".volume");
    const unit = el.closest(".unit"), n = +el.dataset.n;
    const pak = +el.dataset.pak;
    const fields = [
      n, "L"+level.dataset.level, level.dataset.color, one(".level-name b",level).textContent,
      one(".book h3",book).textContent, one("h5",unit).textContent,
      pak ? all(".paks b",level)[pak-1].textContent : "", el.textContent
    ];
    return {el, level, unit, book, n, pak, haystack: normalize(fields.join(" "))};
  });
  const visible = els => els.filter(el => !el.hidden);
  function expansionLabel() {
    const open = visible(levels).every(l => l.open);
    byId("expand").textContent = open ? "Collapse levels" : "Expand levels";
  }
  function apply(resetOpen = true) {
    const query = normalize(byId("query").value.trim());
    const exact = query.match(/^(?:lesson\s*|#)?(\d{4})(?:\s*-\s*(\d{4}))?$/);
    const levelTerm = query.match(/^(?:level\s*|l)(\d+)$/);
    const words = query.split(/\s+/);
    const belt = byId("belt").value, level = byId("level").value, book = byId("book").value;
    const track = byId("track").value, short = byId("short").checked, workshop = byId("workshop").checked;
    const paks = new Set();
    const activities = {M:0, L:0, R:0};
    let count = 0;
    for (const row of rows) {
      const {el,n} = row;
      const matches = exact ? n >= +exact[1] && n <= +(exact[2] || exact[1]) :
        levelTerm ? levelTerm[1] === row.level.dataset.level : words.every(w => row.haystack.includes(w));
      el.hidden = !matches || (!!belt && row.level.dataset.color !== belt) ||
        (!!book && row.book.dataset.book !== book) || (!!level && row.level.dataset.level !== level) ||
        (!!track && el.dataset.kind !== track) || (short && !row.pak) || (workshop && n % 10 !== 0);
      if (!el.hidden) {
        count++;
        activities[el.dataset.kind]++;
        if (row.pak) paks.add(row.level.id + "-" + row.pak);
      }
    }
    for (const u of units) u.hidden = !one(".lesson:not([hidden])",u);
    for (const l of levels) l.hidden = !one(".unit:not([hidden])", l);
    for (const v of volumes) v.hidden = !one(".level:not([hidden])", v);
    const shown = visible(levels);
    if (resetOpen) for (const l of levels) {
      l.open = !l.hidden && (l === shown[0] || !!query || !!level || shown.length <= 4 || count <= 90);
    }
    for (const card of regions) {
      if (card.dataset.belt === belt) card.setAttribute("aria-current","true");
      else card.removeAttribute("aria-current");
    }
    const qty = (n, word) => n + " " + word + (n === 1 ? "" : "s");
    byId("count").textContent = [qty(count,"lesson"), qty(shown.length,"level"),
      qty(paks.size,"SkillPak"), activities.M+" Math", activities.L+" Lean", activities.R+" Research"].join(" · ");
    byId("empty").hidden = count > 0;
    byId("export").disabled = byId("expand").disabled = !count;
    expansionLabel();
  }
  function clear() {
    for (const input of form.elements) {
      if (input.type === "checkbox") input.checked = false;
      else if (input.matches("input,select")) input.value = "";
    }
  }
  function forgetJump() {
    if (location.hash && location.hash !== "#catalog") history.replaceState(null,"","#catalog");
  }
  form.onsubmit = ev => { ev.preventDefault(); apply(); };
  form.oninput = () => {forgetJump(); apply();};
  form.onreset = ev => {ev.preventDefault(); clear(); forgetJump(); apply();};
  byId("again").onclick = () => {form.reset(); byId("query").focus();};
  byId("expand").onclick = () => {
    const open = visible(levels).some(l => !l.open);
    for (const l of visible(levels)) l.open = open;
    expansionLabel();
  };
  levels.forEach(l => l.addEventListener("toggle",expansionLabel));

  function goToHash() {
    const id = location.hash.slice(1);
    const region = regions.find(r => "belt-" + r.dataset.belt === id);
    if (region) {
      clear();
      byId("belt").value = region.dataset.belt;
      preview(+region.dataset.last);
      apply();
      byId("catalog").scrollIntoView();
      byId("query").focus({preventScroll:true});
      return;
    }
    const target = byId(id);
    if (!target) return;
    if (target.matches(".panel")) target.open = true;
    const level = target.closest(".level");
    if (target.matches(".volume, .level, .lesson") && target.hidden) {
      clear();
      apply();
    }
    if (level) {
      level.open = true;
      (target === level ? one("summary",level) : target).focus({preventScroll:true});
    }
    target.scrollIntoView();
  }
  const jump = hash => {
    if (location.hash === hash) goToHash();
    else location.hash = hash;
  };
  for (const region of regions) region.onclick = e => {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    jump("#belt-"+region.dataset.belt);
  };
  document.addEventListener("click", e => {
    const link = e.target.closest("a[href^='#']");
    if (link && location.hash === link.hash && !e.defaultPrevented) goToHash();
  });
  window.addEventListener("hashchange",goToHash);
  byId("export").onclick = () => {
    const data = [["Lesson","Volume","Volume title","Unit","Unit title","Level","Level title","Belt",
      "Stripe after trial","Total stripes","XP after trial","SkillPak","SkillPak title","Activity",
      "Objective","Workshop","Volume defense","Level trial"]];
    for (const {el,level,unit,book,n,pak} of rows) {
      if (el.hidden) continue;
      const stripe = one(".belt-progress span:last-child", level).textContent.split(" ")[1].split("/");
      data.push([n,book.dataset.book,one("h3",book).textContent,Math.ceil(n/10),one("h5 span",unit).textContent,
        level.dataset.level,one(".level-name b",level).textContent,level.dataset.color,...stripe,
        +level.dataset.level*100,pak || "",pak ? all(".paks b",level)[pak-1].textContent : "",
        one(".kind",el).textContent,one(".objective",el).firstChild.textContent,
        n%10===0 ? "Yes":"No",n%100===0 ? "Yes":"No",one(".trial p",level).textContent]);
    }
    const csv = data.map(row => row.map(value => '"' + String(value).replace(/"/g,'""') + '"').join(",")).join("\r\n");
    save(data.length === 901 ? "TENSOR-1101-2000.csv" : "TENSOR-lesson-selection.csv",
      new Blob(["\uFEFF",csv,"\r\n"],{type:"text/csv;charset=utf-8"}));
  };
  byId("lean-download").hidden = false;
  byId("lean-download").onclick = () => save("Shear.lean", new Blob(
    [byId("lean-example").textContent], {type:"text/plain;charset=utf-8"}));
  function save(name, blob) {
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.download = name;
    link.href = url;
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }
  clear();
  apply();
  form.hidden = false;
  if (location.hash) goToHash();
})();
