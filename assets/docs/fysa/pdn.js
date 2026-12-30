// Simulated points from FYSA Accurate. Keep the same time cursor across all time views.
(() => {
  const plot = document.querySelector("[data-pdn]");
  if (!plot) return;
  const data = JSON.parse(plot.querySelector("script").textContent);
  const select = plot.querySelector("select");
  const chart = plot.querySelector("svg");
  const strip = plot.querySelector("input");
  const position = plot.querySelector(".pdn-position");
  const values = plot.querySelector(".pdn-values");
  const jump = plot.querySelector("button");
  const caption = plot.querySelector("figcaption");
  const rails = ["VR1", "VR2", "VR3"];
  const current = {
    label: "Port current", names: ["Port 1", "Port 2", "Port 3"], unit: "mA",
    ticks: [0, 5, 10, 15, 20, 25],
    note: "Positive current flows into the load. Port 3 draws less than 0.01 mA."
  };
  const droop = {
    label: "Rail droop", names: rails, unit: "mV", ticks: [-15, -10, -5, 0, 5, 10, 15, 20],
    note: "Droop is 1.8 V minus the rail voltage. Negative values indicate a rise above nominal."
  };
  const switching = plot.dataset.pdn === "switching";
  const modes = switching ? [
    ...[2, 0, 1].map(i => ({
      ...droop, label: rails[i] + " droop", ticks: [-20, -10, 0, 10, 20, 30],
      names: data.cases.map(run => run.delay_ps + " ps"),
      traces: data.cases.map(run => run.droop_mv[i]),
      note: "The red dashed line marks the " + data.limit_mv + " mV limit. The table below covers the full 254 ns run."
    })),
    ...data.cases.map(run => ({
      ...current, label: "Port current · " + run.delay_ps + " ps", traces: run.current_ma
    }))
  ] : [
    {...droop, traces: data.droop_mv},
    {...current, traces: data.current_ma},
    {
      label: "Transfer impedance", names: ["Z31", "Z32"], unit: "mΩ", frequency: true,
      ticks: [0, 200, 400, 600, 800, 1000], traces: data.z_mohm,
      note: "Magnitude on a logarithmic frequency axis. The cursor shows magnitude and phase at each model frequency."
    }
  ];
  modes.forEach((mode, i) => select.add(new Option(mode.label, i)));

  function hz(value) {
    const unit = Math.min(3, Math.floor(Math.log10(value) / 3));
    return Number((value / 1000 ** unit).toPrecision(4)) + " " + ["Hz", "kHz", "MHz", "GHz"][unit];
  }

  // Both time and log-frequency are uniformly sampled in these two datasets.
  const peak = switching ? data.cases[0].droop_mv[2] : data.droop_mv[2];
  const reference = {time: peak.indexOf(Math.max(...peak)), frequency: data.frequency_hz?.indexOf(1e8)};
  const index = {...reference};
  const height = 254, top = 33, bottom = height - 34;
  let mode, domain, axis, width, left, right, x, y, cursor, dots, readings;

  function svg(tag, attributes, text) {
    const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
    for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value);
    if (text !== undefined) node.textContent = text;
    chart.append(node);
    return node;
  }

  function inspect(i) {
    index[domain] = i;
    strip.value = i;
    const xValue = mode.frequency ? hz(axis[i]) : axis[i].toFixed(2) + " ns";
    position.textContent = xValue;
    cursor.setAttribute("x1", x(i));
    cursor.setAttribute("x2", x(i));
    const summary = mode.traces.map((trace, k) => {
      dots[k].setAttribute("cx", x(i));
      dots[k].setAttribute("cy", y(trace[i]));
      let value = (Math.abs(trace[i]) < .005 ? 0 : trace[i]).toFixed(2) + " " + mode.unit;
      if (mode.frequency) value += " ∠\u00a0" + data.phase_deg[k][i].toFixed(2) + "°";
      readings[k].textContent = value;
      return mode.names[k] + " " + value;
    });
    strip.setAttribute("aria-valuetext", [xValue, ...summary].join(", "));
  }

  function draw() {
    width = chart.clientWidth;
    if (!width) return;
    chart.replaceChildren();
    chart.setAttribute("viewBox", "0 0 " + width + " " + height);
    left = mode.frequency ? 41 : 33;
    right = width - (mode.frequency ? 32 : 16);
    const span = right - left;
    const ticks = mode.ticks;
    const step = ticks[1] - ticks[0];
    const low = ticks[0] - step * .45, high = ticks.at(-1) + step * .18;
    x = i => left + span * i / (axis.length - 1);
    y = value => top + (high - value) / (high - low) * (bottom - top);
    const line = (x1, y1, x2, y2, name) => svg("line", {x1, y1, x2, y2, class: name});
    const label = (a, b, text, anchor) => svg("text", {x:a, y:b, "text-anchor":anchor}, text);
    const quantity = mode.frequency && width < 420 ? "|Z|" : mode.label.split(" · ")[0];
    label(left, 18, quantity + " (" + mode.unit + ")", "start");
    label(right, 18, mode.frequency ? "Frequency" : "Time (ns)", "end");
    ticks.forEach(t => {
      line(left, y(t), right, y(t), t === 0 ? "zero" : "grid");
      label(left - 7, y(t) + 4, t, "end");
    });
    if (mode.frequency) {
      // Reserve space for the final 100 GHz label on small screens.
      const decades = width < 300 ? [0, 5, 11] : width < 460 ? [0, 4, 8, 11] : [0, 2, 4, 6, 8, 11];
      for (const d of decades) {
        const px = left + span * d / 11;
        line(px, top, px, bottom, "grid");
        label(px, height - 10, hz(10 ** d), "middle");
      }
    } else {
      const last = Math.round(axis.at(-1));
      const interval = switching ? 7 : (width < 460 ? 4 : 2);
      for (let t = 0; t <= last; t += interval) {
        const px = left + span * Math.min(t / axis.at(-1), 1);
        line(px, top, px, bottom, "grid");
        label(px, height - 10, t, "middle");
      }
    }
    if (switching && mode.unit === "mV") {
      line(left, y(data.limit_mv), right, y(data.limit_mv), "limit");
    }
    mode.traces.forEach((trace, k) => {
      const points = trace.map((value, i) => x(i).toFixed(2) + "," + y(value).toFixed(2));
      svg("polyline", {points: points.join(" "), class: "trace series-" + k});
    });
    cursor = line(0, top, 0, bottom, "cursor");
    dots = mode.traces.map((_, k) => svg("circle", {r:4, class:"series-" + k}));
    inspect(index[domain]);
  }

  function change() {
    mode = modes[select.selectedIndex];
    domain = mode.frequency ? "frequency" : "time";
    axis = mode.frequency ? data.frequency_hz : data.time_ns;
    strip.max = axis.length - 1;
    strip.setAttribute("aria-label", mode.frequency ? "Frequency cursor" : "Time cursor");
    jump.textContent = mode.frequency ? "Go to 100 MHz" : "Go to " + axis[reference.time] + " ns";
    chart.setAttribute("aria-label", mode.label + " for " + mode.names.join(", ") + ". " + mode.note);
    caption.textContent = mode.note + " Select a point or move the slider to inspect a sample.";
    values.replaceChildren();
    readings = mode.names.map((name, i) => {
      const item = document.createElement("span");
      item.className = "series-" + i;
      const value = document.createElement("b");
      item.append(name, value);
      values.append(item);
      return value;
    });
    draw();
  }

  function point(event) {
    const ratio = (event.clientX - chart.getBoundingClientRect().left - left) / (right - left);
    inspect(Math.round(Math.max(0, Math.min(1, ratio)) * (axis.length - 1)));
  }
  chart.addEventListener("pointerdown", event => {
    chart.setPointerCapture(event.pointerId);
    point(event);
  });
  chart.addEventListener("pointermove", event => {
    if (chart.hasPointerCapture(event.pointerId)) point(event);
  });
  strip.addEventListener("input", () => inspect(strip.valueAsNumber));
  jump.addEventListener("click", () => inspect(reference[domain]));
  select.addEventListener("change", change);
  plot.querySelector(".pdn-live").hidden = false;
  change();
  plot.classList.add("ready");
  new ResizeObserver(() => { if (width !== chart.clientWidth) draw(); }).observe(chart);
})();
