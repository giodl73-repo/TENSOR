// Optional navigator for TENSOR. No network requests, shared writes or accounts.
(() => {
  "use strict";
  const $ = selector => document.querySelector(selector);
  const root = document.documentElement.dataset.course;
  const main = $("#main");
  const panel = $("#panel");
  const live = $("#live");
  const g = campaign;
  const icons = {
    map: "M2 5l7-3 6 3 7-3v17l-7 3-6-3-7 3zM9 2v17M15 5v17",
    prism: "M12 2l8 8-8 12-8-12zM4 10h16M12 2l-3 8 3 12 3-12z",
    book: "M12 6Q7 3 2 5v15q5-2 10 1 5-3 10-1V5q-5-2-10 1Zm0 0v15",
    shield: "M12 2Q16 5 21 5v6q0 7-9 11-9-4-9-11V5q5 0 9-3Zm0 5v9m-4-6h8",
    help: "M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M9 9a3 3 0 1 1 4.5 2.6Q12 12.5 12 14m0 3v.1",
    check: "m4 12 5 5L20 6",
    x: "M5 5l14 14M5 19 19 5",
    lock: "M5 10h14v11H5zM8 10V7a4 4 0 1 1 8 0v3m-4 4v3",
    arrow: "M4 12h16m-6-6 6 6-6 6",
    up: "M6 18 18 6M7 6h11v11",
    compass: "M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M16.8 7.2l-3 6.6-6.6 3 3-6.6zM12 12h.1",
    hammer: "m3 19 10-10 3 3L6 22zm8-12 4-4 6 6-4 4zM8 6l3 3m8 3 2 2",
    scroll: "M7 18V5a3 3 0 0 1 3-3h9a3 3 0 0 1 3 3v3h-5m0-3a3 3 0 0 1 2-3m-2 3v14a3 3 0 0 1-3 3H5a3 3 0 0 1-3-3v-2h10v2a3 3 0 0 0 2 3M10 8h4m-4 4h4",
    die: "M12 1 22 6v12l-10 5-10-5V6ZM2 6l10 17L22 6ZM12 1 4 17h16Z",
    star: "m12 2 2.9 6.1 6.8 1-4.9 4.8 1.1 6.9-5.9-3.2-6 3.2L7.2 14 2.3 9.1l6.8-1Z",
    sun: "M17 12a5 5 0 1 1-10 0 5 5 0 0 1 10 0M12 1v3m0 16v3M1 12h3m16 0h3M4 4l2 2m12 12 2 2M4 20l2-2M18 6l2-2",
    leaf: "M3 21 16 8m-1 2V6m-5 9h6M6 18C1 12 6 6 13 5l8-2-1 9q-2 10-14 6Z",
    gem: "m2 9 5-6h10l5 6-10 12ZM2 9h20M12 21 7 9l5-6 5 6z",
    key: "M21 8a5 5 0 1 1-10 0 5 5 0 1 1 10 0M12 12 3 21m2-2 3 3m0-6 2 2m6-11v2m-1-1h2",
    eclipse: "M19 12a7 7 0 1 1-14 0 7 7 0 1 1 14 0ZM12 1v2m0 18v2M1 12h2m18 0h2M4 4l1.4 1.4m13.2 13.2L20 20M4 20l1.4-1.4M18.6 5.4 20 4M10 6a6 6 0 0 0 7 9",
    award: "M19 9A7 7 0 1 1 5 9a7 7 0 0 1 14 0ZM7 14 5 22l7-4 7 4-2-8m-8-5 2 2 4-4",
    search: "M18 10a8 8 0 1 1-16 0 8 8 0 0 1 16 0Zm-2 6 6 6",
    download: "M12 3v12m-5-5 5 5 5-5M3 16v5h18v-5",
    upload: "M12 15V3m-5 5 5-5 5 5M3 16v5h18v-5",
    print: "M6 9V3h12v6M6 17H2V9h20v8h-4m-12-3h12v7H6zM18 12h.1",
    flag: "M5 22V3q3-2 7 0t7 0v11q-3 2-7 0t-7 0"
  };
  const svg = name => '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="' + icons[name] + '"/></svg>';
  const esc = text => String(text).replaceAll("&", "&amp;").replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;").replaceAll('"', "&quot;").replaceAll("'", "&#39;");
  const action = (cmd, label, css = "", attrs = "") => '<button type="button" data-action="' + cmd +
    '" class="' + css + '" ' + attrs + '>' + label + '</button>';
  const link = (path, text, css = "") => '<a class="' + css + '" href="' + esc(root + path) +
    '" target="_blank" rel="noopener">' + text + svg("up") + '<span class="sr"> (opens in a new tab)</span></a>';
  const art = id => "maps/" + id + ".webp";
  const title = (over, text) => '<div class="over">' + esc(over) + '</div><h2 id="panel-title" tabindex="-1">' + esc(text) + '</h2>';
  const maps = g.belts.map(b => art(b[2]));
  const keepsake = ["compass", "sun", "leaf", "gem", "key", "eclipse", "prism"];
  const hero = () => state.name || g.roles[state.role][0];
  const count = n => n.toLocaleString("en-US");
  const badge = i => '<i aria-hidden="true" class="belt b' + i + '"></i>';
  const stripes = i => '<span class="stripes" aria-hidden="true">' +
    Array.from({length: g.capacity(i)}, (_, n) => '<i class="' + (n < g.stripes(state, i) ? "earned" : "") + '"></i>').join("") + '</span>';
  const short = n => "Level " + n;
  const tier = n => g.belts[g.region(n)][0] + " " + ["I", "II", "III", "IV", "V", "VI"][n - g.first(g.region(n))];
  const earnedBlack = () => g.earnedBlack(state);
  const defended = () => state.trials.length >= g.seminarAt;
  const recovered = () => state.trials.length >= g.recoveryAt;
  const isDone = () => state.trials.length === g.last;
  const trialKind = n => n === g.seminarAt ? "Seminar defense" :
    n === g.recoveryAt ? "Recovery defense" : n === g.reciprocityAt ? "Reciprocity defense" :
    g.completesBelt(n) ? "Belt trial" : "Level trial";
  const here = () => g.level(state);
  const position = n => n <= state.trials.length ? "Cleared" : n === here() ? "Current level" : "Preview";
  const mainId = new Map(g.paks.flatMap(id => course.paks[id].lessons.map(n => [n, id])));
  const inUnit = n => Math.ceil(n / 10);
  const homeLevel = n => mainId.has(n) ? g.home(mainId.get(n)) : course.units[inUnit(n) - 1].level;
  const lessonPath = n => {
    const track = course.paks[mainId.get(n)]?.track;
    return course.lessons[n - 1][1] + (track ? "#" + track : "");
  };
  const seminar = () => link("synthesis-book.html", "Grand Unified Seminar", "text");
  const recovery = () => link("recovery-book.html", "Volume XII guide", "text");
  const reciprocity = () => link("reciprocity-book.html", "Volume XIII guide", "text");
  const finalExam = () => link("output/pdf/defend-the-splitting-rule.pdf", "Defend the splitting rule · PDF", "primary");
  const recoveryExam = () => link("output/pdf/defend-the-reconstruction.pdf", "Defend the reconstruction · PDF", "primary");
  const exam = () => link("output/pdf/defend-the-probes.pdf", "Defend the probes · PDF", "primary");
  for (const button of document.querySelectorAll("[data-icon]")) {
    button.insertAdjacentHTML("afterbegin", svg(button.dataset.icon));
  }

  let state = g.blank();
  let previous = null;
  let storageOK = true;
  let lockedSave = false;
  let encounter = null;
  let currentView = "map";
  let query = "";
  let filter = "all";
  let resultPage = 0;
  function warn(text) {
    $("#notice").textContent = text;
    $("#notice").hidden = !text;
  }
  function conflict() {
    lockedSave = true;
    warn("Your saved character changed in another tab. This tab is paused for saving. Export any work here, then reload to see the other save.");
  }
  try {
    previous = localStorage.getItem(g.key);
    if (previous !== null) state = g.restore(JSON.parse(previous));
    else {
      localStorage.setItem(g.key + ".test", "1");
      localStorage.removeItem(g.key + ".test");
    }
  } catch {
    storageOK = false;
    warn(previous !== null ? "Your previous save could not be read. It has been kept. Export this session before leaving." :
      "This browser blocks saving. Export your character before leaving to keep your progress.");
  }
  // Shared map links select a preview. Only the saved trial history sets rank.
  function linkedLevel() {
    const match = /^#level-([1-9][0-9]?)$/.exec(location.hash);
    return match && Number(match[1]) <= g.last ? Number(match[1]) : null;
  }
  let selected = linkedLevel() || here();
  function save(next) {
    state = next;
    if (!storageOK || lockedSave) return;
    try {
      if (localStorage.getItem(g.key) !== previous) return conflict();
      const data = JSON.stringify(state);
      localStorage.setItem(g.key, data);
      previous = data;
    } catch {
      storageOK = false;
      warn("Changes are in this tab only. Export a copy from Character before leaving.");
    }
  }
  function read(n) {
    try { return localStorage.getItem("tensor.study.v1." + course.lessons[n - 1][1]) === "1"; }
    catch { return false; }
  }
  window.addEventListener("storage", event => {
    if ((event.key === g.key || event.key === null) && event.newValue !== previous) conflict();
    if (!event.key || event.key.startsWith("tensor.study.v1.")) refreshReads();
  });
  function refreshReads() {
    for (const el of document.querySelectorAll("[data-read]")) {
      const checked = read(Number(el.dataset.read));
      el.innerHTML = checked ? svg("check") + '<span class="sr">Marked complete in course</span>' : el.dataset.read;
      el.classList.toggle("checked", checked);
    }
  }
  window.addEventListener("focus", refreshReads);
  function show(html, kind = "") {
    panel.className = kind;
    $("#panel-body").innerHTML = html;
    if (!panel.open) panel.showModal();
    panel.scrollTop = 0;
    $("#panel-title").focus({preventScroll: true});
    refreshReads();
  }
  const reading = n => link(lessonPath(n), '<span class="number" data-read="' + n + '">' + n +
    '</span><span>' + esc(course.lessons[n - 1][0]) + '</span>', "reading");
  function navigate(view, focus = true) {
    if (panel.open) panel.close();
    currentView = view;
    for (const b of document.querySelectorAll("nav button")) {
      if (b.dataset.action === view) b.setAttribute("aria-current", "page");
      else b.removeAttribute("aria-current");
    }
    if (view === "map") {
      renderMap();
      if (linkedLevel() && linkedLevel() !== selected) {
        history.replaceState(null, "", "#level-" + selected);
      }
    }
    if (view === "library") library();
    if (view === "character") character();
    document.title = (view === "map" ? short(selected) + " · " + g.belts[g.region(selected)][1] :
      view === "library" ? "Lesson library" : "Character") + " · TENSOR SkillPaks";
    if (focus) {
      window.scrollTo(0, 0);
      main.focus({preventScroll: true});
    }
  }
  function selectLevel(n, focus = true) {
    selected = n;
    navigate("map", focus);
    if (!focus) {
      document.querySelector('[data-action="level:' + n + '"]').focus({preventScroll: true});
      live.textContent = short(n) + ". " + trials[n - 1][0] + ". " + position(n) + ". " + trials[n - 1][2];
    }
  }

  function mapTabs(i) {
    return '<div class="belt-row" role="group" aria-label="Explore belt regions">' +
      g.belts.map(([name], j) => {
        const start = g.first(j);
        const status = g.stripes(state, j) === g.capacity(j) ? svg("check") : "";
        return action("belt:" + j, badge(j) + '<span>' + name + '</span> <small>' + start + '–' + g.end(j) +
          '</small>' + status, "", 'aria-pressed="' + (i === j) + '" aria-label="' + name + ' ' + start +
          '–' + g.end(j) + ', belt progress ' + g.stripes(state, j) + ' of ' + g.capacity(j) + ' stripes"');
      }).join("") + '</div>';
  }
  function pin(n, xy) {
    const won = n <= state.trials.length;
    const current = !isDone() && here() === n;
    const selectedPin = n === selected;
    const label = trials[n - 1][0];
    const css = "pin" + (won ? " won" : "") + (current ? " current" : "") + (selectedPin ? " selected" : "");
    return action("level:" + n, '<span class="marker">' + n + (won ? svg("check") : "") +
      '</span> <span class="place">' + esc(label) + '</span>', css,
      'aria-label="' + short(n) + ' ' + esc(label) + ', ' + position(n) +
      '" aria-pressed="' + selectedPin + '" style="left:' + xy[0] + '%;top:' + xy[1] + '%"');
  }
  function journeyBar(i) {
    const n = selected;
    const todo = g.next(state, n);
    const done = n <= state.trials.length;
    const active = n === here() && !isDone();
    const score = done ? 100 : (3 - g.available(state, n).length) * 25;
    let cta;
    if (active) {
      const label = todo === "F" ? "Start First Class" : todo ? "Next SkillPak" : "Take the trial";
      cta = action(todo ? "pak:" + todo : "trial:" + n, label + svg("arrow"), "gold next");
    } else if (isDone()) {
      cta = action("black", "My progress" + svg("award"), "gold next");
    } else {
      cta = action("resume", "Resume Level " + here() + svg("arrow"), "gold next");
    }
    return '<div class="journey">' +
      '<div class="rank">' + badge(i) + '<span><b>' + tier(n) + '</b><small>' +
      stripes(i) + g.stripes(state, i) + ' / ' + g.capacity(i) + ' stripes</small></span></div>' +
      '<div class="level-xp"><div><b>' + short(n) + (active ? "" : " · " + position(n)) + '</b><span>' +
      score + ' / 100 XP</span></div><progress max="100" value="' + score +
      '" aria-label="Experience for level ' + n + '"></progress></div>' + cta + '</div>';
  }
  function pakCard(id) {
    const p = course.paks[id];
    const spec = g.specialty(id);
    const done = state.paks.includes(id);
    const recommended = !isDone() && id === g.next(state, here());
    const label = done ? "Cleared" : selected > here() ? "Practice" : recommended ? "Suggested" : "+25 XP";
    return action("pak:" + id, '<span class="card-top"><span class="emblem">' + svg(g.roles[spec][1]) +
      '</span><small>' + (done ? svg("check") : "") + label + '</small></span><span class="over">' +
      esc(p.route) + '</span><strong>' + esc(p.title) + '</strong><span class="card-foot">' + p.lessons.length +
      ' lessons' + svg("arrow") + '</span>', "quest role-" + spec + (done ? " done" : "") + (recommended ? " suggested" : ""));
  }
  function trialCard(n) {
    const left = g.available(state, n).length;
    const done = n <= state.trials.length;
    const ready = !left && !done;
    return action("trial:" + n, '<span class="card-top"><span class="emblem">' + svg("award") +
      '</span><small>' + (done ? svg("check") + " Cleared" : ready ? "+25 XP" : svg("lock") + " " + (3 - left) +
      " / 3") + '</small></span><span class="over">' + trialKind(n) +
      '</span><strong>' + esc(trials[n - 1][1]) + '</strong><span class="card-foot">' +
      (done ? "Review" : ready ? "Enter trial" : "How to unlock") + svg("arrow") + '</span>', "quest trial" + (ready ? " ready" : ""));
  }
  function renderMap() {
    const n = selected;
    const i = g.region(n);
    const [name, land, , , , alt, coordinates] = g.belts[i];
    const list = course.levels[n - 1];
    const attending = n === here() && !isDone();
    const ready = !g.available(state, n).length && attending;
    const preview = n > here();
    const caption = preview ? "Practice freely. Earn XP here when you reach Level " + n + "." :
      n <= state.trials.length ? "Stripe earned. Revisit any SkillPak or review your trial." :
      ready ? "All three SkillPaks cleared. Defend your answer to earn a stripe." : trials[n - 1][2];
    main.innerHTML = mapTabs(i) + '<section class="atlas" aria-label="' + name + ' Belt region">' +
      '<div class="land"><img class="landscape" fetchpriority="high" src="' + maps[i] + '" alt="' + esc(alt) + '">' +
      '<div class="land-title"><div class="over">' + name + ' Belt <i></i> Levels ' + g.first(i) + '–' + g.end(i) + '</div><h1>' + land + '</h1></div>' +
      coordinates.map((xy, j) => pin(g.first(i) + j, xy)).join("") + '</div>' + journeyBar(i) + '</section>' +
      '<section aria-label="Level challenges"><div class="section-head"><div><div class="over">' + short(n) + ' · ' +
      esc(trials[n - 1][0]) + '</div><h2>' + (preview ? "Explore the SkillPaks" :
        !attending ? "Return to your SkillPaks" : ready ? "Your trial is open" : "Choose a SkillPak") +
      '</h2><p>' + esc(caption) + '</p></div>' +
      action("roll", svg("die") + "Roll a side quest", "secondary") + '</div><div class="quests">' +
      list.map(pakCard).join("") + trialCard(n) + '</div></section>' +
      '<div class="below">' + action("character", svg(g.roles[state.role][1]) + esc(hero()) +
        " · " + count(g.xp(state)) + " total XP", "text") +
      (isDone() ? "" : action("black", svg(earnedBlack() ? "award" : "lock") +
        (earnedBlack() ? "Black Belt earned · Level 20" : "Black Belt at Level 20"), "text seminar-rank")) +
      action("nearby:" + n, svg("book") + "Explore Level " + n + " lessons", "text") + '</div>' +
      (g.end(i) + 1 < g.first(i + 1) ?
        '<p class="muted small">Copper has six stripes. Levels 29–32 earn the first four. The final two are planned for Volume XIV. ' +
        reciprocity() + '</p>' : "");
  }
  function help() {
    show(title("Field guide", "How to play") +
      '<p>Start as a White Belt at Level 1. Follow the suggested SkillPak or pick any of the three at your level.</p>' +
      '<ol class="rules"><li><b>Choose your class.</b> Scouts look for examples, Artificers build models and Sages test claims. Change class on your character sheet at any time.</li>' +
      '<li><b>Earn 25 XP per SkillPak.</b> Open the lessons you need in new tabs. Solve a fresh challenge and explain your reasoning before claiming it.</li>' +
      '<li><b>Win a stripe.</b> Clear all three SkillPaks to open the trial. Give a short answer, then defend it aloud or on paper. Check your work yourself or with your party for the last 25 XP.</li>' +
      '<li><b>Graduate.</b> Each 100 XP clears one level. At White IV the fourth stripe opens Gold I. Clear Level 20 for Black Belt. It stays yours. Take the optional Grand Unified Seminar at Levels 21–24 for four Black Belt stripes and the eclipse dial. Then earn a Red stripe at each of Levels 25–28 as you find out what a trace can hide. At Levels 29–32 you can earn four of the six Copper stripes at the Harbor of Bells.</li></ol>' +
      '<p>Use the Library to find your path and printable party challenges. Preview any level or replay for practice. There is no penalty for trying again. Each challenge awards XP once.</p>' +
      '<p><b>Roll a d20</b> for a bonus challenge in a course unit. Collect stamps at your pace. A roll never decides graduation.</p>' +
      '<p class="muted">Self-checked pilot · 383 main readings across 96 SkillPaks. All 1,300 lessons are in the Library. Your character lives in this browser. Export a save to move it.</p>' +
      '<div class="actions">' + action("resume", "Go to my level" + svg("arrow"), "primary") +
      action("character", "Choose a class", "secondary") + '</div>');
  }
  function black() {
    const message = isDone() ? "You earned four of six Copper stripes. Try the written defense or revisit your journal. Copper V and VI are planned for Volume XIV." :
      recovered() ? "You earned the ruby prism at Level 28. Visit the Harbor of Bells for the first four Copper stripes." :
      defended() ? "Your Black Belt and eclipse dial are yours to keep. Earn four Red stripes by testing what traces can tell us." :
      earnedBlack() ? "Black Belt is yours. The Grand Unified Seminar offers four more stripes at Levels 21–24." :
        "Collect 60 SkillPaks and defend 20 trials to earn Black Belt. You can practice on every map from the start.";
    show('<div class="reward">' + svg(isDone() ? "shield" : recovered() ? "prism" : defended() ? "eclipse" : "award") + '</div>' +
      title(isDone() ? "Reciprocity defended · 3,200 XP" : recovered() ? "Recovery defended · 2,800 XP" :
        defended() ? "Seminar defended · 2,400 XP" : "Graduation · 2,000 XP",
        isDone() ? "Copper IV earned" : recovered() ? "Red IV earned" : earnedBlack() ? "Black Belt earned" : "The Black Belt") +
      '<p>' + message + '</p><div class="summary">' + state.paks.length + ' / ' + g.paks.length +
      ' SkillPaks · ' + state.trials.length + ' / ' + g.last + ' trials · ' + count(g.xp(state)) +
      ' XP</div><p>Progress records your own or your party’s review of each explanation.</p><div class="actions">' +
      (isDone() ? finalExam() : action("resume", "Resume Level " + here() + svg("arrow"), "primary")) +
      (recovered() ? reciprocity() + recoveryExam() : "") +
      (defended() ? recovery() + exam() : "") + seminar() + action("character", "See my record", "secondary") + '</div>', "celebrate");
  }

  function openPak(id) {
    const p = course.paks[id];
    const n = g.home(id);
    const practice = state.paks.includes(id) || n !== here();
    const specialty = g.roles[g.specialty(id)];
    show(title(short(n) + " · " + p.route + " SkillPak", p.title) +
      '<p>' + esc(p.guide) + '</p><div class="reading-list">' + p.lessons.map(reading).join("") +
      '</div><p class="muted small">Lessons open in new tabs. Come back here to play.</p>' +
      '<details><summary>Practice with the ' + specialty[0] + '</summary><p>' + esc(specialty[3]) + '</p><p>' +
      esc(p.prompt) + '</p><details><summary>Compare a worked answer</summary><p>' + esc(p.answer) +
      '</p></details></details><div class="actions">' +
      action("challenge:" + id, (practice ? "Practice challenge" : "Take challenge · 25 XP") +
        svg("arrow"), "primary") + link(p.source, "Path guide", "text") + '</div>' +
      (practice ? '<p class="muted">' + (state.paks.includes(id) ? "You already earned this SkillPak." :
        "Practice now. Return at Level " + n + " to earn this SkillPak.") + '</p>' : ""));
  }
  function openTrial(n) {
    const remaining = g.available(state, n);
    if (remaining.length) {
      show(title(short(n) + " · Trial locked", trials[n - 1][1]) + '<p>' + esc(trials[n - 1][2]) +
        '</p><p>Clear these SkillPaks ' + (n > here() ? "when you reach " + short(n) : "to open your trial") +
        '. You can choose their order.</p><div class="reading-list">' + remaining.map(id => action("pak:" + id,
          svg(g.roles[g.specialty(id)][1]) + '<span>' + esc(course.paks[id].title) + '</span>' + svg("arrow"),
          "reading")).join("") + '</div><div class="actions">' + action("resume", "Back to my level", "secondary") + '</div>');
    } else if (n <= state.trials.length) {
      const record = state.trials[n - 1];
      show(title(short(n) + " · Stripe earned", trials[n - 1][1]) +
        '<p>' + esc(trials[n - 1][6]) + '</p>' + (record.note ? '<div class="answer note">' + esc(record.note) + '</div>' : "") +
        '<p class="muted">Checked ' + (record.check === "party" ? "with a partner" : "independently") + '.</p>' +
        '<details><summary>Review the defense</summary><p>' + esc(trials[n - 1][7]) + '</p></details>' +
        '<div class="actions">' + action("replay:" + n, "Practice again", "secondary") +
        action("character", "Character sheet", "text") + '</div>');
    } else start(null, n);
  }
  function start(id, n) {
    const level = id ? g.home(id) : n;
    const t = trials[level - 1];
    const [question, key, hint, solution] = id ? encounters[id] : [t[3], t[4], t[5], t[7]];
    const practice = id ? state.paks.includes(id) || level !== here() : level <= state.trials.length;
    const label = id ? course.paks[id].route + " challenge" : trialKind(level);
    const heading = id ? course.paks[id].title : t[1];
    const choices = Array.isArray(key) ? [...key] : null;
    if (choices) {
      for (let i = choices.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [choices[i], choices[j]] = [choices[j], choices[i]];
      }
    }
    const field = choices ? choices.map(c => '<label class="option"><input type="radio" required name="answer" value="' +
      esc(c) + '"><span>' + esc(c) + '</span></label>').join("") :
      '<label class="number-field">Your answer <span>Enter a whole number, including a minus sign if needed.</span>' +
      '<input name="answer" autocomplete="off" type="text" maxlength="20" required placeholder="Type your answer"></label>';
    encounter = {id, level, practice, question, key, hint, solution, label, heading};
    show(title(short(level) + " · " + label + (practice ? " · Practice" : " · 25 XP"), heading) +
      '<form id="attempt"><fieldset><legend>' + esc(question) + '</legend>' + field + '</fieldset>' +
      '<details id="hint"><summary>Get a hint</summary><p>' + esc(hint) + '</p></details>' +
      '<p id="feedback" role="alert" hidden></p><div class="actions"><button class="primary">Check answer' +
      svg("arrow") + '</button>' + (id ? action("pak:" + id, "Back to lessons", "text") :
        action("close", "Revisit SkillPaks", "text")) + '</div></form>');
  }
  function checkAnswer(form) {
    const run = encounter;
    const value = new FormData(form).get("answer");
    if (!g.correct(run.key, value)) {
      const feedback = $("#feedback");
      feedback.hidden = false;
      feedback.textContent = "Try again. " + run.hint;
      form.querySelector("input:checked, input[type=text]")?.focus();
      if (form.elements.answer.select) form.elements.answer.select();
      return;
    }
    run.answer = value;
    const answer = Array.isArray(run.key) ? run.key[0] : run.key;
    const prompt = run.id ? "Explain the answer in your own words before comparing." : trials[run.level - 1][6];
    show(title("Correct · " + run.label, run.id ? "Explain your move" : "Defend your answer") +
      '<p class="answer">' + svg("check") + '<b>' + esc(answer) + '</b></p><p>' + esc(prompt) + '</p>' +
      (run.id ? "" : '<label class="journal">Field note <span>Optional · saved with your character. Omit any personal details.</span>' +
        '<textarea maxlength="800" rows="3" placeholder="Write here, use paper or explain aloud."></textarea></label>') +
      '<div id="review">' + action("compare", "Compare your explanation" + svg("arrow"), "primary") + '</div>');
  }
  function compare() {
    const run = encounter;
    const label = run.practice ? "Finish practice" : run.id ? "Claim SkillPak · 25 XP" :
      run.level === g.reciprocityAt ? "Earn Copper IV · 25 XP" :
      run.level === g.recoveryAt ? "Earn the ruby prism" : run.level === g.seminarAt ? "Earn the eclipse dial" :
        run.level === g.blackAt ? "Earn Black Belt" :
        g.completesBelt(run.level) ? "Graduate to " +
        g.belts[g.region(run.level) + 1][0] : "Earn stripe · 25 XP";
    $("#review").innerHTML = '<div class="answer" tabindex="-1"><b>Worked explanation</b><p>' + esc(run.solution) +
      '</p></div><form id="claim">' + (run.practice ? '<p>Practice keeps your XP unchanged.</p>' :
        '<fieldset><legend>Can you account for each step?</legend>' +
        '<p class="small muted">Only the short answer is graded automatically.</p>' +
        '<label class="option"><input name="check" type="radio" value="solo" required>I can explain it independently.</label>' +
        '<label class="option"><input name="check" type="radio" value="party" required>I defended it to a partner.</label></fieldset>') +
      '<div class="actions"><button class="primary">' + label + svg("arrow") + '</button>' +
      (run.id ? action("pak:" + run.id, "Study again", "text") : action("close", "Study again", "text")) +
      '</div></form>';
    $("#review .answer").focus();
  }
  function claim(form) {
    const run = encounter;
    const check = new FormData(form).get("check");
    if (!run || run.answer === undefined || (!run.practice && !check)) return;
    encounter = null;
    if (run.practice) {
      panel.close();
      live.textContent = "Practice finished. XP unchanged.";
      return;
    }
    const n = run.level;
    if (run.id) {
      save(g.pass(state, run.id, run.answer));
      selected = n;
      navigate("map", false);
      const next = g.next(state, n);
      const earned = 3 - g.available(state, n).length;
      show('<div class="reward">' + svg("star") + '</div>' + title("SkillPak earned · +25 XP", course.paks[run.id].title) +
        '<p>' + earned + ' of 3 SkillPaks cleared at Level ' + n + '. ' + (next ?
          'Up next, ' + esc(course.paks[next].title) + '.' : 'Your trial is open. ' + esc(trials[n - 1][1]) + ' awaits.') +
        '</p><div class="actions">' + action(next ? "pak:" + next : "trial:" + n,
          (next ? "Next SkillPak" : "Take the trial") + svg("arrow"), "primary") +
        action("resume", "See map", "secondary") + '</div>', "celebrate");
    } else {
      const note = $(".journal textarea").value.trim();
      save(g.graduate(state, n, run.answer, check, note));
      selected = here();
      navigate("map", false);
      const region = g.region(n);
      const b = g.completesBelt(n);
      show('<div class="reward">' + svg(b ? keepsake[region] : "shield") + '</div>' +
        title(short(n) + " cleared · +25 XP", n === g.reciprocityAt ? "Reciprocity defended!" :
          n === g.recoveryAt ? "Recovery defended!" : n === g.seminarAt ? "Seminar defended!" :
          b ? g.belt(state) + " Belt earned!" : "Welcome to " + tier(n + 1)) +
        '<div class="ribbon">' + badge(region) + g.belts[region][0] + ' Belt ' + stripes(region) +
        ' ' + g.stripes(state, region) + ' / ' + g.capacity(region) + '</div>' +
        '<p>' + esc(hero()) + ', you earned stripe ' + g.stripes(state, region) + ' and reached ' + count(g.xp(state)) +
        ' XP. ' + (b ? "Your keepsake is <b>" + g.belts[region][3] + "</b>. " : "") +
        (n === g.blackAt ? "Your Black Belt is permanent. The next four seminar levels are optional. " : "") +
        (n === g.seminarAt ? "Your four Black Belt stripes are complete. Continue to Red I when you’re ready. " : "") +
        (n === g.recoveryAt ? "All four Red stripes are yours. Continue to Copper I when you’re ready. " : "") +
        (isDone() ? "You have earned four of six Copper stripes. The last two are planned for Volume XIV." :
          "Level " + (n + 1) + " starts at " + esc(trials[n][0]) +
           " in " + g.belts[g.region(n + 1)][1] + ".") + '</p><div class="actions">' +
        (isDone() ? finalExam() : action("resume", "Explore Level " + (n + 1) + svg("arrow"), "primary")) +
        (n === g.blackAt ? seminar() : n === g.seminarAt ? exam() + recovery() :
          n === g.recoveryAt ? recoveryExam() + reciprocity() : isDone() ? reciprocity() : "") +
        action("character", "Character sheet", "secondary") + '</div>', "celebrate");
    }
  }

  function unitQuest(unit, face) {
    const u = course.units[unit - 1];
    const stamped = state.stamps.includes(unit);
    const task = face ? '<div class="roll"><span>' + svg("die") + face + '</span><p><b>Your d20 challenge</b><br>' +
      esc(g.die[face - 1]) + '</p></div>' : "";
    show(title("Side quest · Unit " + unit + " · " + short(u.level), u.title) + task +
      '<p><b>Checkpoint</b></p><p>' + esc(u.checkpoint) + '</p>' +
      '<details><summary>Open the ten lessons</summary><div class="reading-list">' +
      Array.from({length: 10}, (_, i) => reading(unit * 10 - 9 + i)).join("") + '</div></details>' +
      '<p class="small muted">Optional practice. A stamp marks your work on the checkpoint. It does not add XP.</p>' +
      (stamped ? '<p class="answer">' + svg("check") + ' Unit stamp collected</p>' :
        '<form id="stamp" data-unit="' + unit + '"><label class="option"><input type="checkbox" required>' +
        'I worked through the checkpoint and checked my explanation.</label>' +
        '<div class="actions"><button class="primary">Collect stamp' + svg("award") + '</button></div></form>') +
      '<div class="actions">' + action("roll", svg("die") + "Roll again", "secondary") +
      action("jump:" + u.level, "Go to Level " + u.level, "text") + '</div>');
  }
  const workshops = {
    P: ["Two ways to get zero", "two-ways-to-get-zero"],
    L: ["Defend the twist", "defend-the-twist"],
    A: ["Defend the center", "defend-the-center"],
    G: ["Defend the family", "defend-the-family"],
    S: ["Defend the spectrum", "defend-the-spectrum"],
    C: ["Defend the three legs", "defend-the-three-legs"],
    R: ["Defend the quartic", "defend-the-quartic"],
    U: ["Defend the probes", "defend-the-probes"],
    V: ["Defend the reconstruction", "defend-the-reconstruction"],
    W: ["Defend the splitting rule", "defend-the-splitting-rule"]
  };
  function paths() {
    return '<details class="paths"><summary>First Class and the eleven study paths</summary>' +
      '<p>Choose a path to see its SkillPaks in order and find the corresponding levels.</p>' +
      '<div class="path-grid">' + Array.from(new Set(g.paks.map(id => id[0]))).map(code => {
        const ids = g.paks.filter(id => id[0] === code);
        return action("path:" + code, '<span>' + esc(course.paks[ids[0]].route) + '</span><small>' +
          ids.filter(id => state.paks.includes(id)).length + ' / ' + ids.length + '</small>' + svg("arrow"), "secondary");
      }).join("") + '</div></details>';
  }
  function pathGuide(code) {
    const ids = g.paks.filter(id => id[0] === code);
    const first = course.paks[ids[0]];
    const workshop = workshops[code];
    const name = code === "F" ? first.route : first.route + " path";
    show(title(ids.length + (ids.length === 1 ? " SkillPak" : " SkillPaks") + " · " +
      ids.flatMap(id => course.paks[id].lessons).length + " lessons", name) +
      '<div class="path-stops">' + ids.map(id => {
        const n = g.home(id);
        return '<div>' + action("pak:" + id, (state.paks.includes(id) ? svg("check") : svg("book")) +
          esc(course.paks[id].title), "text") + action("jump:" + n, short(n) + svg("arrow"), "secondary") + '</div>';
      }).join("") + '</div>' +
      '<div class="actions">' + link(code === "F" ? first.source : first.source.split("#")[0], "Open path guide", "text") +
      '</div>' + (workshop ? '<div class="answer"><b>Play as a party</b>' +
        '<p>Choose one player to keep the teacher key. The others defend a solution together. Switch roles for the next problem.</p>' +
        link("output/pdf/" + workshop[1] + ".pdf", workshop[0] + " · PDF", "text") + '</div>' : ""));
  }
  function library() {
    const options = [["all", "All " + count(course.lessons.length) + " lessons"], ["main", "Main adventure · " + mainId.size],
      ["side", "Side readings · " + (course.lessons.length - mainId.size)],
      ...trials.map((t, i) => [String(i + 1), short(i + 1) + " · " + t[0]])];
    main.innerHTML = '<div class="intro"><div class="over">130 units · 13 volumes</div><h1>Lesson library</h1>' +
      '<p>Look up a lesson to find its SkillPak or side quest. All lessons are open at every level.</p></div>' +
      '<div class="filters"><label>Search lessons<span>' + svg("search") +
      '<input type="search" id="search" placeholder="Number, title or topic" autocomplete="off" value="' + esc(query) +
      '"></span></label><label>Show<select id="scope">' + options.map(([key, label]) => '<option value="' + key + '"' +
        (key === filter ? " selected" : "") + '>' + esc(label) + '</option>').join("") + '</select></label>' +
      action("clear", "Clear", "secondary") + '</div>' + paths() + '<div id="results"></div>';
    listLessons();
  }
  function listLessons() {
    const term = query.trim().toLowerCase().replace(/^#/, "");
    const rows = [];
    for (let n = 1; n <= course.lessons.length; n++) {
      const id = mainId.get(n);
      const unit = inUnit(n);
      const u = course.units[unit - 1];
      const level = homeLevel(n);
      if ((filter === "main" && !id) || (filter === "side" && id) || (Number(filter) && level !== Number(filter))) continue;
      const pak = course.paks[id];
      const haystack = [course.lessons[n - 1][0], u.title, pak?.route, pak?.title].join(" ").toLowerCase();
      if (term && (/^\d+$/.test(term) ? Number(term) !== n : !haystack.includes(term))) continue;
      rows.push({n, id, level, unit});
    }
    const start = resultPage * 12;
    const slice = rows.slice(start, start + 12);
    const status = rows.length ? (start + 1) + "–" + (start + slice.length) + " of " + count(rows.length) +
      (rows.length === 1 ? " lesson" : " lessons") : "No matches. Clear the filters or try a shorter term.";
    const html = slice.map(({n, id, level, unit}) => {
      const label = id ? "SkillPak · " + course.paks[id].title : "Side quest · Unit " + unit;
      return '<li>' + reading(n) + action(id ? "pak:" + id : "unit:" + unit, esc(label), "text") +
        action("jump:" + level, short(level) + svg("arrow"), "secondary") + '</li>';
    }).join("");
    $("#results").innerHTML = '<p role="status" tabindex="-1">' + status + '</p><ul class="shelf">' + html +
      '</ul><div class="actions">' + (start ? action("prev", "Previous 12", "secondary") : "") +
      (rows.length > start + 12 ? action("more", "Next 12" + svg("arrow"), "secondary") : "") + '</div>';
    refreshReads();
    live.textContent = status;
  }
  function character() {
    const [role, icon, , approach] = g.roles[state.role];
    const current = g.region(here());
    const total = g.xp(state);
    const records = g.belts.map(([name, land, , relic, goal], i) => {
      const n = g.stripes(state, i);
      return '<div class="record">' + badge(i) + '<div><strong>' + name + ' Belt</strong><p>' + esc(goal) +
        '</p><small>' + stripes(i) + n + ' / ' + g.capacity(i) + ' stripes</small></div><div class="relic">' +
        (n === g.capacity(i) ? svg(keepsake[i]) + relic : "Levels " + g.first(i) + "–" + g.end(i)) + '</div>' +
        action("belt:" + i, svg("arrow"), "round", 'aria-label="Visit ' + esc(land) + '"') + '</div>';
    }).join("");
    const journal = state.trials.map((record, index) => '<details><summary>' + short(index + 1) + ' · ' +
      esc(trials[index][1]) + '</summary><p>Checked ' + (record.check === "solo" ? "independently" : "with a partner") +
      '</p>' + (record.note ? '<p class="note">' + esc(record.note) + '</p>' : "") +
      action("trial:" + (index + 1), "Review defense", "text") + '</details>').join("");
    main.innerHTML = '<div class="section-head intro"><div><div class="over">TENSOR · SkillPaks character sheet</div><h1>' + esc(hero()) +
      '</h1><p>' + (state.name ? role + ' · ' : '') + short(here()) + ' · ' + tier(here()) + '</p>' +
      (earnedBlack() ? '<p class="seminar-rank">Black Belt earned at Level 20' +
        (defended() ? " · Seminar defended at Level 24" : "") + (recovered() ? " · Red IV at Level 28" : "") +
        (isDone() ? " · Copper IV at Level 32" : "") + "</p>" : "") + '</div>' +
      '<div class="actions">' + action("edit", "Edit character", "secondary") +
      action(isDone() ? "black" : "resume", (isDone() ? "Graduation" : "Resume") + svg("arrow"), "primary") +
      '</div></div><div class="profile"><div class="stats"><div class="avatar">' + svg(icon) + badge(current) +
      '</div><div><b>' + count(total) + '</b> XP</div><div><b>' + state.paks.length + '/' + g.paks.length + '</b> SkillPaks</div>' +
      '<div><b>' + state.trials.length + '/' + g.last + '</b> Trials</div><div><b>' + state.stamps.length + '/' + course.units.length + '</b> Stamps</div></div>' +
      '<div class="records">' + records + '</div></div>' +
      '<div class="twins"><section class="paper"><h2>' + role + ' skills</h2><p>' + approach + '</p>' +
      g.roles.map(([name, ico, label], i) => {
        const n = state.paks.filter(id => g.specialty(id) === i).length;
        return '<div class="skill">' + svg(ico) + '<div>' + label + '<progress aria-label="' + name +
          ' SkillPaks" value="' + n + '" max="' + g.last + '"></progress></div>' + n + ' / ' + g.last + '</div>';
      }).join("") + '</section><section class="paper saves"><h2>Keep your journey</h2><p>' +
      (storageOK && !lockedSave ? 'Progress stays in this browser. Export before clearing data, moving devices or switching to a new address.' :
        'This tab is not saving. Export your character before leaving.') +
      '</p><div class="actions">' + action("export", svg("download") + "Export save", "secondary") +
      action("import", svg("upload") + "Import save", "secondary") + action("print", svg("print") + "Print belt card", "text") +
      '</div><input id="save-file" type="file" accept="application/json,.json" hidden>' +
      '<p id="io" role="status" class="small"></p>' +
      action("fresh", "Start a new character", "text") + '</section></div>' +
      '<section class="paper journal-log"><h2>Field journal</h2>' + (journal || '<p>Your notes appear here as you clear trials.</p>') +
      '<h3>Side quest stamps</h3><div class="stamps">' + (state.stamps.length ?
        [...state.stamps].sort((a, b) => a - b).map(u => action("unit:" + u, svg("check") + "Unit " + u, "stamp")).join("") :
        action("roll", svg("die") + "Roll your first quest", "secondary")) +
      '</div></section><p class="muted">A self-checked record of the main adventure. Course reading marks are separate.</p>';
  }
  function editCharacter() {
    show(title("Choose your approach", "Edit character") +
      '<form id="profile"><label>Adventurer name <span class="muted small">Optional · use a nickname</span>' +
      '<input type="text" name="name" maxlength="32" autocomplete="off" placeholder="Traveler" value="' + esc(state.name) + '"></label>' +
      '<fieldset><legend>Choose a class</legend><p>Your class recommends the first SkillPak at each level. Switch any time without losing progress.</p>' +
      g.roles.map(([role, icon, , approach], i) => '<label class="option"><input type="radio" name="role" value="' +
        i + '"' + (state.role === i ? " checked" : "") + '>' + svg(icon) + '<span><b>' + role +
        '</b><br>' + esc(approach) + '</span></label>').join("") +
      '</fieldset><div class="actions"><button class="primary">Save character</button></div></form>');
  }
  let pending = null;
  function exportSave() {
    const file = new Blob([JSON.stringify(state, null, 2)], {type: "application/json"});
    const a = document.createElement("a");
    const ref = URL.createObjectURL(file);
    a.href = ref;
    a.download = "TENSOR-SkillPaks-" + g.xp(state) + "XP.json";
    a.click();
    setTimeout(() => URL.revokeObjectURL(ref), 10000);
    $("#io").textContent = "Save prepared. It includes your nickname and field notes. Keep your copy private.";
  }
  async function importSave(input) {
    pending = null;
    const file = input.files[0];
    if (!file) return;
    input.value = "";
    try {
      if (file.size > 160000) throw new Error();
      const restored = g.restore(JSON.parse(await file.text()));
      if (currentView !== "character" || panel.open || !input.isConnected) return;
      pending = restored;
      show(title("Import character", restored.name || g.roles[restored.role][0]) +
        '<p>' + g.belt(restored) + ' Belt · ' + g.xp(restored) + ' XP · ' + restored.stamps.length + ' stamps</p>' +
        '<p>This replaces the current character and field notes (' + g.xp(state) + ' XP). Export your current save first if you want to keep both.</p>' +
        '<div class="actions">' + action("replace", "Replace character", "primary") +
        action("close", "Cancel", "secondary") + '</div>');
    } catch {
      if ($("#io")) $("#io").textContent = "Unable to import this file. Use a SkillPaks JSON save. Your current character is unchanged.";
    }
  }

  panel.addEventListener("close", () => {
    if (panel.open) return;
    encounter = null;
    pending = null;
    $("#panel-body").replaceChildren();
    if (document.activeElement === document.body) main.focus({preventScroll: true});
  });
  document.addEventListener("click", event => {
    const button = event.target.closest("button[data-action]");
    if (!button) return;
    const [cmd, arg] = button.dataset.action.split(":");
    const n = Number(arg);
    switch (cmd) {
      case "resume": selectLevel(here()); break;
      case "level": selectLevel(n, false); break;
      case "jump": selectLevel(n); break;
      case "belt": {
        const focus = currentView === "map";
        selectLevel(g.region(here()) === n ? here() : g.first(n), !focus);
        if (focus) document.querySelector('[data-action="belt:' + n + '"]').focus({preventScroll: true});
        break;
      }
      case "map": case "character": case "library": navigate(cmd); break;
      case "nearby":
        query = ""; filter = arg; resultPage = 0;
        navigate("library");
        break;
      case "help": help(); break;
      case "close": panel.close(); break;
      case "black": black(); break;
      case "path": pathGuide(arg); break;
      case "pak": openPak(arg); break;
      case "trial": openTrial(n); break;
      case "replay": start(null, n); break;
      case "challenge": start(arg); break;
      case "compare": compare(); break;
      case "roll": {
        const {unit, face} = g.detour(state, currentView === "map" ? selected : here());
        unitQuest(unit, face);
        break;
      }
      case "unit": unitQuest(n); break;
      case "edit": editCharacter(); break;
      case "clear":
        query = ""; filter = "all"; resultPage = 0;
        library(); $("#search").focus();
        break;
      case "prev": case "more":
        resultPage += cmd === "more" ? 1 : -1;
        listLessons();
        $("#results p").focus();
        $("#results").scrollIntoView({block: "start"});
        break;
      case "fresh":
        show(title("New adventure", "Start a new character?") +
          '<p>This replaces your current SkillPaks character, notes and stamps on this browser. Your TENSOR lesson marks are separate.</p>' +
          '<p>To play again later, cancel and export your current save first.</p>' +
          '<form id="fresh"><label class="option"><input type="checkbox" required>I am ready to replace this character.</label>' +
          '<div class="actions">' + action("close", "Cancel", "secondary") +
          '<button class="primary">Begin at White I</button></div></form>');
        break;
      case "export": exportSave(); break;
      case "import": $("#save-file").click(); break;
      case "replace":
        if (pending) {
          save(pending);
          pending = null;
          selected = here();
          navigate("character");
          $("#io").textContent = "Character imported.";
        }
        break;
      case "print": window.print(); break;
    }
  });
  document.addEventListener("input", event => {
    if (event.target.id === "search") {
      query = event.target.value;
      resultPage = 0;
      listLessons();
    }
    if (event.target.form?.id === "attempt") $("#feedback").hidden = true;
  });
  document.addEventListener("change", event => {
    if (event.target.id === "scope") {
      filter = event.target.value;
      resultPage = 0;
      listLessons();
    }
    if (event.target.id === "save-file") importSave(event.target);
  });
  panel.addEventListener("submit", event => {
    event.preventDefault();
    const form = event.target;
    if (form.id === "attempt") checkAnswer(form);
    if (form.id === "claim") claim(form);
    if (form.id === "fresh") {
      save(g.blank());
      selected = 1;
      navigate("character");
      editCharacter();
    }
    if (form.id === "profile") {
      const data = new FormData(form);
      save(g.restore({...state, name: data.get("name").trim(), role: Number(data.get("role"))}));
      navigate("character");
    }
    if (form.id === "stamp") {
      const unit = Number(form.dataset.unit);
      save(g.stamp(state, unit));
      if (currentView === "character") character();
      show('<div class="reward">' + svg("award") + '</div>' + title("Side quest complete", "Unit " + unit + " stamped") +
        '<p>' + state.stamps.length + ' of ' + course.units.length + ' stamps collected.</p><div class="actions">' +
        action("roll", svg("die") + "Roll again", "secondary") +
        action("resume", "Resume adventure", "primary") + '</div>', "celebrate");
    }
  });
  window.addEventListener("hashchange", () => {
    const level = linkedLevel();
    if (level) selectLevel(level);
  });
  navigate("map", false);
})();
