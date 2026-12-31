/* Each comparison has its own clock. The video preset uses the desktop
   renderer's frames. The larger board has a switchable current overlay. */
document.querySelectorAll('.pulse').forEach(root => {
  const video = root.classList.contains('pulse-video');
  const data = video ? typeof fysaVideo !== 'undefined' && fysaVideo
                     : typeof fysaTransient !== 'undefined' && fysaTransient;
  if (!data) return;
  const duration = data.duration || 1000;
  const base = document.currentScript.src;
  const sources = video ? data.cases.map(run => 'transient-video-' + run.returns + '.png')
                        : ['transient-fields.png'];
  const sheets = sources.map(() => new Image());
  const panels = [...root.querySelectorAll('.pulse-case canvas')];
  const plot = root.querySelector('.pulse-plot canvas');
  const readings = root.querySelectorAll('.pulse-value');
  const time = root.querySelector('.pulse-time');
  const range = root.querySelector('input[type=range]');
  const arrows = root.querySelector('input[type=checkbox]');
  const play = root.querySelector('.pulse-play');
  const motion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const directions = video ? [] : data.cases.map(c => atob(c.direction));
  const last = data.time.length - 1;
  const curve = document.createElement('canvas');
  const colours = video ? ['#ffb66e', '#c0abff', '#5fe2d4'] : ['#ffb66e', '#5fe2d4'];
  const levels = video ? [-600,-400,-200,0,200,400] : [-160,-120,-80,-40,0,40];
  const axis = {left:37, right:10};
  let frame = Number(range.value);
  let playing = !motion.matches, visible = false, ready = false, timer;
  let plotWidth, plotHeight;

  // Oblique projection in local mm. The inner planes and feeds are separated
  // vertically for visibility, as in FYSA's exploded view.
  function project(x, y, z = 0) {
    return [250 + 13.4*(x-15) - 4.8*(y-7.5), 126 - 2.25*(x-15) - 7.5*(y-7.5) - z];
  }
  function path(ctx, points, colour, width = 1) {
    ctx.beginPath();
    points.forEach(([x,y], i) => i ? ctx.lineTo(x,y) : ctx.moveTo(x,y));
    ctx.strokeStyle = colour;
    ctx.lineWidth = width;
    ctx.stroke();
  }
  function board(canvas, side) {
    const c = canvas.getContext('2d');
    if (video) {
      const {columns, width, height} = data;
      c.drawImage(sheets[side], (frame % columns)*width, Math.floor(frame/columns)*height,
                  width, height, 0, 0, width, height);
      return;
    }
    c.setTransform(2,0,0,2,0,0);
    c.clearRect(0,0,500,252);
    c.lineJoin = c.lineCap = 'round';
    function sheet(z, fill) {
      path(c, [[0,0],[30,0],[30,15],[0,15],[0,0]].map(([x,y]) => project(x,y,z)), '#42729b', .8);
      c.fillStyle = fill;
      c.fill();
    }
    sheet(-23, '#0d263f');
    sheet(-15, '#133756');
    // Draw a single tile without reading pixels back, including for file:// pages.
    const columns = data.columns;
    const sx = (frame % columns) * 100;
    const sy = Math.floor((side * data.time.length + frame) / columns) * 50;
    c.save();
    c.transform(13.4, -2.25, -4.8, -7.5, ...project(0,0));
    c.drawImage(sheets[0], sx,sy,100,50, 0,0,30,15);
    c.restore();
    sheet(15, 'rgba(54,116,166,.06)');
    sheet(23, 'rgba(54,116,166,.025)');

    if (arrows.checked) {
      // Angles are of n cross H on the inner face of layer 2. Transform
      // both ends of each vector before drawing its arrowhead.
      const nx = 100/data.stride, ny = 50/data.stride;
      c.beginPath();
      for (let row=0; row<ny; row++) {
        for (let col=0; col<nx; col++) {
          const a = directions[side].charCodeAt((frame*ny + row)*nx + col);
          if (!a) continue;
          const theta = (a-1)*2*Math.PI/255;
          const x = (col+.5)*30/nx, y = (row+.5)*15/ny;
          const [u,v] = project(x, y, 15);
          const [p,q] = project(x+Math.cos(theta), y+Math.sin(theta), 15);
          const l = 5 / Math.hypot(p-u,q-v);
          const dx = (p-u)*l, dy = (q-v)*l;
          c.moveTo(u-dx,v-dy);
          c.lineTo(u+dx,v+dy);
          c.lineTo(u+dx*.34+dy*.44,v+dy*.34-dx*.44);
          c.moveTo(u+dx,v+dy);
          c.lineTo(u+dx*.34-dy*.44,v+dy*.34+dx*.44);
        }
      }
      c.strokeStyle = '#ecfeff';
      c.lineWidth = 1.05;
      c.stroke();
    }
    function post(x, y, height, colour) {
      const top = project(x,y,height);
      path(c, [project(x,y,-height),top], '#061523', 6);
      path(c, [project(x,y,-height),top], colour, 4);
      c.beginPath();
      c.ellipse(...top, 3.4,2.3,0,0,2*Math.PI);
      c.fillStyle = '#081824';
      c.fill();
      c.strokeStyle = colour;
      c.lineWidth = 1.6;
      c.stroke();
    }
    const copper = '#ffb35a';
    for (const [x,z] of [[0,23],[30,-23]]) {
      const line = [project(x,7.5,z),project(15,7.5,z)];
      path(c, line, '#4d311d', 6);
      path(c, line, copper, 4.7);
    }
    const posts = data.cases[side].returns;
    for (const [x,y] of posts) if (y>=7.5) post(x,y,15,'#6df6cf');
    post(15,7.5,23,copper);
    for (const [x,y] of posts) if (y<7.5) post(x,y,15,'#6df6cf');

    const [x,y] = project(...data.probe);
    c.beginPath();
    c.arc(x,y,4,0,Math.PI*2);
    c.fillStyle = '#0b1725';
    c.fill();
    c.strokeStyle = 'white';
    c.stroke();
    c.font = '600 13px monospace';
    c.lineWidth = 3;
    c.strokeStyle = '#0b1725';
    c.strokeText('P1',x+7,y-4);
    c.fillStyle = '#fff';
    c.fillText('P1',x+7,y-4);
  }

  // Cache all solver samples once per resize. Only the cursor changes per frame.
  const xAt = f => axis.left + f*(plotWidth-axis.left-axis.right);
  const yAt = mv => 10 + (levels.at(-1)-mv)/(levels.at(-1)-levels[0])*(plotHeight-32);
  function drawScope() {
    if (!plot.offsetWidth) return;
    plotWidth = plot.clientWidth;
    plotHeight = plot.clientHeight;
    const ratio = Math.min(devicePixelRatio || 1, 3);
    curve.width = plot.width = Math.round(plotWidth*ratio);
    curve.height = plot.height = Math.round(plotHeight*ratio);
    const c = curve.getContext('2d');
    c.scale(ratio,ratio);
    c.font = '11px monospace';
    c.fillStyle = '#b2c5d7';
    c.textAlign = 'right';
    for (const mv of levels) {
      const y = yAt(mv);
      path(c, [[xAt(0),y],[xAt(1),y]], mv ? '#22394f' : '#527090');
      c.fillText(mv,axis.left-7,y+3);
    }
    const ticks = plotWidth < 450 ? 2 : video ? 6 : 5;
    for (let i=0; i<=ticks; i++) {
      const x = xAt(i/ticks);
      path(c, [[x,10],[x,plotHeight-22]], '#253e54');
      c.textAlign = i===ticks ? 'right' : i ? 'center' : 'left';
      c.fillText((i*duration/ticks) + ' ps',x,plotHeight-5);
    }
    data.cases.forEach((run,i) => {
      // Solver readings are spaced uniformly at the centre of each time step.
      path(c, run.mv.map((v,k) => [xAt((k+.5)/run.mv.length),yAt(v)]), colours[i], 1.7);
    });
    drawCursor();
  }
  function drawCursor() {
    if (!plotWidth) return;
    const c = plot.getContext('2d');
    c.resetTransform();
    c.clearRect(0,0,plot.width,plot.height);
    c.drawImage(curve,0,0);
    c.scale(plot.width/plotWidth, plot.height/plotHeight);
    const x = xAt(data.time[frame]/duration);
    path(c, [[x,5],[x,plotHeight-20]], '#c0d2e9');
    data.cases.forEach((run,i) => {
      const value = run.mv[(run.samples || data.samples)[frame]];
      readings[i].textContent = value.toFixed(1) + ' mV';
      c.beginPath();
      c.arc(x,yAt(value),3.8,0,2*Math.PI);
      c.fillStyle = colours[i];
      c.fill();
      c.strokeStyle = '#081422';
      c.stroke();
    });
  }
  function draw() {
    panels.forEach(board);
    range.value = frame;
    time.textContent = data.time[frame].toFixed(1) + ' ps';
    range.setAttribute('aria-valuetext',time.textContent);
    drawCursor();
  }
  function advance() {
    frame = (frame+1) % data.time.length;
    draw();
    // Hold the two frames discussed in the tutorial for a closer look.
    const hold = video && (data.time[frame] === 115 || data.time[frame] === 350);
    timer = setTimeout(advance, hold ? 1050 : 75);
  }
  function update() {
    clearTimeout(timer);
    play.textContent = playing ? 'Pause' : 'Play';
    if (ready && visible && playing && !document.hidden) {
      timer = setTimeout(advance, 75);
    }
  }
  function seek(index) {
    playing = false;
    frame = Math.min(last, Math.max(0, Math.round(index)));
    update();
    draw();
  }
  function plotSeek(e) {
    const x = e.clientX - plot.getBoundingClientRect().left;
    seek((x - axis.left)/(xAt(1)-axis.left)*last);
  }
  plot.addEventListener('pointerdown', e => {
    plot.setPointerCapture(e.pointerId);
    plotSeek(e);
  });
  plot.addEventListener('pointermove', e => {
    if (plot.hasPointerCapture(e.pointerId)) plotSeek(e);
  });
  play.addEventListener('click', () => { playing = !playing; update(); });
  range.max = last;
  range.addEventListener('pointerdown', () => { playing = false; update(); });
  range.addEventListener('input', () => seek(+range.value));
  root.querySelectorAll('.pulse-jump').forEach(button => {
    button.addEventListener('click', () => seek(last * Number(button.dataset.ps || 265) / duration));
  });
  arrows?.addEventListener('change', draw);
  motion.addEventListener('change', () => { if (motion.matches) { playing = false; update(); } });
  document.addEventListener('visibilitychange', update);
  // Reserve room for the controls before the player scrolls into view.
  const live = root.querySelector('.pulse-live');
  live.hidden = false;
  let remaining = sheets.length;
  sheets.forEach(sheet => {
    sheet.addEventListener('error', () => { live.hidden = true; });
    sheet.addEventListener('load', () => {
      if (--remaining) return;
      ready = true;
      root.classList.add('ready');
      if (arrows) arrows.closest('label').hidden = false;
      draw();
      new ResizeObserver(drawScope).observe(plot);
      update();
    });
  });
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    if (visible && !sheets[0].hasAttribute('src')) {
      sheets.forEach((sheet, i) => { sheet.src = new URL(sources[i], base).href; });
    }
    update();
  }).observe(root);
});
