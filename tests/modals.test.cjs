const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const root=path.join(__dirname,'..');

function setup(){
  const html=fs.readFileSync(path.join(root,'tests-content/modal-verbs-test.html'),'utf8');
  const ctx=vm.createContext({});
  vm.runInContext(html.match(/<script id="test-core">([\s\S]*?)<\/script>/)[1],ctx);
  return {html,ctx,data:JSON.parse(vm.runInContext('JSON.stringify(DATA)',ctx)),run:code=>JSON.parse(vm.runInContext(`JSON.stringify(${code})`,ctx))};
}

test('modal test covers both lesson parts with valid independent question keys',()=>{
  const {html,data,run}=setup();
  assert.equal(data.sections.length,4);
  assert.deepEqual(data.sections.map((_,s)=>data.questions.filter(q=>q.section===s).length),[10,10,10,10]);
  assert.deepEqual(data.questions.map(q=>q.id),Array.from({length:40},(_,i)=>i+1));
  assert.equal(new Set(data.questions.map(q=>q.prompt)).size,40);
  for(const q of data.questions){
    assert.ok(q.explanation.length>25,`Question ${q.id} explains its answer`);
    assert.ok(q.accepted.includes(q.answer));
    for(const a of q.accepted)assert.equal(run(`gradeQuestion(DATA.questions[${q.id-1}],${JSON.stringify(a)})`),true);
    for(const a of ['', '   ', 'unrelated answer'])assert.equal(run(`gradeQuestion(DATA.questions[${q.id-1}],${JSON.stringify(a)})`),false);
    if(q.options){
      assert.ok(q.options.includes(q.answer));
      assert.equal(new Set(q.options).size,q.options.length);
      assert.equal(q.options.filter(a=>run(`gradeQuestion(DATA.questions[${q.id-1}],${JSON.stringify(a)})`)).length,1);
    }
  }
  assert.match(html,/const KEY='modal-verbs-parts-1-2-v1'/);
  assert.doesNotMatch(html,/<p class="hint">|id="passage-dialog"|IELTS|Present perfect/);
  for(const script of html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new vm.Script(script[1]);
  for(let i=0;i<4;i++)assert.ok(html.includes(`value="section-${i}"`),'section review filters are available');
});

test('modal grading preserves separate part scores and counts unanswered questions',()=>{
  const {data,run}=setup();
  const first=Object.fromEntries(data.questions.filter(q=>q.section<2).map(q=>[q.id,q.answer]));
  assert.deepEqual(run(`summarize(${JSON.stringify(first)})`),{correct:20,total:40,parts:[20,0],unanswered:20});
  const all=Object.fromEntries(data.questions.map(q=>[q.id,q.answer]));
  assert.deepEqual(run(`summarize(${JSON.stringify(all)})`),{correct:40,total:40,parts:[20,20],unanswered:0});
  all[1]='incorrect';delete all[40];
  assert.deepEqual(run(`summarize(${JSON.stringify(all)})`),{correct:38,total:40,parts:[19,19],unanswered:1});
  assert.equal(run(`normalize('  You DON’T have to come.  ')`),"you don't have to come");
  assert.notEqual(run(`normalize("can't")`),run(`normalize('can')`));
});

test('modal test is reachable from the menu, library and safe local route',()=>{
  const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
  const source=fs.readFileSync(path.join(root,'test-library.js'),'utf8');
  assert.equal((html.match(/href="#tests\/modal-verbs"/g)||[]).length,2);
  const nodes=new Map(),get=id=>{
    if(!nodes.has(id))nodes.set(id,{setAttribute(){},removeAttribute(k){delete this[k];}});
    return nodes.get(id);
  };
  const window={};
  vm.runInNewContext(source,{window,document:{getElementById:get,body:{classList:{toggle(){}}}}});
  assert.equal(window.englishTests.isTest('#tests/modal-verbs'),true);
  window.englishTests.show('#tests/modal-verbs');
  assert.equal(get('testFrame').src,'tests-content/modal-verbs-test.html');
  assert.equal(get('testStandalone').href,get('testFrame').src);
  window.englishTests.show(null);
  assert.equal(get('testFrame').src,undefined);
});
