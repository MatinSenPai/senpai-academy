const video = document.querySelector('video');
const buttons = Array.from(document.querySelectorAll('button[data-sec]'));
let current;
function update() {
  const section = buttons.filter(b => Number(b.dataset.sec) <= video.currentTime + 0.001).pop() || buttons[0];
  if (current === section) return;
  if (current) current.removeAttribute('aria-current');
  current = section;
  current.setAttribute('aria-current', 'true');
  document.querySelector('#note').textContent = current.dataset.note;
}
buttons.forEach(b => b.addEventListener('click', () => {
  video.currentTime = Number(b.dataset.sec);
  video.play().catch(() => video.focus());
  update();
}));
video.addEventListener('timeupdate', update);
video.addEventListener('seeked', update);
update();
