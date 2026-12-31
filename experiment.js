// Volume V. Every experiment starts with a printable result in the page.
const experiment = (() => {
  const green = "#08614e";
  const rust = "#a44320";
  const ink = "#133830";

  function signed(value) {
    return String(value).replace("-", "−");
  }

  function label(x, y, text, color = ink, size = 18, anchor = "middle") {
    return '<text x="' + x + '" y="' + y + '" fill="' + color +
      '" font-size="' + size + '" text-anchor="' + anchor + '">' + text + '</text>';
  }

  function line(x1, y1, x2, y2, color = "#acc4b3", width = 1.5) {
    return '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 +
      '" stroke="' + color + '" stroke-width="' + width + '"/>';
  }

  function point(x, y, radius, color = green) {
    return '<circle cx="' + x + '" cy="' + y + '" r="' + radius + '" fill="' + color + '"/>';
  }

  // Inputs to the charts are numbers and short labels authored in the lesson.
  function bars(title, rows) {
    const values = rows.map(row => row[1]);
    const low = Math.min(0, ...values);
    const scale = 157 / Math.max(1, Math.max(0, ...values) - low);
    const origin = 165 - low * scale;
    const gap = 190 / rows.length;
    let svg = label(200, 30, title, ink, 19) + line(origin, 47, origin, 239, ink);
    rows.forEach(([name, value], index) => {
      const y = 47 + (index + 0.5) * gap;
      const edge = origin + value * scale;
      const color = index % 2 ? rust : green;
      svg += label(15, y + 6, name, ink, 17, "start");
      svg += value ? line(origin, y, edge, y, color, Math.min(20, gap * 0.55)) : point(edge, y, 4, color);
      svg += label(edge + (value < 0 ? -7 : 7), y + 6, signed(value), color, 17, value < 0 ? "end" : "start");
    });
    return svg;
  }

  function run(calculate) {
    const lab = document.querySelector(".lab");
    const controls = lab.querySelector("fieldset");
    const inputs = Array.from(controls.querySelectorAll("select"));
    const figure = lab.querySelector("svg");
    const output = lab.querySelector("output");

    function update() {
      const {message, svg} = calculate(...inputs.map(input => Number(input.value)));
      figure.innerHTML = svg;
      figure.setAttribute("aria-label", message);
      output.textContent = message;
    }

    controls.addEventListener("change", update);
    controls.querySelector("button").addEventListener("click", () => {
      for (const input of inputs) input.selectedIndex = 0;
      update();
    });
    update();
    controls.hidden = false;
    lab.querySelector(".static-answer").hidden = true;
  }

  return {green, rust, ink, signed, label, line, point, bars, run};
})();
