from pathlib import Path
Path('www').mkdir(exist_ok=True)

from pathlib import Path

print("Preparing CHRONOS NEON EDITION...")

source = Path("chronos.html")

html = source.read_text(encoding="utf-8-sig")

if "</head>" not in html or "</body>" not in html:
    raise RuntimeError(
        "Invalid chronos.html. Please check the original HTML file."
    )

# Рабочий график

html = html.replace(
    "workStart:'09:00'",
    "workStart:'08:45'"
)

html = html.replace(
    "workEnd:'18:00'",
    "workEnd:'17:30'"
)

# Названия и оформление

html = html.replace(
    "⚜ CHRONOS",
    "◈ CHRONOS"
)

html = html.replace(
    "💰 Казна",
    "Финансы"
)

html = html.replace(
    "Казна",
    "Деньги"
)

html = html.replace(
    "CHRONOS · v0.1",
    "CHRONOS · NEON v0.4"
)

html = html.replace(
    "CHRONOS · NEON 0.2",
    "CHRONOS · NEON v0.4"
)

html = html.replace(
    '<meta name="theme-color" content="#0c0e14">',
    '<meta name="theme-color" content="#070a12">'
)

# Неоновая тема

neon_css = """
<style>

:root {
  --bg:#070a12;
  --card:#101827;
  --border:#203547;
  --gold:#00e5ff;
  --text:#e4f1ff;
  --muted:#879db8;
  --green:#00ff9d;
  --red:#ff3864;

  color-scheme:dark;
}

* {
  -webkit-tap-highlight-color:transparent;
}

html {
  background:#070a12;
}

body {
  background-color:#070a12;
  background-image:
    radial-gradient(
      ellipse at 85% 0%,
      #47168a40,
      transparent 50%
    ),
    radial-gradient(
      ellipse at 0% 45%,
      #004c6620,
      transparent 45%
    ),
    linear-gradient(
      #00e5ff04 1px,
      transparent 1px
    ),
    linear-gradient(
      90deg,
      #00e5ff04 1px,
      transparent 1px
    );

  background-size:
    auto,
    auto,
    28px 28px,
    28px 28px;

  background-attachment:fixed;
  min-height:100vh;
  font-family:
    system-ui,
    -apple-system,
    sans-serif;
}

#app {
  padding-top:
    calc(16px + env(safe-area-inset-top,0px));

  padding-bottom:
    calc(115px + env(safe-area-inset-bottom,0px));
}

.logo {
  font-family:monospace;
  font-size:25px;
  font-weight:900;
  letter-spacing:3px;
  color:#00e5ff;

  text-shadow:
    0 0 15px #00e5ff55,
    0 0 30px #00e5ff22;
}

header {
  border-bottom:1px solid #00e5ff30;
  margin-bottom:18px;
}

header button {
  color:#00e5ff;
  background:#101e30;
  border-color:#00e5ff30;
}

h2 {
  font-family:system-ui,sans-serif;
  font-size:27px;
  font-weight:700;
  letter-spacing:-0.7px;
  margin-bottom:18px;
}

h3 {
  color:#00e5ff;
  font-size:12px;
  letter-spacing:1.6px;
  font-family:monospace;
}

.card {
  position:relative;

  background:
    linear-gradient(
      130deg,
      #132033f5,
      #0c1321f5
    );

  border:1px solid #263e57;
  border-radius:17px;

  box-shadow:
    0 8px 24px #0003,
    inset 0 1px 0 #ffffff05;
}

.hero {
  background:
    linear-gradient(
      115deg,
      #073342,
      #181631
    );

  border-color:#00e5ff65;

  box-shadow:
    0 0 20px #00e5ff0d,
    inset 0 0 22px #00e5ff08;
}

input,
select,
textarea {
  background:#090f1c;
  border:1px solid #263d57;
  outline:none;
  font-size:16px;
  min-height:46px;
}

input:focus,
textarea:focus,
select:focus {
  border-color:#00e5ff;
  box-shadow:0 0 10px #00e5ff25;
}

input::placeholder,
textarea::placeholder {
  color:#617995;
}

button {
  background:#111d2e;
  border-color:#2a435c;
  min-height:42px;

  transition:
    transform .15s ease,
    background .15s ease;
}

button:active {
  transform:scale(.96);
}

.primary {
  background:
    linear-gradient(
      105deg,
      #00e5ff,
      #00a9e8
    );

  color:#03121e;
  font-weight:750;

  box-shadow:
    0 0 14px #00e5ff22;
}

.danger {
  background:#ff38640a;
  color:#ff5278;
  border-color:#ff386430;
}

.progress {
  background:#1a2b40;
  height:8px;
  border-radius:6px;
}

.progress div {
  background:
    linear-gradient(
      90deg,
      #7955ff,
      #00e5ff
    );

  box-shadow:0 0 12px #00e5ff88;
  transition:width .45s ease;
}

.check {
  border:1px solid #315574;
  min-height:32px;
}

.checked {
  background:#00ff9d;
  color:#041c16;
  border-color:#00ff9d;
  box-shadow:0 0 12px #00ff9d33;
}

.item {
  border-color:#203046;
  min-height:58px;
}

.clock {
  color:#00e5ff;
  font-size:36px;

  text-shadow:
    0 0 20px #00e5ff44;
}

.big {
  font-variant-numeric:tabular-nums;
  letter-spacing:-.5px;
}

.green {
  color:#00ff9d;
}

.red {
  color:#ff3864;
}

.gold {
  color:#00e5ff;
}

nav {
  background:#09111df5;
  border-top:1px solid #00e5ff35;

  box-shadow:
    0 -8px 30px #0005;

  backdrop-filter:blur(15px);
}

nav button {
  min-height:54px;
  background:transparent;
}

nav .active {
  color:#00e5ff;

  text-shadow:
    0 0 15px #00e5ff70;
}

nav .active b {
  transform:translateY(-2px);
}

.menu {
  background:
    linear-gradient(
      110deg,
      #142238,
      #0e1423
    );

  border-left:2px solid #00e5ff;
}

.work-panel {
  position:relative;
  overflow:hidden;
  margin-top:14px;
  border-color:#00e5ff40;
}

.work-panel::after {
  content:"";
  position:absolute;
  width:150px;
  height:150px;
  border:1px solid #00e5ff15;
  border-radius:50%;
  right:-55px;
  top:-55px;
  pointer-events:none;
}

.work-panel::before {
  content:"";
  position:absolute;
  width:190px;
  height:190px;
  border:1px solid #a855f715;
  border-radius:50%;
  right:-75px;
  top:-75px;
  pointer-events:none;
}

.work-countdown {
  font-family:monospace;
  font-size:33px;
  color:#00e5ff;
  margin:10px 0;
  letter-spacing:2px;

  text-shadow:
    0 0 18px #00e5ff44;
}

.work-label {
  font-size:11px;
  text-transform:uppercase;
  color:#879db8;
  letter-spacing:1.4px;
}

.work-status {
  font-size:12px;
  color:#00ff9d;
  font-weight:700;
  letter-spacing:1px;
}

.system-clock {
  font-family:monospace;
  font-size:34px;
  font-weight:700;
  color:#e4f1ff;
  margin:8px 0 16px;
  letter-spacing:2px;
}

.system-status {
  color:#00ff9d;
  font-family:monospace;
  font-size:11px;
  letter-spacing:1px;
}

@keyframes appear {
  from {
    opacity:0;
    transform:translateY(5px);
  }

  to {
    opacity:1;
    transform:translateY(0);
  }
}

main > .card {
  animation:appear .22s ease-out;
}

@media(prefers-reduced-motion:reduce) {
  * {
    animation:none !important;
    transition:none !important;
  }
}

</style>
"""

html = html.replace(
    "</head>",
    neon_css + "</head>"
)

# Панель текущего времени

clock_html = """
<div class="row">
  <div class="system-clock" id="systemClock">
    00:00:00
  </div>

  <span class="system-status">
    ● SYSTEM OK
  </span>
</div>
"""

title_marker = '<div class="card hero">'

if title_marker in html:
    html = html.replace(
        title_marker,
        clock_html + title_marker,
        1
    )

# Панель рабочего дня

work_html = """
<div class="card work-panel">

  <div class="row">

    <span id="workStatus" class="work-status">
      ● ЗАГРУЗКА
    </span>

    <span class="muted">5/2</span>

  </div>

  <div style="margin:14px 0;font-weight:600">
    Техническая поддержка
  </div>

  <div class="row muted">
    <span>08:45</span>
    <span>13:00 — 13:45</span>
    <span>17:30</span>
  </div>

  <div class="progress">
    <div id="workProgress" style="width:0%"></div>
  </div>

  <div
    class="work-label"
    id="workLabel"
    style="margin-top:18px">

    До окончания смены

  </div>

  <div
    id="workCountdown"
    class="work-countdown">

    00:00:00

  </div>

  <div
    class="muted"
    id="workSummary">
  </div>

</div>
"""

marker = "<h3>◈ Текущая деятельность</h3>"

if marker in html:

    html = html.replace(
        marker,
        work_html + marker
    )

    print("Work panel added")

else:

    print(
        "::warning::Work panel marker not found. "
        "Check the original chronos.html."
    )

# Логика рабочего графика

work_js = """
<script>

function updateChronosWorkPanel(){

  const now = new Date()

  const clock =
    document.getElementById('systemClock')

  if(clock){

    clock.textContent =
      now.toLocaleTimeString('ru-RU',{
        hour:'2-digit',
        minute:'2-digit',
        second:'2-digit'
      })

  }

  const status =
    document.getElementById('workStatus')

  if(!status)return

  const day = now.getDay()

  const current =
    now.getHours()*3600+
    now.getMinutes()*60+
    now.getSeconds()

  const start = 8*3600+45*60

  const lunch = 13*3600

  const lunchEnd = 13*3600+45*60

  const end = 17*3600+30*60

  const fullWorkDay = 8*3600

  let mode=''

  let label=''

  let remaining=0

  let worked=0

  let color='#00ff9d'

  const weekend =
    day===0 || day===6

  function nextWorkStart(){

    const next = new Date(now)

    next.setDate(next.getDate()+1)

    while(
      next.getDay()===0 ||
      next.getDay()===6
    ){

      next.setDate(next.getDate()+1)

    }

    next.setHours(8,45,0,0)

    return Math.max(
      0,
      Math.floor((next-now)/1000)
    )

  }

  if(weekend){

    mode='ВЫХОДНОЙ'

    label='До следующей смены'

    color='#a855f7'

    remaining=nextWorkStart()

  }else if(current<start){

    mode='ДО НАЧАЛА РАБОТЫ'

    label='До начала смены'

    color='#00e5ff'

    remaining=start-current

  }else if(current<lunch){

    mode='РАБОЧИЙ РЕЖИМ'

    label='До обеда'

    remaining=lunch-current

    worked=current-start

  }else if(current<lunchEnd){

    mode='ОБЕДЕННЫЙ ПЕРЕРЫВ'

    label='До окончания обеда'

    remaining=lunchEnd-current

    worked=lunch-start

    color='#ffbd53'

  }else if(current<end){

    mode='РАБОЧИЙ РЕЖИМ'

    label='До окончания смены'

    remaining=end-current

    worked=current-start-45*60

  }else{

    mode='СВОБОДНОЕ ВРЕМЯ'

    label='До следующей смены'

    remaining=nextWorkStart()

    worked=fullWorkDay

    color='#a855f7'

  }

  const formatTime=seconds=>{

    seconds=Math.max(0,Math.floor(seconds))

    const h=Math.floor(seconds/3600)

    const m=Math.floor(seconds/60)%60

    const s=seconds%60

    return [h,m,s].map(
      n=>String(n).padStart(2,'0')
    ).join(':')

  }

  status.textContent='● '+mode

  status.style.color=color

  document.getElementById(
    'workLabel'
  ).textContent=label

  document.getElementById(
    'workCountdown'
  ).textContent=formatTime(remaining)

  document.getElementById(
    'workCountdown'
  ).style.color=color

  const percent=Math.min(
    100,
    worked/fullWorkDay*100
  )

  document.getElementById(
    'workProgress'
  ).style.width=percent+'%'

  document.getElementById(
    'workSummary'
  ).textContent=weekend

    ?'Сегодня можно отдохнуть'

    :'По графику прошло: '+
      formatTime(worked)+
      ' / 08:00:00'

}

updateChronosWorkPanel()

setInterval(updateChronosWorkPanel,1000)

document.addEventListener(
  'visibilitychange',
  updateChronosWorkPanel
)

</script>
"""

html = html.replace(
    "</body>",
    work_js + "</body>"
)

output = Path("www/index.html")

output.write_text(
    html,
    encoding="utf-8"
)

print("CHRONOS application prepared.")
print("File size:", output.stat().st_size, "bytes")

