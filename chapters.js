"use strict";
const $ = selector => document.querySelector(selector);
const all = selector => [...document.querySelectorAll(selector)];
const fa = document.documentElement.lang === "fa";
const tr = (en, persian) => fa ? persian : en;
const format = value => value.toLocaleString(fa ? "fa" : "en");

// Keep the same section on a language change, including deep links to prompts.
const locale = $("#locale");
function followHash() {
  locale.hash = location.hash;
  const target = document.getElementById(location.hash.slice(1));
  if (target?.matches("details")) target.open = true;
}
addEventListener("hashchange", followHash);
followHash();
all(".rail a").forEach(link => link.onclick = () => {
  const panel = $(link.hash);
  if (panel.matches("details")) panel.open = true;
});
all(".prompt .copybutton:not(#sendcopy)").forEach(button => {
  const label = button.querySelector("span");
  const original = label.textContent;
  let timer;
  button.onclick = async () => {
    const source = button.previousElementSibling;
    try {
      await navigator.clipboard.writeText(source.textContent);
      label.textContent = tr("Copied", "کپی شد");
    } catch {
      const selection = window.getSelection();
      selection.selectAllChildren(source);
      label.textContent = tr("Text selected · copy manually", "متن انتخاب شد، دستی کپی کنید");
    }
    clearTimeout(timer);
    timer = setTimeout(() => label.textContent = original, 2200);
  };
});

const minutes = $("#minutes"), customGoal = $("#custom textarea");
const copyStarter = $("#sendcopy"), manual = $("#manualCopy"), draft = $("#draft");
let agent = false, resetLabel;
const goals = [
  tr("Let me work out the final price after two discounts.", "می‌خوام قیمت نهایی بعد از دو تا تخفیف رو حساب کنم."),
  tr("Help me predict what a Python loop prints.", "می‌خوام یاد بگیرم خروجی یه حلقه توی پایتون رو حدس بزنم."),
  tr("Help me practice asking for a new flight in English.", "می‌خوام درخواست تغییر پرواز رو به انگلیسی تمرین کنم.")
];
const examples = all("[data-example]");
function prepare() {
  $("#folder").setAttribute("aria-pressed",agent);
  $("#plain").setAttribute("aria-pressed",!agent);
  $("#files").hidden = !agent;
  $("#simple").hidden = $("#extra").hidden = agent;
  const aim = customGoal.value.trim();
  const parts = [];
  if (agent) parts.push(tr("Read AGENTS.md first. Tell me if you can't access it.", "اول AGENTS.md رو بخون. اگه دسترسی نداری بگو."));
  if (aim) parts.push(aim);
  if (minutes.value) {
    const time = format(Number(minutes.value));
    parts.push(tr("I have "+time+" minutes.", time+" دقیقه وقت دارم."));
  }
  parts.push(aim
    ? tr("If this is new to me, show one short example before I try a step. Follow my request if I ask for a drill or just an explanation.", "اگه تازه‌کارم، اول با یه مثال کوتاه یادم بده، بعد بذار یه قدم رو خودم امتحان کنم. اگه فقط تمرین یا توضیح خواستم، همون رو بده.")
    : tr("Ask me what I’d like to learn. If I’m unsure, help me choose. Ask one question at a time.", "اول ازم بپرس چی دوست دارم یاد بگیرم. اگه مطمئن نبودم کمکم کن انتخاب کنم. هر بار فقط یه سؤال بپرس."));
  parts.push(tr("Don't save anything.", "چیزی ذخیره نکن."));
  draft.textContent = parts.join("\n");
  examples.forEach(button => button.setAttribute("aria-pressed", aim === goals[button.dataset.example]));
  $(".examples").hidden = !!aim && !goals.includes(aim);
  manual.hidden = true;
  clearTimeout(resetLabel);
  $("#sendcopy span").textContent = agent ? tr("Copy message","کپی پیام ایجنت") : tr("Copy instructions + message","کپی دستورها و پیام من");
}
$("#folder").onclick=()=>{agent=true;prepare()};
$("#plain").onclick=()=>{agent=false;prepare()};
examples.forEach(button => button.onclick = () => {
  const example = goals[button.dataset.example];
  customGoal.value = customGoal.value.trim() === example ? "" : example;
  prepare();
});
customGoal.oninput = prepare;
minutes.onchange = prepare;
prepare();
copyStarter.onclick=async()=>{
  const text=(agent?"":$("#chat").content.textContent.trim()+"\n\n---\n\n")+draft.textContent;
  try {
    await navigator.clipboard.writeText(text);
    $("#sendcopy span").textContent=tr("Copied. Paste in your chat.","کپی شد. حالا توی چت بفرستید.");
    resetLabel=setTimeout(prepare,3500);
  } catch {
    manual.hidden=false;
    manual.value=text;
    manual.select();
    $("#sendcopy span").textContent=tr("Copy the selected text below","متن انتخاب‌شده رو دستی کپی کنید");
  }
};

// A small practice loop with a fresh base price on every retry.
let round = 0;
const question = $("#question"), reply = $("#reply"), hint = $("#hint");
function lesson() {
  const start = [100, 200, 300, 400, 500][round % 5];
  const percent = round % 2 ? 10 : 20;
  const raised = start * (100 + percent) / 100;
  const correct = raised * (100 - percent) / 100;
  const choices = [correct, start, 2 * start - correct];
  const [a, b, p, c] = [start, raised, percent, correct].map(format);
  question.textContent = tr(
    'A price starts at '+a+'. It rises '+p+'%, then falls '+p+'%. Where does it land?',
    'قیمت از '+a+' شروع می‌شه. اول '+p+'٪ زیاد می‌شه و بعد '+p+'٪ کم می‌شه. آخرش چنده؟'
  );
  $("#choices").replaceChildren();
  reply.textContent = "";
  $("#bars")?.remove();
  const log = [tr("Practice only. ", "تمرین درصد. ")+question.textContent];
  const transfer = (solved=false) => {
    const next = solved ? tr("I saw the solution. Ask me to explain why the amounts differ, then try fresh numbers.","راه‌حل رو دیدم. ازم بپرس چرا مبلغ دو تغییر فرق داشت. بعد یه سؤال تازه با عددهای جدید بده.") : tr("Resume this exercise. Wait for my answer without showing the solution.","همین تمرین رو ادامه بدیم. جواب رو نگو، صبر کن خودم حل کنم.");
    $("#handoff p").textContent = log.concat(next).join("\n");
  };
  $("#handoff").open=false;
  transfer();
  let assisted = false;
  hint.disabled = false;
  hint.onclick = () => {
    assisted = true;
    hint.disabled = true;
    reply.textContent = tr("Which price is the second percentage based on?", "درصد دوم رو از کدوم قیمت حساب می‌کنید؟");
    log.push(tr("Hint from the demo · ","سرنخ تمرین · ")+reply.textContent);
    transfer();
  };
  choices.slice(round % 3).concat(choices.slice(0, round % 3)).forEach(value => {
    const button = document.createElement("button");
    button.textContent = format(value);
    button.onclick = () => {
      all("#choices button").forEach(other => other.setAttribute("aria-pressed", other === button));
      log.push(tr("My choice · ","انتخاب من · ")+format(value));
      if (value !== correct) {
        reply.textContent = tr("Try again. Work out the price after the increase first.", "یه بار دیگه امتحان کنید. اول ببینید قبل از تخفیف قیمت چند بوده.");
        log.push(tr("Feedback · ","راهنمایی · ")+reply.textContent);
        transfer();
        assisted = true;
        hint.disabled = false;
        return;
      }
      const result = assisted ? tr("Correct with help. ", "با کمک درست گفتید. ") : tr("Correct without a hint. ", "بدون سرنخ درست گفتید. ");
      reply.textContent = result + tr("The price rises to "+b+". Taking "+p+"% off "+b+" leaves "+c+". Why are the two changes unequal?",'قیمت به '+b+' می‌رسه. کم کردن '+p+'٪ از '+b+' ما رو به '+c+' می‌رسونه. چرا مقدار دو تغییر برابر نیست؟');
      log.push(result.trim());
      transfer(true);
      const bars = document.createElement("div");
      bars.id="bars";
      bars.dir="ltr";
      [start,raised,correct].forEach(price=>{
        const bar=document.createElement("span");
        bar.style.width=100*price/raised+"%";
        bar.textContent=format(price);
        bars.append(bar);
      });
      reply.after(bars);
      all("#choices button").forEach(other => other.disabled = true);
      hint.disabled = true;
    };
    $("#choices").append(button);
  });
}
lesson();
$("#next").onclick = () => { round++; lesson(); $("#choices button").focus(); };

const video = $("video"), chapters = all("[data-sec]");
// Keep the poster off the critical path. Deep links can land at the film.
function showPoster() {
  video.poster = video.dataset.poster;
}
if ("IntersectionObserver" in window) {
  const poster = new IntersectionObserver(([entry]) => {
    if (!entry.isIntersecting) return;
    showPoster();
    poster.disconnect();
  }, {rootMargin: "360px 0px"});
  poster.observe(video);
  new IntersectionObserver(([entry]) => {
    if (!entry.isIntersecting && !video.paused && !document.pictureInPictureElement) video.pause();
  }).observe(video);
} else {
  showPoster();
}
function selectChapter(button) {
  chapters.forEach(el => el.removeAttribute("aria-current"));
  button.setAttribute("aria-current", "true");
  $("#note").textContent = button.dataset.note;
}
function playChapter(button) {
  selectChapter(button);
  video.currentTime = Number(button.dataset.sec);
  video.play().catch(() => {
    $("#note").textContent = tr("Use the play control or download the film.", "دکمهٔ پخش ویدئو رو بزنید یا فایل رو دانلود کنید.");
  });
}
chapters.forEach(button => button.onclick = () => {
  playChapter(button);
  if (video.getBoundingClientRect().top < 70) video.scrollIntoView({block:"center"});
});
$("#watch").onclick = () => playChapter(chapters[0]);
selectChapter(chapters[0]);
video.addEventListener("timeupdate", () => {
  if (video.seeking) return;
  const button = chapters.filter(item => Number(item.dataset.sec) <= video.currentTime + 0.02).pop();
  if (button && !button.hasAttribute("aria-current")) selectChapter(button);
});

const dialog = $("dialog"), input = $("input"), results = $("#results");
const normalize = s => s.normalize("NFKC").toLowerCase().replace(/[يى]/g,"ی").replace(/ك/g,"ک")
  .replace(/[\u064b-\u065f\u200c\u200d\sـ]/g,"").replace(/[۰-۹]/g,n=>"۰۱۲۳۴۵۶۷۸۹".indexOf(n));
const index = all("[data-search]").map(el => {
  const name = el.querySelector("summary,h2,h3").innerText.trim().replace(/^[0-9۰-۹]+/, "$& · ");
  return {name, title:normalize(name), text:normalize(el.dataset.search + " " + el.textContent), el,
    group: el.matches("details") ? tr("Prompt","پیام آماده") : tr("Guide","راهنما")};
});
chapters.forEach(button => index.push({
  name:button.textContent.replace(/(00:\d\d)\s*/, "$1 · "), title:normalize(button.textContent), text:normalize(button.dataset.note),
  el:$("#film"), button, group:tr("Film","فیلم")
}));
function search() {
  results.replaceChildren();
  const tokens = input.value.trim().split(/\s+/).map(normalize).filter(Boolean);
  const hits = index.map(entry => ({entry, score:tokens.reduce((sum,w) =>
    sum + (entry.title.includes(w) ? 5 : entry.text.includes(w) ? 1 : -Infinity), 0)}))
    .filter(hit => hit.score >= 0).sort((a,b) => b.score - a.score);
  hits.forEach(({entry}) => {
    const link = document.createElement("a");
    const detail = document.createElement("span");
    link.href = "#"+entry.el.id;
    link.textContent = entry.name;
    detail.textContent = entry.group;
    link.append(detail);
    link.onclick = event => {
      event.preventDefault();
      dialog.close();
      if (entry.el.matches("details")) entry.el.open = true;
      location.hash = entry.el.id;
      entry.el.scrollIntoView();
      entry.el.tabIndex = -1;
      entry.el.focus({preventScroll:true});
      if (entry.button) playChapter(entry.button);
    };
    results.append(link);
  });
  $("#count").textContent = hits.length ? format(hits.length)+tr(" results"," نتیجه") :
    tr("No matches. Try Python, review or Obsidian.", "نتیجه‌ای نبود. پایتون، مرور یا Obsidian رو امتحان کنید.");
}
input.oninput = search;
function openSearch() {
  dialog.showModal();
  input.value = "";
  input.focus();
  search();
}
$("#search").onclick = openSearch;
dialog.addEventListener("click", event => {
  if (event.target === dialog) dialog.close();
});
dialog.addEventListener("keydown", event => {
  if (event.key === "Escape") {
    event.preventDefault();
    dialog.close();
    return;
  }
  if (event.key === "Enter" && event.target === input) {
    event.preventDefault();
    results.firstElementChild?.click();
  }
  if (["ArrowDown","ArrowUp"].includes(event.key)) {
    event.preventDefault();
    const items = [input, ...results.children];
    const step = event.key === "ArrowDown" ? 1 : -1;
    items[(items.indexOf(event.target)+items.length+step)%items.length].focus();
  }
});
document.addEventListener("keydown", event => {
  if (event.key === "/" || ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k")) {
    if (dialog.open || event.target.matches("input,textarea,select")) return;
    event.preventDefault();
    openSearch();
  }
});
const links = all(".toc a");
function locate() {
  const current = links.filter(a => $(a.hash).getBoundingClientRect().top <= 160).pop() || links[0];
  links.forEach(a => a === current ? a.setAttribute("aria-current","location") : a.removeAttribute("aria-current"));
}
addEventListener("scroll",locate,{passive:true});
locate();
