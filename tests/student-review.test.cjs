const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const root=path.join(__dirname,'..');
const html=fs.readFileSync(path.join(root,'tests-content/student-perfect-reading-modals-test.html'),'utf8');
function setup(){
  const ctx=vm.createContext({});
  vm.runInContext(html.match(/<script id="test-core">([\s\S]*?)<\/script>/)[1],ctx);
  return {data:JSON.parse(vm.runInContext('JSON.stringify(DATA)',ctx)),run:code=>JSON.parse(vm.runInContext(`JSON.stringify(${code})`,ctx))};
}

test('student test covers the requested perfect contrast, IELTS-style reading and modals',()=>{
  const {data,run}=setup();
  assert.deepEqual(data.sections.map((_,s)=>data.questions.filter(q=>q.section===s).length),[16,14,10]);
  assert.deepEqual(data.questions.map(q=>q.id),Array.from({length:40},(_,i)=>i+1));
  assert.equal(new Set(data.questions.map(q=>q.prompt)).size,40);
  for(const q of data.questions){
    assert.ok(q.explanation.length>35);
    for(const answer of q.accepted)assert.equal(run(`gradeQuestion(DATA.questions[${q.id-1}],${JSON.stringify(answer)})`),true);
    assert.equal(run(`gradeQuestion(DATA.questions[${q.id-1}],"")`),false);
    if(q.options)assert.equal(q.options.filter(a=>run(`gradeQuestion(DATA.questions[${q.id-1}],${JSON.stringify(a)})`)).length,1);
  }
  assert.deepEqual(data.questions.slice(0,8).map(q=>q.answer),[
    'has read','She has been writing the report all morning.','have known','Have you been walking',
    'The sentence does not tell us whether the student has finished the novel.','The completed result.','have owned','How long have you been learning French?'
  ]);
  assert.deepEqual(data.questions.slice(30).map(q=>q.answer),[
    'mustn’t','don’t have to','must','Could you wait a moment, please?','can speak','do not have to',
    'must have left','should have told','He can speak Italian very well.','We might have to change our plans.'
  ]);
  assert.match(html,/have\/has \+ past participle \(V3\)/);
  assert.match(html,/have\/has \+ been \+ verb-ing/);
  for(const term of ['Positive','Negative','Question','already','just','yet','ever','never','so far','for','since'])assert.ok(html.includes(term));
  assert.match(html,/Marker words are clues, not automatic tense rules/);
  assert.match(html,/may still be happening or may have just stopped/);
  assert.match(html,/normally use the simple form/);
  assert.match(html,/const KEY='student-perfect-reading-modals-v1'/);
  assert.match(html,/state.started&&!state.submitted&&!document.hidden&&view==='work'/);
  assert.doesNotMatch(html,/<p class="hint">|Part 1 · Core modals|modal-verbs-parts-1-2-v1/);
});

test('reading headings and three-word answers have exact evidence in passage order',()=>{
  const {data,run}=setup(),p=data.sections[1].passage;
  assert.ok(p.wordCount>=550&&p.wordCount<=700);
  assert.deepEqual(p.paragraphs.map(([l])=>l),['A','B','C','D','E','F']);
  assert.equal(p.headings.length,8);
  const reading=data.questions.filter(q=>q.section===1),headings=reading.filter(q=>q.kind==='heading'),gaps=reading.filter(q=>q.kind==='completion');
  assert.deepEqual(headings.map(q=>q.answer),['v','iii','vi','ii','viii','iv']);
  assert.equal(new Set(headings.map(q=>q.answer)).size,6);
  assert.deepEqual(gaps.map(q=>q.answer),['former ticket office','online catalogue','three weeks','membership card','safety demonstration','repair logs','spare parts','weekend shifts']);
  for(const q of reading){
    const para=p.paragraphs.find(([l])=>l===q.paragraph)[1];
    assert.ok(para.includes(q.evidence));
    if(q.kind==='completion'){
      assert.equal(q.limit,3);
      assert.ok(para.includes(q.answer));
      assert.ok(q.answer.split(/\s+/).length<=3);
    }
  }
  const full=p.paragraphs.map(([,t])=>t).join('\n');
  const locations=gaps.map(q=>full.indexOf(q.evidence));
  assert.deepEqual(locations,[...locations].sort((a,b)=>a-b));
  assert.equal(run(`gradeQuestion({...DATA.questions[22],accepted:['a former ticket office']},'a former ticket office')`),false,'word limit is enforced before accepted-answer matching');
  assert.equal(run(`gradeQuestion(DATA.questions[22],'ticket office')`),true);
  assert.equal(run(`gradeQuestion(DATA.questions[23],'  ONLINE   CATALOGUE. ')`),true);
  assert.equal(run(`wordCount('repair-logs')`),1,'hyphenated forms count as one word');
});

test('student test scores each section independently and tolerates valid contractions',()=>{
  const {data,run}=setup();
  const answers=Object.fromEntries(data.questions.map(q=>[q.id,q.answer]));
  assert.deepEqual(run(`summarize(${JSON.stringify(answers)})`),{correct:40,total:40,sections:[16,14,10],unanswered:0});
  answers[1]='has been reading';answers[23]='a former ticket office';delete answers[40];
  assert.deepEqual(run(`summarize(${JSON.stringify(answers)})`),{correct:37,total:40,sections:[15,13,9],unanswered:1});
  for(const [id,a] of [[13,'She’s been preparing for the interview all week.'],[14,"I've known my neighbor for ten years."],[16,"They've been waiting for two hours."],[36,"don't have to"],[37,"must've left"],[38,"should've told"]]){
    assert.equal(run(`gradeQuestion(DATA.questions[${id-1}],${JSON.stringify(a)})`),true);
  }
  for(const script of html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new vm.Script(script[1]);
  assert.equal(run(`escapeHTML('<img onerror="x">')`),'&lt;img onerror=&quot;x&quot;&gt;');
});
