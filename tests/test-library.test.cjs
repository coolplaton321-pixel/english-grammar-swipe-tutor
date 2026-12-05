const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const root=path.join(__dirname,'..');
const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
const source=fs.readFileSync(path.join(root,'test-library.js'),'utf8');

function setup(){
  const elements=new Map();
  const get=id=>{if(!elements.has(id))elements.set(id,{hidden:false,attrs:{},loads:0,set src(value){this.attrs.src=value;this.loads++;},get src(){return this.attrs.src;},setAttribute(k,v){this.attrs[k]=v;},removeAttribute(k){delete this.attrs[k];}});return elements.get(id);};
  const classes=new Map(),window={};
  vm.runInNewContext(source,{window,document:{getElementById:get,body:{classList:{toggle:(name,value)=>classes.set(name,value)}}}});
  return {app:window.englishTests,get,classes};
}

test('test routes open the correct local document and unload it when leaving',()=>{
  const {app,get,classes}=setup();
  app.show('#tests');
  assert.equal(get('testsView').hidden,false);
  assert.equal(get('testLibrary').hidden,false);
  assert.equal(get('testPlayer').hidden,true);
  app.show('#tests/present-perfect');
  assert.equal(get('testFrame').src,'tests-content/present-perfect-test.html');
  assert.equal(get('testFrame').title,'Present perfect test');
  assert.equal(get('testStandalone').href,get('testFrame').src);
  assert.equal(get('testLibrary').hidden,true);
  assert.equal(classes.get('test-player-open'),true);
  app.show('#tests/present-perfect');
  assert.equal(get('testFrame').loads,1,'same route must not reset an active test');
  app.show('#tests/ielts-reading-b2');
  assert.equal(get('testFrame').src,'tests-content/ielts-reading-b2-test.html');
  assert.equal(get('testFrame').title,'IELTS-style reading · B2');
  app.show('#tests/48-laws-reading-b2');
  assert.equal(get('testFrame').src,'tests-content/48-laws-reading-b2-test.html');
  assert.equal(get('testFrame').title,'48 Laws of Power · B2 Reading');
  assert.equal(app.isTest('#tests/48-laws-reading-b2'),true);
  app.show('#tests/48-laws-stories-c1');
  assert.equal(get('testFrame').src,'tests-content/48-laws-stories-c1-test.html');
  assert.equal(get('testFrame').title,'48 Laws · Book stories · C1');
  assert.equal(app.isTest('#tests/48-laws-stories-c1'),true);
  app.show('#tests/student-perfect-reading-modals');
  assert.equal(get('testFrame').src,'tests-content/student-perfect-reading-modals-test.html');
  assert.equal(get('testFrame').title,'Student test · Perfect forms, reading & modals');
  assert.equal(app.isTest('#tests/student-perfect-reading-modals'),true);
  const loads=get('testFrame').loads;
  app.show('#tests/student-perfect-reading-modals');
  assert.equal(get('testFrame').loads,loads,'same student route preserves the active attempt');
  app.show(null);
  assert.equal(get('testsView').hidden,true);
  assert.equal(get('testFrame').src,undefined,'unload to stop the hidden test timer');
  assert.equal(classes.get('test-player-open'),false);
});

test('unknown test routes show the library without requesting an arbitrary URL',()=>{
  const {app,get}=setup();
  app.show('#tests/present-perfect');
  app.show('#tests/unknown');
  assert.equal(app.isTest('#tests/unknown'),false);
  assert.equal(app.title('#tests/unknown'),'Tests & homework');
  assert.equal(get('testLibrary').hidden,false);
  assert.equal(get('testFrame').src,undefined);
});

test('all hosted tests have forty questions, separate saved attempts, and valid answer keys',()=>{
  const keys=[];
  for(const filename of ['present-perfect-test.html','ielts-reading-b2-test.html','48-laws-reading-b2-test.html','48-laws-stories-c1-test.html','modal-verbs-test.html','student-perfect-reading-modals-test.html']){
    const text=fs.readFileSync(path.join(root,'tests-content',filename),'utf8');
    const core=text.match(/<script id="test-core">([\s\S]*?)<\/script>/)[1];
    const ctx=vm.createContext({});vm.runInContext(core,ctx);
    assert.equal(vm.runInContext('DATA.questions.length',ctx),40);
    assert.equal(vm.runInContext('DATA.questions.every(q=>gradeQuestion(q,q.answer))',ctx),true);
    assert.equal(vm.runInContext('DATA.questions.every(q=>!gradeQuestion(q,""))',ctx),true);
    keys.push(text.match(/const KEY='([^']+)'/)[1]);
    assert.doesNotMatch(text,/<p class="hint">/);
    for(const script of text.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new vm.Script(script[1]);
  }
  assert.equal(new Set(keys).size,6,'attempts must not overwrite one another');
});

test('menu, hub and previous PDF links point to packaged resources',()=>{
  for(const route of ['#tests','#tests/present-perfect','#tests/ielts-reading-b2','#tests/48-laws-reading-b2','#tests/48-laws-stories-c1','#tests/modal-verbs','#tests/student-perfect-reading-modals'])assert.ok(html.includes(`href="${route}"`));
  assert.ok(html.indexOf('src="test-library.js')<html.indexOf('src="students.js'));
  const links=[...html.matchAll(/href="(materials\/[^"]+)"/g)].map(m=>m[1]);
  assert.equal(links.length,3);
  for(const file of links)assert.equal(fs.readFileSync(path.join(root,file)).subarray(0,5).toString(),'%PDF-');
  new vm.Script(fs.readFileSync(path.join(root,'students.js'),'utf8'));
});

test('power reading has complete evidence, balanced task coverage and strict word limits',()=>{
  const text=fs.readFileSync(path.join(root,'tests-content/48-laws-reading-b2-test.html'),'utf8');
  const core=text.match(/<script id="test-core">([\s\S]*?)<\/script>/)[1];
  const ctx=vm.createContext({});vm.runInContext(core,ctx);
  const data=JSON.parse(vm.runInContext('JSON.stringify(DATA)',ctx));
  const key=['iv','vi','v','iii','ii','vii','FALSE','TRUE','NOT GIVEN','TRUE','proof sheet','replacement paper','deadline','C','A','D','B','D','F','E','B','one room','shared log','colour','training','six weeks','TRUE','FALSE','NOT GIVEN','TRUE','FALSE','noticeboard','two teams','practice account','update','B','D','A','C','B'];
  assert.deepEqual(data.questions.map(q=>q.answer),key);
  assert.deepEqual(data.passages.map((p,s)=>data.questions.filter(q=>q.section===s).length),[13,13,14]);
  assert.equal(new Set(data.questions.map(q=>q.prompt)).size,40);
  const kinds={};
  for(const q of data.questions){
    kinds[q.kind]=(kinds[q.kind]||0)+1;
    const p=data.passages[q.section],paragraph=p.paragraphs.find(([l])=>l===q.paragraph)[1];
    assert.ok(paragraph.includes(q.evidence),`Question ${q.id} evidence`);
    assert.ok(q.explanation.length>35);
    if(q.options)assert.ok(q.options.some(o=>o.value===q.answer));
    if(q.kind==='completion'){
      assert.ok(paragraph.toLowerCase().includes(q.answer));
      assert.ok(q.answer.split(/\s+/).length<=q.limit);
      assert.equal(vm.runInContext(`gradeQuestion(DATA.questions[${q.id-1}],${JSON.stringify('the '+q.answer)})`,ctx),false);
    }
  }
  assert.deepEqual(kinds,{heading:6,tfng:9,completion:12,choice:9,information:4});
  for(const p of data.passages){
    assert.ok(p.wordCount>=500&&p.wordCount<=650);
    assert.deepEqual(p.paragraphs.map(([l])=>l),['A','B','C','D','E','F']);
    assert.equal(new Set(p.groups.flatMap(g=>g.ids)).size,p.groups.flatMap(g=>g.ids).length);
  }
  assert.equal(new Set(data.questions.filter(q=>q.kind==='heading').map(q=>q.answer)).size,6);
  for(const [id,answer] of [[22,'1 room'],[24,'color'],[26,'6 weeks'],[33,'2 teams']])assert.equal(vm.runInContext(`gradeQuestion(DATA.questions[${id-1}],${JSON.stringify(answer)})`,ctx),true);
  assert.match(text,/publisher’s overview/);
  assert.doesNotMatch(text,/Small projects|Making room for learning|Delivering a quieter city/);
});

test('C1 book stories have supported answers, clear source attribution and independent scoring',()=>{
  const text=fs.readFileSync(path.join(root,'tests-content/48-laws-stories-c1-test.html'),'utf8');
  const ctx=vm.createContext({});
  vm.runInContext(text.match(/<script id="test-core">([\s\S]*?)<\/script>/)[1],ctx);
  const data=JSON.parse(vm.runInContext('JSON.stringify(DATA)',ctx));
  const key=['iv','ii','vi','v','vii','iii','FALSE','TRUE','NOT GIVEN','TRUE','banishment','comparison cases','safeguards','B','D','A','C','B','F','E','C','nose','marble dust','direct confrontation','immediate compliance','privileged knowledge','FALSE','FALSE','FALSE','TRUE','NOT GIVEN','predominance','Königgrätz','Hindsight','stopping condition','C','A','D','B','C'];
  assert.deepEqual(data.questions.map(q=>q.answer),key);
  assert.deepEqual(data.passages.map((p,s)=>data.questions.filter(q=>q.section===s).length),[13,13,14]);
  for(const [s,p] of data.passages.entries()){
    assert.ok(p.wordCount>=550&&p.wordCount<=700);
    assert.deepEqual(p.paragraphs.map(([l])=>l),['A','B','C','D','E','F']);
    assert.deepEqual(p.groups.flatMap(g=>g.ids),data.questions.filter(q=>q.section===s).map(q=>q.id));
  }
  assert.equal(new Set(data.questions.map(q=>q.prompt)).size,40);
  for(const q of data.questions){
    const para=data.passages[q.section].paragraphs.find(([l])=>l===q.paragraph)[1];
    assert.ok(para.includes(q.evidence),`Question ${q.id} evidence`);
    assert.ok(q.explanation.length>35);
    if(q.options)assert.ok(q.options.some(o=>o.value===q.answer));
    if(q.kind==='completion'){
      assert.ok(para.toLowerCase().includes(q.answer.toLowerCase()));
      assert.ok(q.answer.split(/\s+/).length<=q.limit);
      assert.equal(vm.runInContext(`gradeQuestion(DATA.questions[${q.id-1}],${JSON.stringify(q.answer+' extra words')})`,ctx),false);
    }
  }
  for(const answer of ['Königgrätz','Koniggratz','Koeniggraetz'])assert.equal(vm.runInContext(`gradeQuestion(DATA.questions[32],${JSON.stringify(answer)})`,ctx),true);
  const mixed=Object.fromEntries(key.map((a,i)=>[i+1,a]));
  mixed[7]='TRUE';mixed[14]='A';delete mixed[40];
  const grades=vm.runInContext(`gradeAll(${JSON.stringify(mixed)})`,ctx);
  assert.equal(grades.filter(g=>g.correct).length,37);
  assert.equal(grades.filter(g=>g.unanswered).length,1);
  assert.match(text,/C1 · advanced/);
  assert.doesNotMatch(text,/B2|fictional projects|ielts-reading-b2-original-v1/);
  assert.match(text,/original retellings and critical commentary, not extracts/);
  for(const domain of ['penguinrandomhouselibrary.com','vaux-le-vicomte.com','justice.gouv.fr','gutenberg.org','germanhistorydocs.org','dhm.de'])assert.ok(text.includes(`https://${domain}`)||text.includes(`https://www.${domain}`));
  const quoteWords=data.passages.flatMap(p=>p.paragraphs.flatMap(([,t])=>[...t.matchAll(/“([^”]+)”/g)].flatMap(m=>m[1].split(/\s+/))));
  assert.equal(quoteWords.length,23,'Only brief quotations from Greene accompany the original retellings');
});
