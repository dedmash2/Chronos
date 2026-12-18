const fs = require('node:fs')
const vm = require('node:vm')
const assert = require('node:assert/strict')

const generated = fs.readFileSync('www/index.html', 'utf8')
const scripts = [...generated.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)]
assert.ok(scripts.length >= 1)
for (const script of scripts) new vm.Script(script[1])

const source = fs.readFileSync('chronos.html', 'utf8').match(/<script>([\s\S]*?)<\/script>/)[1]
const elements = new Map()
const storage = new Map()
function element(id) {
  if (!elements.has(id)) elements.set(id, { value: '', innerHTML: '', textContent: '' })
  return elements.get(id)
}
const context = vm.createContext({
  document: {
    getElementById: element,
    addEventListener() {},
    body: { classList: { toggle() {} } }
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
console.log('CHRONOS application tests passed')
