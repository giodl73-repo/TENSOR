// The character's rank is derived from completed encounters and consecutive trials.
// Course checkmarks, the active map, dice and the character's class never grant XP.
const campaign = (() => {
  "use strict";
  const belts = [
    ["White", "Valley of Origins", "valley", "The compass", "Count a curve and prove a match",
      "Morning light on a mill, a stone bridge, a brass astrolabe and a mountaintop observatory.",
      [[13, 63], [38, 50], [62, 35], [87, 23]]],
    ["Gold", "The Sun Coast", "coast", "The sun wheel", "Follow a local factor through a twist",
      "A coastal trail links a beacon, an island archive, a sun wheel and a cliffside citadel.",
      [[12, 63], [37, 46], [62, 34], [87, 23]]],
    ["Green", "Emerald Wilds", "grove", "The glass leaf", "Recover a curve from its traces",
      "Forest towers, an aqueduct over a waterfall, a greenhouse and a hanging temple.",
      [[14, 61], [38, 45], [62, 37], [86, 21]]],
    ["Blue", "The Northern Reach", "ice", "The crystal lens", "Move between an operator and its spectrum",
      "A fjord winds past a harbor, a bell tower, an ice cavern and a luminous castle.",
      [[12, 64], [37, 48], [62, 39], [86, 22]]],
    ["Purple", "The Astral Isles", "stars", "The star key", "Defend the same quartic by two routes",
      "Islands float among stars, from an airship port to an armillary sphere, a library and a radiant gate.",
      [[12, 63], [37, 47], [59, 36], [87, 23]]],
    ["Black", "Obsidian Meridian", "meridian", "The eclipse dial", "Identify a curve and defend a new prediction",
      "Twin towers, a glass wheel and silver arches lead across a dark lake to a telescope under an eclipse.",
      [[13, 64], [36, 48], [61, 36], [86, 22]]],
    ["Red", "The Hall of Mirrors", "canyon", "The ruby prism", "Decide when traces determine a representation",
      "A path through Vermilion Canyon passes a slanted gate, an amphitheater and three signal towers on its way to a ruby under a brass dome.",
      [[14, 65], [37, 52], [62, 36], [86, 21]]],
    ["Copper", "The Harbor of Bells", "harbor", null, "From local digits to global reciprocity",
      "A stone road winds past a tide house, a foundry, a great bronze bell and a navigation hall. Beyond them lie a glass garden and a distant belfry.",
      [[10, 66], [27, 55], [44, 44], [60, 34]]]
  ];
  const roles = [
    ["Scout", "compass", "Find a pattern", "Start with an example. Draw or tabulate what changes when you vary one input."],
    ["Artificer", "hammer", "Build a model", "Construct the object in a small case. Label each step and test it on a second case."],
    ["Sage", "scroll", "Test a claim", "State your assumptions. Find a boundary case and say exactly what your evidence supports."]
  ];
  // Each row assigns the three paks at a level to Scout, Artificer and Sage.
  const specialties = [
    "012", "102", "012", "021", "021", "102", "210", "012", "120", "201",
    "201", "012", "012", "021", "120", "102", "021", "201", "012", "021",
    "012", "102", "210", "120",
    "012", "102", "012", "021",
    "102", "210", "021", "120"
  ];
  const die = [
    "Draw the smallest example you can make work.",
    "Try the same question with one number changed.",
    "Teach the checkpoint to a companion in three sentences.",
    "Give a wrong answer on purpose. Find the first place it breaks.",
    "Make a two-column table of inputs and outputs.",
    "Choose one symbol and explain what it measures.",
    "Find a hidden assumption. Try removing it.",
    "Write a one-sentence hint for the next traveler.",
    "Close the lesson and reconstruct the main calculation.",
    "Describe the same object with a picture and a formula.",
    "Trade roles with a partner or argue both sides of a claim.",
    "Predict an answer, then compare it to a computation.",
    "Pick two lessons from this unit. Find the step that connects them.",
    "Write a miniature riddle whose answer is the key idea.",
    "Test the edge case where something vanishes.",
    "Say which part is a definition and which part needs proof.",
    "Check an answer by a second route.",
    "Name one fact the example cannot establish.",
    "Build a five-minute chalkboard lesson around the checkpoint.",
    "Choose your own challenge and tell the party how to check it."
  ];
  const key = "tensor.skillpaks.v1";
  const paks = course.levels.flat();
  const home = id => Math.trunc(paks.indexOf(id) / 3) + 1;
  const specialty = id => Number(specialties[home(id) - 1][paks.indexOf(id) % 3]);
  // Old version-one characters keep their belt at 20 and continue directly to 21.
  const blackAt = 20;
  const seminarAt = 24;
  const recoveryAt = 28;
  const reciprocityAt = 32;
  const earnedBlack = s => s.trials.length >= blackAt;
  const last = course.levels.length;
  const level = s => Math.min(last, s.trials.length + 1);
  // Count every planned stripe, but expose only levels backed by readings and trials.
  const capacity = i => course.stripes[i];
  const first = i => 1 + course.stripes.slice(0, i).reduce((a, b) => a + b, 0);
  const end = i => Math.min(last, first(i + 1) - 1);
  const region = n => course.stripes.findIndex((_, i) => n >= first(i) && n <= end(i));
  const completesBelt = n => n === first(region(n) + 1) - 1;
  const belt = s => belts[region(level(s))][0];
  const stripes = (s, i) => Math.max(0, Math.min(capacity(i), s.trials.length + 1 - first(i)));
  const xp = s => 25 * (s.paks.length + s.trials.length);
  const available = (s, n) => course.levels[n - 1].filter(id => !s.paks.includes(id));
  const next = (s, n) => {
    const left = available(s, n);
    return left.find(id => specialty(id) === s.role) || left[0];
  };
  const blank = () => ({version: 1, name: "", role: 0, paks: [], trials: [], stamps: []});
  const unique = a => Array.isArray(a) && new Set(a).size === a.length;
  const plain = (value, length) => typeof value === "string" && value.length <= length;
  function restore(s) {
    // Only import known fields. Validate the full chain before touching the last save.
    const bad = () => { throw new Error("This is not a valid TENSOR SkillPaks save."); };
    if (!s || s.version !== 1 || !plain(s.name, 32) || ![0, 1, 2].includes(s.role)
        || !unique(s.stamps) || s.stamps.some(i => !Number.isInteger(i) || i < 1 || i > course.units.length)
        || !Array.isArray(s.trials) || s.trials.length > last || !unique(s.paks)
        || s.paks.some(id => !paks.includes(id) || home(id) > level(s))) bad();
    const trials = s.trials.map((entry, i) => {
      if (!entry || !["solo", "party"].includes(entry.check) || !plain(entry.note, 800)
          || available(s, i + 1).length) bad();
      return {check: entry.check, note: entry.note};
    });
    return {version: 1, name: s.name, role: s.role, trials, paks: [...s.paks], stamps: [...s.stamps]};
  }
  function correct(key, value) {
    if (Array.isArray(key)) return value === key[0];
    const text = String(value).trim().replace("−", "-");
    return /^[+-]?\d+$/.test(text) && Number(text) === key;
  }
  function pass(s, id, answer) {
    if (!paks.includes(id) || home(id) !== level(s) || s.paks.includes(id)
        || !correct(encounters[id][1], answer)) return s;
    return restore({...s, paks: [...s.paks, id]});
  }
  function graduate(s, n, answer, check, note) {
    if (n !== s.trials.length + 1 || n > last || available(s, n).length
        || !correct(trials[n - 1][4], answer)) return s;
    return restore({...s, trials: [...s.trials, {check, note}]});
  }
  function stamp(s, unit) {
    if (s.stamps.includes(unit)) return s;
    return restore({...s, stamps: [...s.stamps, unit]});
  }
  function detour(s, n, random = Math.random) {
    const pool = course.units.map((u, i) => ({...u, number: i + 1}));
    const local = pool.filter(u => u.level === n);
    const fresh = list => list.filter(u => !s.stamps.includes(u.number));
    const choices = [fresh(local), fresh(pool.filter(u => region(u.level) === region(n))),
      fresh(pool), local].find(a => a.length);
    const face = Math.floor(random() * 20) + 1;
    return {unit: choices[Math.floor(random() * choices.length)].number, face};
  }
  return {key, belts, roles, paks, die, blackAt, seminarAt, earnedBlack, last, blank, restore, correct, pass, graduate, stamp,
    level, region, stripes, belt, xp, home, specialty, available, next, detour,
    recoveryAt, reciprocityAt, first, end, capacity, completesBelt};
})();
