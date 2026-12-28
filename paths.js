(() => {
"use strict";
const root = document.getElementById("paths");
const copy = window.academyPathCopy;
if (!root || !copy) return;
const find = query => root.querySelector(query);
const art = find(".path-art"), panel = find(".path-text"), steps = find(".path-next");
const select = find("#path-lang"), pause = find("#path-pause"), replay = find("#path-replay");
const modes = [...root.querySelectorAll(".path-mode button")];
const options = [...root.querySelectorAll(".path-options button")];
const reduced = matchMedia("(prefers-reduced-motion: reduce)");
const requested = new URLSearchParams(location.search).get("lang");
let lang = Object.hasOwn(copy, requested) ? requested : document.documentElement.lang;
let project = false, pick = 1;
let paused = false, visible = !("IntersectionObserver" in window);
const type = {fa:"arabic", ar:"arabic", hi:"dev", "zh-CN":"sc", ko:"kr", ja:"jp"};
const startScenes = ["explore", "purpose", "choose"], projects = ["data", "books", "photos"];
for (const [id, [labels]] of Object.entries(copy)) {
  const item = new Option(labels[0], id);
  item.lang = id;
  select.add(item);
}
const element = (tag, text, cls="") => {
  const node = document.createElement(tag);
  node.className = cls;
  node.textContent = text;
  return node;
};
const sentence = lines => lines.join(lang==="ja" || lang==="zh-CN" ? "" : " ");
function tool(button, label) {
  button.title = label;
  button.setAttribute("aria-label", label);
}
function syncMotion() {
  const still = reduced.matches;
  root.classList.toggle("is-still", still || !visible || paused);
  pause.hidden = replay.hidden = still;
  tool(pause, copy[lang][0][paused ? 6 : 5]);
  pause.innerHTML = '<svg aria-hidden="true" viewBox="0 0 24 24">' +
    (paused ? '<path d="M7 4v16l12-8Z"/>' : '<path d="M8 5v14m8-14v14" stroke-width="3"/>') + '</svg>';
  if (fly) {
    if (still || root.classList.contains("static-frame")) fly.finish();
    else if (fly.playState!=="finished") {
      if (visible && !paused) fly.play();
      else fly.pause();
    }
  }
}

let fly;
function launch() {
  // Sample the tangent to bank the plane through the loop. Each path ends at its destination.
  const path = find(".flight-guide"), plane = find(".plane");
  const distance = path.getTotalLength(), frames = [];
  let previous;
  for (let i=0; i<=140; ++i) {
    const t = i / 140, d = distance * (1 - (1-t)**1.55);
    const pos = path.getPointAtLength(d);
    const a = path.getPointAtLength(Math.max(0,d-1));
    const b = path.getPointAtLength(Math.min(distance,d+1));
    let angle = Math.atan2(b.y-a.y,b.x-a.x) * 180/Math.PI;
    if (previous!==undefined) angle += 360 * Math.round((previous-angle)/360);
    previous = angle;
    frames.push({transform:`translate(${pos.x}px,${pos.y}px) rotate(${angle}deg) scale(${.62+.31*t})`});
  }
  fly = plane.animate(frames,{duration:4500,fill:"both"});
  syncMotion();
}
function render() {
  const [ui, flow, courses] = copy[lang];
  const [title, unsure, subject, decided, compare, reflection, choice, plan] = flow;
  const scene = (project ? projects : startScenes)[pick];
  root.dir = ["fa","ar"].includes(lang) ? "rtl" : "ltr";
  root.lang = lang;
  root.dataset.face = type[lang] || "latin";
  root.dataset.scene = scene;
  select.value = lang;
  select.setAttribute("aria-label", ui[8]);
  tool(replay, ui[7]);
  find("#path-title").textContent = ui[1];
  modes.forEach((b,i) => {
    b.textContent = ui[i+2];
    b.setAttribute("aria-pressed", i === +project);
  });
  const labels = project ? courses.slice(1) : [unsure,subject,decided];
  options.forEach((b,i) => {
    b.textContent = labels[i][0];
    b.setAttribute("aria-pressed", i===pick);
  });
  const add = (tag,text,cls) => panel.append(element(tag,text,cls));
  panel.replaceChildren();
  if (project) {
    const [branch,,,result] = labels[pick];
    add("div", "Python  /  "+branch, "path-kicker");
    add("h3",result);
    const examples = [
      ["sales.csv", "01-01, 120    01-23,  75\n02-04, 370    03-12, 275\n04-06, 480    05-05, 615", "01   02   03   04   05\n195  370  275  480  615"],
      ["books.http", 'GET /books/42    →   200 OK\n{ "title": "The Paper Sky" }', 'GET /books/96    →   404'],
      ["photos/", '2026-01-09_sun.jpg\n2026-02-13_sea.jpg', '01/2026-01-09_sun.jpg\n02/2026-02-13_sea.jpg']
    ];
    const [file, input, output] = examples[pick];
    const sample = element("pre","","path-sample");
    sample.dir = "ltr";
    sample.append(element("small",file),element("code",input),element("code",output));
    panel.append(sample);
  } else if (pick===1) {
    add("h3",compare[0]);
    const talk = element("div","","path-talk");
    for (const [question, answer] of [[subject[1],subject[2]],[compare[1],compare[2]],
      [sentence(compare.slice(3,5)),compare[5]]]) {
      const row = element("div","");
      row.append(element("p",question),element("strong",answer));
      talk.append(row);
    }
    const deeper = element("button","","deeper");
    deeper.type = "button";
    deeper.textContent = ui[4];
    deeper.setAttribute("aria-expanded","false");
    const extra = element("p",sentence(reflection.slice(1)),"deeper-text");
    extra.hidden = true;
    extra.id = "path-reflection";
    deeper.setAttribute("aria-controls", extra.id);
    deeper.onclick = () => {
      extra.hidden = !extra.hidden;
      deeper.setAttribute("aria-expanded",String(!extra.hidden));
    };
    panel.append(talk,deeper,extra);
  } else {
    add("div",title,"path-kicker");
    add("h3",labels[pick][0]);
    add("p",sentence(labels[pick].slice(1)),"path-lead");
    add("strong",choice[0]);
    add("p",choice[1]);
  }
  steps.replaceChildren();
  const timeline = project ? labels[pick].slice(1) : plan;
  timeline.forEach((item,i) => {
    const li = element("li","");
    const num = element("span",(i+1).toLocaleString(lang));
    li.append(num,document.createTextNode(item));
    steps.append(li);
  });
  if (fly) fly.cancel();
  root.classList.toggle("static-frame", paused);
  art.innerHTML = picture(scene);
  launch();
}

modes.forEach((button,i) => button.onclick = () => {
  if (+project===i) return;
  project = !!i;
  pick = project ? 0 : 1;
  render();
});
options.forEach((button,i) => button.onclick = () => { pick=i; render(); });
select.onchange = () => { lang=select.value; render(); };
pause.onclick = () => {
  paused=!paused;
  if (!paused && root.classList.contains("static-frame")) render();
  else syncMotion();
};
replay.onclick = () => {
  paused=false;
  if (root.classList.contains("static-frame")) { render(); return; }
  for (const animation of root.getAnimations({subtree:true})) animation.currentTime=0;
  syncMotion();
};
reduced.addEventListener("change",syncMotion);
if ("IntersectionObserver" in window) {
  new IntersectionObserver(([entry]) => {
    visible=entry.isIntersecting && entry.intersectionRatio>=.12;
    syncMotion();
  },{threshold:.12}).observe(root);
}
find(".path-tools").hidden = find(".path-stage").hidden = false;
render();

// The artwork is drawn in a 600 × 428 viewBox. No network or canvas is needed.
function picture(scene) {
  const tones = {explore:'#f9ba37', purpose:'#ff5339', choose:'#23b997', data:'#ffba2d', books:'#568be3', photos:'#2eb994'};
  const color = tones[scene], ink='#15191f', paper='#fff6df';
  const pine = (x,y,z) => `<use href="#route-pine" transform="translate(${x} ${y}) scale(${z})"/>`;
  const star = (x,y,z) => `<g transform="translate(${x} ${y}) scale(${z})"><path class="twinkle" fill="${ink}" d="M0-15Q0 0 11 0Q0 0 0 15Q0 0-11 0Q0 0 0-15Z"/></g>`;
  const wind = (x,y,w) => `<g transform="translate(${x} ${y}) scale(${w})"><path class="drift" fill="${paper}" stroke="${ink}" stroke-width="1.8" d="M0 19h89q7 0 5-5t-14-4H63C56-7 32-6 28 9H11Q1 9 0 19Z"/><path d="M39 26h60m-85 0h15" stroke="${ink}" stroke-width="1.7"/></g>`;
  const landscape = `
    <g class="distance">
      <path d="M-20 312 77 236 114 242 191 152 233 187 268 174 347 257 422 184 522 281 630 223V445H-20Z" fill="#9bbdb4" stroke="${ink}" stroke-width="3"/>
      <path d="m122 234 69-82 42 35 35-13 52 56-55-26-14 16-33-22-14 16-26-17-10 15-12-3Z" fill="${paper}"/>
      <path d="M-20 312 77 236 114 242 191 152 233 187 268 174 347 257 422 184 522 281 630 223M191 152l-5 25-35 47m117-50-19 20m45 17-28-18" fill="none" stroke="${ink}" stroke-width="3"/>
      <path d="M192 153 94 286 13 360h292l120-174-69 31-37 51-96-9-112 47Z" fill="url(#route-hatch)"/>
      <path d="M-10 281 61 254 109 268 136 255 280 322 447 208 535 251 621 236V453H-10Z" fill="#476e69" stroke="${ink}" stroke-width="3"/>
      <path fill="url(#route-dots)" d="M-10 281 61 254 109 268 136 255 280 322 447 208 535 251 621 236V453H-10Z"/>
      <g fill="${ink}">${Array.from({length:34},(_,i)=>pine(305+i*9,318-77*Math.sin(i/15)+12*Math.cos(i/6),.33+.28*(1+Math.sin(i*28)))).join('')}</g>
      <path d="M-20 315 Q105 251 249 312 Q336 348 460 251 Q512 219 647 268V458H-20Z" fill="#1e3b39" stroke="${ink}" stroke-width="3"/>
      <path d="M319 320q-78 3-135 35C145 384 302 347 304 380Q304 399 135 442H391C486 349 219 375 229 354Q230 342 319 320Z" fill="#ffefc0"/>
      <path d="M-10 267q110 66 138 115t86 48H-10ZM623 223q-81 17-113 98t-161 112h274Z" fill="${ink}"/>
      ${pine(30,323,2.4)}${pine(75,346,1.3)}${pine(102,362,1.8)}${pine(580,274,2.4)}${pine(522,331,1.47)}${pine(554,323,1.85)}${pine(479,392,1.4)}
      <g stroke="${paper}" stroke-width="1.4" fill="none" opacity=".8"><path d="M0 301q61 19 126 116M0 313q72 34 102 110M0 331q40 16 75 84M605 283q-44 12-92 82t-79 62m172-128q-33 14-87 87t-58 39m143-103q-35 30-88 106"/></g>
    </g>`;
  const flag = `<g transform="translate(191 152)" stroke="${ink}" stroke-width="3" stroke-linejoin="round"><path d="M0 0v-68"/><path class="flag" fill="#ee392b" d="M0-66q14-8 32-1t33 1l-9 12 7 11q-15 7-32 0t-31 1Z"/><circle cy="-70" r="4" fill="${paper}"/></g>`;
  const chart = `<g class="object" stroke="${ink}" stroke-width="4" stroke-linejoin="round">
    <g transform="rotate(-5 296 229)">
      <rect x="114" y="106" width="370" height="254" rx="14" fill="${ink}"/>
      <rect x="104" y="96" width="370" height="254" rx="14" fill="${paper}"/>
      <path d="M104 137h370" fill="none"/><circle cx="130" cy="117" r="6" fill="#fb5533"/><circle cx="152" cy="117" r="6" fill="#fabc31"/><circle cx="174" cy="117" r="6" fill="#49bb9c"/>
      <path d="M385 117h61m-313 199h311" stroke-linecap="round"/>
      <path d="M139 171h303M139 215h303M139 265h303" stroke-width="1" stroke-dasharray="4 4"/>
      ${[39,74,55,96,123].map((h,i)=>`<g class="bar" style="--i:${i}"><rect x="${151+i*60}" y="${316-h}" width="33" height="${h}" fill="${i===4?'#fc5637':'#ffc844'}"/><path fill="url(#route-hatch)" stroke="none" d="M${151+i*60} ${316-h}h12v${h}h-12z"/></g>`).join('')}
      <path class="plot" pathLength="1" d="M154 247 225 214 285 233 345 189 421 154m-24-2 24 2-8 22" fill="none" stroke="#dc301c" stroke-width="7" stroke-linecap="round"/>
    </g></g>`;
  const library = `<g class="object" stroke="${ink}" stroke-width="4" stroke-linejoin="round">
    <g transform="translate(261 125)">
      ${[0,1,2].map(i=>`<g transform="translate(0 ${i*69})"><g class="rack" style="--i:${i}">
        <path d="M0 10 41-14h176L185 10v56H0Z" fill="${ink}"/><path d="M185 10l32-24v53l-32 27Z" fill="#26649f"/>
        <rect y="8" width="185" height="55" rx="8" fill="#89c8fc"/>
        <circle class="led" cx="26" cy="35" r="10" fill="#69efb7"/><path d="M64 28h93m-93 14h62" stroke-linecap="round"/>
      </g></g>`).join('')}
    </g>
    ${[0,1,2].map(i=>`<g transform="translate(${125-i*12} ${301-i*39})"><g class="book-in" style="--i:${i}">
    <path d="M153 0H0a19 19 0 0 0 0 38h153v-9H0a10 10 0 0 1 0-20h153Z" fill="${['#fea933','#62ccae','#fa6045'][i]}"/><path d="M147 9H0a10 10 0 0 0 0 20h147q-6-10 0-20Z" fill="${paper}"/><path stroke-width="2" d="M59 18h76"/></g></g>`).join('')}
    <g class="packet"><path fill="${paper}" d="M83 90h91v102H83z"/><path d="M101 110h52m-52 15h31"/><path d="m105 155 13 15 33-29" fill="none" stroke="#108268" stroke-width="9"/></g>
  </g>`;
  const photos = `<g class="object" stroke="${ink}" stroke-width="4" stroke-linejoin="round">
    <path d="M142 339V151q0-12 12-12h97l30 32h147q14 0 14 14v154Z" fill="#14866b"/>
    ${[-24,0,23].map((a,i)=>`<g transform="rotate(${a} 300 353)"><g class="fan" style="--i:${i}">
    <path d="M218 81h159v202H218Z" fill="#fffdf3"/>
    <path d="M232 96h130v137H232Z" fill="${['#fdbf85','#9edff8','#253861'][i]}"/>
    <circle cx="${i===0?265:312}" cy="130" r="20" fill="${['#ef4e2c','#ffcc3b','#fff7db'][i]}"/>
    <path d="M232 195l46-43 28 35 25-16 31 25v37H232Z" fill="${['#594c53','#268d78','#859de1'][i]}"/>
    <path d="m259 170 19-18 17 21-15-5-7 9-5-8Z" fill="white" stroke="none"/>
    <path d="M239 252h48" stroke-linecap="round"/>
    </g></g>`).join('')}
    <path class="pocket" d="M140 348l22-109q2-9 13-9h286q10 0 7 11l-23 107Z" fill="#ffc549"/>
    <path d="M178 259h73m-76 15h40" stroke-width="6" stroke-linecap="round"/>
  </g>`;
  const objects={data:chart,photos,books:library,explore:photos,purpose:flag,choose:flag};
  const routes={
    purpose:'M-40 272 C155 386 420 203 338 130 C275 74 245 233 420 159 Q510 127 551 61',
    choose:'M620 242 Q435 155 419 127 C365 5 296 151 225 91',
    explore:'M600 215 C520 309 361 68 256 73 Q153 66 64 147',
    data:'M-40 303 C50 301 8 117 168 64 S350 134 439 101 Q499 85 551 43',
    books:'M-20 177 C113 18 250 42 310 66 S460 114 516 45',
    photos:'M53 109 C237 49 391 0 518 160 Q563 230 538 287'
  };
  return `<svg viewBox="0 0 600 428" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <pattern id="route-hatch" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M-1 6 6-1M5 6l1-1" stroke="${ink}" stroke-width="1"/></pattern>
      <pattern id="route-dots" width="5" height="5" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="${ink}"/></pattern>
      <g id="route-pine" fill="${ink}"><path d="M0-51-9-24-4-27-14-10-6-14-17 1-2-2-2 6H2V-2L17 1 6-14 14-10 4-27 9-24Z"/></g>
      <clipPath id="route-sun"><circle cx="345" cy="190" r="146"/></clipPath>
    </defs>
    <g class="rising">
      <circle cx="345" cy="190" r="146" fill="${color}"/>
      <g clip-path="url(#route-sun)">${Array.from({length:18},(_,i)=>`<rect x="194" y="${174+i*8}" width="300" height="${1+i*.36}" fill="${paper}"/>`).join('')}</g>
    </g>
    ${wind(56,102,.85)}${wind(432,187,1.3)}${wind(291,62,.7)}
    ${landscape}
    ${objects[scene]}
    ${star(84,58,.94)}${star(101,39,.43)}${star(505,109,.8)}${star(521,94,.52)}
    <path class="flight-guide" d="${routes[scene]}" fill="none" stroke="${ink}" stroke-dasharray="6 8" stroke-linecap="round" stroke-width="2.6"/>
    <g class="plane" stroke="${ink}" stroke-width="3" stroke-linejoin="round">
      <path d="M-47-24 47 0-40 27-21 2Z" fill="#ff4934"/>
      <path d="M-21 2 47 0-14 13-40 27Z" fill="#bc241c"/>
      <path d="M-21 2 47 0-21-5Z" fill="#fffcea" stroke-width="2"/>
      <path d="M-55-12h-17m21 25h-12" stroke-linecap="round"/>
    </g>
  </svg>`;
}
})();
