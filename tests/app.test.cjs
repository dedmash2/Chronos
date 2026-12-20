const fs = require('node:fs')
const vm = require('node:vm')
const assert = require('node:assert/strict')

const generated = fs.readFileSync('www/index.html', 'utf8')
const scripts = [...generated.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)]
assert.ok(scripts.length >= 1)
for (const script of scripts) new vm.Script(script[1])

const source = generated.match(/<script>([\s\S]*?)<\/script>/)[1]
const elements = new Map()
const storage = new Map()
function element(id) {
  if (!elements.has(id)) elements.set(id, { style: {}, value: '', innerHTML: '', textContent: '' })
  return elements.get(id)
}
const context = vm.createContext({
  document: {
    getElementById: element,
    addEventListener() {},
    body: { dataset: {}, classList: { toggle() {} } }
  },
  window: { innerHeight: 800, addEventListener() {}, scrollTo() {} },
  localStorage: {
    getItem: key => storage.get(key) ?? null,
    setItem: (key, value) => storage.set(key, value)
  },
  setInterval() {}, setTimeout() {}, alert() {}, confirm: () => true
})
vm.runInContext(source, context)
const run = expression => vm.runInContext(expression, context)
assert.match(run('money(12.5)'), /12,50/)
assert.equal(run("capitalize('проверка')"), 'Проверка')
element('taskName').value = 'проверка'
run('addTask()')
assert.equal(run('db.tasks[0].name'), 'Проверка')
assert.ok(storage.has('chronos_v1'))
element('activity').value = 'Тест'
run('startTimer()')
assert.ok(run('db.timer.start > 0'))
run('pauseTimer()')
assert.equal(run('db.timer.start'), null)
run('pauseTimer(); stopTimer()')
assert.equal(run('db.timer'), null)
assert.equal(run('db.sessions.length'), 1)
element('trAmount').value = '12.50'
element('trName').value = 'Обед'
element('trCategory').value = 'Покупки'
run('transaction(-1)')
assert.equal(run('balance()'), -12.5)
assert.match(run('balanceChart()'), /polyline/)
assert.equal(JSON.parse(storage.get('chronos_v1')).transactions[0].amount, -12.5)

const state = time => run("shiftState(new Date('2026-12-19T"+time+"'),{...defaults.settings,workDays:'6',workStart:'10:00',workEnd:'16:00'})")
assert.equal(state('09:30').remaining,1800000)
assert.equal(state('13:30').worked,3*3600000)
assert.equal(state('16:00').total,315*60000)
assert.equal(run("shiftState(new Date(),{...defaults.settings,workDays:''}).remaining"),0)
run("db.sessions=[]; Date.now=()=>+new Date('2026-12-18T23:30'); startTimer(); Date.now=()=>+new Date('2026-12-19T01:30'); stopTimer()")
assert.equal(run('db.sessions.map(x=>x.ms).join()'),'1800000,5400000')
assert.equal(run('db.sessions.map(x=>x.date).join()'),'2026-12-18,2026-12-19')
run("db.sessions=[]; Date.now=()=>+new Date('2026-12-18T23:30'); startTimer(); Date.now=()=>+new Date('2026-12-18T23:45'); pauseTimer()")
run("db=loadData(JSON.parse(JSON.stringify(db))); Date.now=()=>+new Date('2026-12-19T00:15'); pauseTimer(); Date.now=()=>+new Date('2026-12-19T01:15'); stopTimer()")
assert.equal(run('db.sessions.map(x=>x.ms).join()'),'900000,3600000')

async function testRestore(){
 const old=storage.get('chronos_v1')
 const data=JSON.parse(old)
 const restore=async obj=>{
  context.file={text:async()=>JSON.stringify(obj)}
  await run('restore(file)')
 }
 await restore({...data,settings:{...data.settings,workDays:null}})
 assert.equal(storage.get('chronos_v1'),old)
 await restore({...data,habits:[{name:'bad',id:'1',dates:null}]})
 assert.equal(storage.get('chronos_v1'),old)
 delete data.settings.theme
 delete data.settings.lead
 delete data.settings.hidden
 delete data.settings.lunchStart
 delete data.settings.lunchEnd
 data.settings.name='Импорт'
 const write=context.localStorage.setItem
 context.localStorage.setItem=(k,v)=>{
  if(k==='chronos_v1')throw Error('quota')
  write(k,v)
 }
 await restore(data)
 assert.equal(storage.get('chronos_v1'),old)
 assert.equal(run('db.settings.name'),'')
 context.localStorage.setItem=write
 await restore(data)
 assert.equal(run('db.settings.name'),'Импорт')
 assert.equal(run('db.settings.theme'),'neon')
 assert.equal(run('db.settings.lead'),-1)
 assert.equal(run('db.settings.hidden.length'),0)
 await run('restore(null,true)')
 assert.equal(storage.get('chronos_v1'),old)
 run(`db.tasks=[
 {name:'А',date:'2026-12-19',time:'12:00',done:false},
 {name:'Б',date:'2026-12-18',time:'12:00',done:true},
 {name:'В',date:'2026-12-12',done:true}]
 db.habits=[{name:'Вода',dates:['2026-12-19']}]
 db.transactions=[{amount:-5,category:'Еда',date:'2026-12-18'},
 {amount:-8,category:'Еда',date:'2026-12-19'},
 {amount:20,category:'Еда',date:'2026-12-19'}]`)
 const week=run("report(7,'2026-12-19')")
 assert.equal(week.done,1)
 assert.equal(week.count,2)
 assert.equal(week.daily.at(-1).habits.length,1)
 assert.equal(week.spending[0][1],13)
 assert.equal(week.time[0][1],4500000)
 assert.equal(run("report(30,'2026-12-19').count"),3)
 run("go('analytics');period=30;render();go('settings');db.settings.hidden=['shift'];db.settings.theme='mint';go('home')")
 assert.equal(context.document.body.dataset.theme,'mint')
 assert.doesNotMatch(element('content').innerHTML,/id="workStatus"/)
 assert.match(element('content').innerHTML,/id="systemClock"/)
 run("Date.now=()=>+new Date('2026-12-19T11:00')")
 assert.equal(run("reminders(db.tasks,15,Date.now()).length"),1)
 assert.equal(run("reminders(db.tasks,15,Date.now())[0].schedule.at.getMinutes()"),45)
 assert.equal(run("reminders(db.tasks,-1,Date.now()).length"),0)
 assert.equal(run("reminders([{...db.tasks[0],createdAt:Date.now()+3000000}],15,Date.now())[0].schedule.at.getHours()"),12)
 const calls=[]
 context.window.Capacitor={isNativePlatform:()=>true,nativePromise:async(plugin,method,args)=>{
  calls.push(method)
  return {display:'granted',notifications:[{id:50000}]}
 }}
 await run('db.settings.lead=15;queueReminders(true)')
 assert.deepEqual(calls,['requestPermissions','getPending','cancel','schedule'])
 calls.length=0
 await run('db.tasks[0].done=true;queueReminders()')
 assert.deepEqual(calls,['checkPermissions','getPending','cancel'])
 console.log('CHRONOS application tests passed')
}
testRestore().catch(error=>{console.error(error);process.exitCode=1})
