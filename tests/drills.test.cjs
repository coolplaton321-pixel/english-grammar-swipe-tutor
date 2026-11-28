const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const html = fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const inline = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const bankSource = inline.slice(inline.indexOf('const QUESTIONS = ['),inline.indexOf('/* Default explanations'));
const banks = vm.runInNewContext(`${bankSource}\n({mixed:QUESTIONS,verbs:VERB_FORM_QUESTIONS,perfect:PRESENT_PERFECT_QUESTIONS,continuous:PRESENT_PERFECT_CONTINUOUS_QUESTIONS,extra:EXTRA_VERB_FORMS,added:NEW_VERB_FORMS,newIrregular:NEW_IRREGULAR_VERB_QUESTIONS,ing:ING_SPELLING_QUESTIONS,quiz:GRAMMAR_QUIZ_QUESTIONS})`);

test('all inline practice code parses',()=>{assert.doesNotThrow(()=>new vm.Script(inline));});

test('opening global hints never adds a layout offset to the practice cards',()=>{
  const css=html.match(/<style>([\s\S]*?)<\/style>/)[1];
  assert.doesNotMatch(css,/body\.hints-open\s+main\s*\{/);
  assert.match(css,/main\s*\{[^}]*justify-content:center/);
  assert.match(css,/\.speak-side-hints\s*\{[^}]*position:fixed/);
});

test('Present Perfect is doubled; verb forms expand without changing mixed tenses',()=>{
  assert.equal(banks.perfect.length,100);
  assert.equal(banks.verbs.length,80);
  assert.equal(banks.mixed.length,112);
  const counts={};
  banks.perfect.forEach(question=>{counts[question.task]=(counts[question.task]||0)+1;});
  assert.deepEqual(counts,{'Put the correct form':40,'Write the third form':30,'Fix the mistake':15,'Build the sentence':15});
});

test('expanded decks have unique, complete prompts and valid task types',()=>{
  for(const bank of [banks.perfect,banks.verbs,banks.continuous,banks.newIrregular,banks.ing,banks.quiz]) {
    assert.equal(new Set(bank.map(question=>question.prompt.toLowerCase().trim())).size,bank.length);
    for(const question of bank) {
      for(const field of ['task','tense','prompt','answer','context']) {
        assert.equal(typeof question[field],'string');
        assert.ok(question[field].trim(),`${field}: ${question.prompt}`);
        assert.doesNotMatch(question[field],/undefined|null/);
      }
      assert.ok(['pr','ps','vf','prc','ing','modal'].includes(question.tense));
      assert.ok(['Put the correct form','Write the third form','Fix the mistake','Build the sentence','Choose V2 and V3','Write the -ing form','Choose the correct option'].includes(question.task));
    }
  }
});

test('new participles and their V2 contrasts are correct',()=>{
  const expected={eat:['ate','eaten'],drink:['drank','drunk'],swim:['swam','swum'],run:['ran','run'],ride:['rode','ridden'],fly:['flew','flown'],drive:['drove','driven'],tear:['tore','torn'],read:['read','read'],be:['was/were','been'],cut:['cut','cut'],put:['put','put']};
  for(const [verb,second,third,example] of banks.extra) {
    if(expected[verb]) assert.deepEqual([second,third],expected[verb]);
    assert.ok(example.includes(` ${third} `)||example.includes(` ${third}.`),example);
    const card=banks.verbs.find(question=>question.prompt.startsWith(`${verb} →`));
    assert.equal(card.answer,`${verb} - ${second} - ${third}`);
  }
  assert.match(banks.verbs.find(question=>question.prompt.startsWith('read →')).theory,/'red'/);
  assert.match(banks.perfect.find(question=>question.prompt==='read → V3: ______').theory,/'red'/);
});

test('sidebar counts derive from the actual banks',()=>{
  const buttons=['present-perfect','present-perfect-continuous','tenses','verbs','new-irr-verbs','ing-spelling','grammar-quiz'].map(deck=>({dataset:{deck},classList:{toggle(){}},badge:{},querySelector(){return this.badge;}}));
  const syncSource=inline.slice(inline.indexOf('function syncDrillSide(){'),inline.indexOf('function shuffledQuestions(){'));
  vm.runInNewContext(`${bankSource}\nlet drillDeck='verbs';\n${syncSource}\nsyncDrillSide();`,{document:{querySelectorAll:()=>buttons}});
  assert.deepEqual(buttons.map(button=>button.badge.textContent),[100,30,112,80,20,80,60]);
});

test('mixed grammar quiz balances three topics, preserves shuffle and provides complete review metadata',()=>{
  assert.equal(banks.quiz.length,60);
  const counts={};
  for(const q of banks.quiz){
    counts[q.tense]=(counts[q.tense]||0)+1;
    assert.ok(q.theory?.trim()&&q.example?.trim());
    assert.doesNotMatch(q.answer,/\*|____/);
  }
  assert.deepEqual(counts,{pr:10,modal:20,ing:20,prc:10});
  for(let i=0;i<60;i+=3){
    assert.ok(['pr','prc'].includes(banks.quiz[i].tense));
    assert.equal(banks.quiz[i+1].tense,'modal');
    assert.equal(banks.quiz[i+2].tense,'ing');
  }
  const modal=banks.quiz.filter(q=>q.tense==='modal');
  assert.equal(modal[0].answer,'You mustn’t take photos here.');
  assert.equal(modal[1].answer,'You don’t have to complete it tonight.');
  assert.match(modal[0].theory,/prohibition/);
  assert.match(modal[1].theory,/no obligation/);
  assert.equal(modal[8].answer,'We will be able to visit you after the car is repaired.');
  assert.equal(modal[15].answer,'The floor is dry, so the cleaner must have finished already.');
  assert.equal(modal[17].answer,'He might have forgotten the password.');
  const forms=banks.quiz.filter(q=>q.tense==='ing').map(q=>q.answer);
  for(const answer of ['lie → lying','dye → dyeing','admit → admitting','offer → offering','panic → panicking','occur → occurring','travel → travelling / traveling','model → modelling / modeling'])assert.ok(forms.includes(answer));
  const active=inline.slice(inline.indexOf('function activeDrillBank(){'),inline.indexOf('function syncDrillSide(){'));
  const shuffle=inline.slice(inline.indexOf('function shuffledQuestions(){'),inline.indexOf('function restartDrill('));
  const metadata=inline.slice(inline.indexOf('/* Default explanations'),inline.indexOf('const taskHead ='));
  const result=vm.runInNewContext(`${bankSource}\n${metadata}\nlet drillDeck='grammar-quiz';\n${active}\n${shuffle}\n({selected:activeDrillBank(),shuffled:shuffledQuestions(),tense:TENSES.modal,theory:THEORY.modal,example:EXAMPLE.modal,task:TASKMETA['Choose the correct option']})`);
  assert.equal(result.selected.length,60);
  assert.deepEqual(Array.from(result.shuffled,q=>q.prompt).sort(),Array.from(banks.quiz,q=>q.prompt).sort());
  assert.equal(result.tense.name,'Modal verbs');
  assert.ok(result.theory&&result.example&&result.task.i);
  assert.match(html,/data-deck="grammar-quiz"[\s\S]*?<span>Grammar quiz<\/span><b>60<\/b>/);
});

test('mixed quiz results show all topics and missed modal cards',()=>{
  const metadata=inline.slice(inline.indexOf('/* Default explanations'),inline.indexOf('/* Each task type'));
  const showResult=inline.slice(inline.indexOf('function showResult(){'),inline.indexOf('/*',inline.indexOf('function showResult(){')));
  const resultBox={querySelector:()=>({})}, rail={style:{}};
  const document={createElement:()=>resultBox,getElementById:id=>{assert.equal(id,'rail');return rail;}};
  const source=`${bankSource}\n${metadata}\nconst results=GRAMMAR_QUIZ_QUESTIONS.map((q,i)=>({q,correct:i!==1}));\nconst stage={appendChild(){}};\nfunction updateHud(){}\nfunction styleSentence(s){return s;}\nfunction restartDrill(){}\n${showResult}\nshowResult();`;
  vm.runInNewContext(source,{document});
  assert.match(resultBox.innerHTML,/59<small> \/ 60/);
  assert.match(resultBox.innerHTML,/Modal verbs<\/span><span[^>]*>19\/20/);
  for(const label of ['Present Perfect','Present Perfect Continuous','-ING spelling','Worth another look:'])assert.ok(resultBox.innerHTML.includes(label));
  assert.ok(resultBox.innerHTML.includes('NO PHOTOGRAPHY'));
  assert.equal(rail.style.width,'100%');
});

test('-ING spelling covers the lesson patterns, valid regional forms and sentence corrections',()=>{
  assert.equal(banks.ing.length,80);
  const forms=banks.ing.filter(q=>q.task==='Write the -ing form');
  const fixes=banks.ing.filter(q=>q.task==='Fix the mistake');
  assert.equal(forms.length,73);
  assert.equal(fixes.length,7);
  const expected={work:'working',read:'reading',study:'studying',enjoy:'enjoying',make:'making',write:'writing',take:'taking',practise:'practising',see:'seeing',agree:'agreeing',be:'being',dye:'dyeing',lie:'lying',tie:'tying',die:'dying',run:'running',swim:'swimming',stop:'stopping',plan:'planning',wait:'waiting',help:'helping',snow:'snowing',fix:'fixing',play:'playing',begin:'beginning',prefer:'preferring',open:'opening',visit:'visiting',panic:'panicking',picnic:'picnicking',travel:'travelling / traveling',label:'labelling / labeling',cancel:'cancelling / canceling'};
  Object.assign(expected,{come:'coming',have:'having',leave:'leaving',move:'moving',use:'using',smile:'smiling',dance:'dancing',close:'closing',sit:'sitting',get:'getting',put:'putting',cut:'cutting',shop:'shopping',chat:'chatting',drop:'dropping',jog:'jogging',admit:'admitting',commit:'committing',permit:'permitting',refer:'referring',occur:'occurring',regret:'regretting',offer:'offering',happen:'happening',listen:'listening',enter:'entering',cook:'cooking',rain:'raining',clean:'cleaning',dream:'dreaming',ask:'asking',jump:'jumping',start:'starting',mix:'mixing',grow:'growing',stay:'staying',carry:'carrying',try:'trying',flee:'fleeing',model:'modelling / modeling'});
  for(const q of forms){
    const verb=q.prompt.split(' →')[0];
    assert.equal(q.answer,`${verb} → ${expected[verb]}`);
  }
  for(const q of banks.ing){
    assert.equal(q.tense,'ing');
    assert.ok(q.theory?.trim()&&q.example?.trim());
  }
  assert.deepEqual(Array.from(fixes,q=>q.answer),['She has been running for an hour.','We are lying on the beach.','He is studying for his exam.','They have been swimming all morning.','I am making dinner.','Thank you for agreeing to help.','The children are panicking.']);
  assert.match(forms.find(q=>q.prompt.startsWith('dye →')).theory,/colour/);
  assert.match(forms.find(q=>q.prompt.startsWith('travel →')).theory,/British.*American/);
  assert.match(forms.find(q=>q.prompt.startsWith('prefer →')).theory,/stressed/);
  const active=inline.slice(inline.indexOf('function activeDrillBank(){'),inline.indexOf('function syncDrillSide(){'));
  const shuffle=inline.slice(inline.indexOf('function shuffledQuestions(){'),inline.indexOf('function restartDrill('));
  const metadata=inline.slice(inline.indexOf('/* Default explanations'),inline.indexOf('/* Each task type'));
  const result=vm.runInNewContext(`${bankSource}\n${metadata}\nlet drillDeck='ing-spelling';\n${active}\n${shuffle}\n({selected:activeDrillBank(),shuffled:shuffledQuestions(),tense:TENSES.ing})`);
  assert.equal(result.selected.length,80);
  assert.deepEqual(Array.from(result.shuffled,q=>q.prompt).sort(),Array.from(banks.ing,q=>q.prompt).sort());
  assert.equal(result.tense.name,'-ING spelling');
});

test('New irr verbs is a separate twenty-card deck with new irregular forms and working shuffle',()=>{
  const expected={cost:'cost - cost - cost',hit:'hit - hit - hit',hurt:'hurt - hurt - hurt',let:'let - let - let',ring:'ring - rang - rung',rise:'rise - rose - risen',seek:'seek - sought - sought',shoot:'shoot - shot - shot',shut:'shut - shut - shut',spend:'spend - spent - spent',hear:'hear - heard - heard',sit:'sit - sat - sat',stand:'stand - stood - stood',win:'win - won - won',lead:'lead - led - led',hang:'hang - hung - hung',sweep:'sweep - swept - swept',bend:'bend - bent - bent',sink:'sink - sank - sunk',set:'set - set - set'};
  assert.equal(banks.newIrregular.length,20);
  for(const q of banks.newIrregular){
    const verb=q.prompt.split(' →')[0];
    assert.equal(q.answer,expected[verb]);
    assert.ok(!banks.verbs.some(old=>old.prompt===q.prompt));
    assert.ok(q.theory.trim()&&q.example.trim());
  }
  const active=inline.slice(inline.indexOf('function activeDrillBank(){'),inline.indexOf('function syncDrillSide(){'));
  const shuffle=inline.slice(inline.indexOf('function shuffledQuestions(){'),inline.indexOf('function restartDrill('));
  const result=vm.runInNewContext(`${bankSource}\nlet drillDeck='new-irr-verbs';\n${active}\n${shuffle}\n({selected:activeDrillBank(),shuffled:shuffledQuestions()})`);
  assert.equal(result.selected.length,20);
  assert.deepEqual(Array.from(result.shuffled,q=>q.prompt).sort(),Array.from(banks.newIrregular,q=>q.prompt).sort());
  assert.match(html,/data-deck="new-irr-verbs"[\s\S]*?<span>New irr verbs<\/span><b>20<\/b>/);
});

test('Present Perfect Continuous has exactly ten form, correction and build exercises',()=>{
  assert.equal(banks.continuous.length,30);
  const counts={};
  for(const q of banks.continuous){
    counts[q.task]=(counts[q.task]||0)+1;
    assert.equal(q.tense,'prc');
    assert.ok(q.theory.includes('have/has + been + verb-ing'));
    assert.match(q.answer,/\bbeen\s+[a-z]+ing\b/);
    assert.doesNotMatch(q.answer,/\*/);
  }
  assert.deepEqual(counts,{'Put the correct form':10,'Fix the mistake':10,'Build the sentence':10});
  assert.match(html,/data-deck="present-perfect-continuous"/);
  assert.equal(banks.continuous[12].answer,'He has been running and is out of breath.');
  assert.equal(banks.continuous[15].answer,'They have been learning English for three months.');
  assert.equal(banks.continuous[16].answer,'She has been working here since Monday.');
  assert.equal(banks.continuous[28].answer,'You have been spending a lot of time online lately.');
});

test('separate deck selection and shuffle use all thirty PPC questions, with complete metadata',()=>{
  const active=inline.slice(inline.indexOf('function activeDrillBank(){'),inline.indexOf('function syncDrillSide(){'));
  const shuffle=inline.slice(inline.indexOf('function shuffledQuestions(){'),inline.indexOf('function restartDrill('));
  const metadata=inline.slice(inline.indexOf('/* Default explanations'),inline.indexOf('/* Each task type'));
  const result=vm.runInNewContext(`${bankSource}\n${metadata}\nlet drillDeck='present-perfect-continuous';\n${active}\n${shuffle}\n({selected:activeDrillBank(),shuffled:shuffledQuestions(),theory:THEORY.prc,example:EXAMPLE.prc,tense:TENSES.prc})`);
  assert.equal(result.selected.length,30);
  assert.equal(result.shuffled.length,30);
  assert.deepEqual(Array.from(result.selected,q=>q.prompt).sort(),Array.from(result.shuffled,q=>q.prompt).sort());
  assert.equal(result.tense.name,'Present Perfect Continuous');
  assert.ok(result.theory.trim()&&result.example.trim());
});

test('thirty new verbs include fifteen regular and fifteen irregular forms',()=>{
  const expected={
    work:['worked','worked'],watch:['watched','watched'],play:['played','played'],
    clean:['cleaned','cleaned'],visit:['visited','visited'],finish:['finished','finished'],
    open:['opened','opened'],close:['closed','closed'],help:['helped','helped'],
    love:['loved','loved'],move:['moved','moved'],try:['tried','tried'],
    plan:['planned','planned'],stop:['stopped','stopped'],call:['called','called'],
    become:['became','become'],bite:['bit','bitten'],blow:['blew','blown'],
    build:['built','built'],dig:['dug','dug'],feed:['fed','fed'],fight:['fought','fought'],
    forget:['forgot','forgotten'],freeze:['froze','frozen'],hide:['hid','hidden'],
    hold:['held','held'],lend:['lent','lent'],shake:['shook','shaken'],
    steal:['stole','stolen'],understand:['understood','understood']
  };
  assert.equal(banks.added.length,30);
  const regular=new Set(['work','watch','play','clean','visit','finish','open','close','help','love','move','try','plan','stop','call']);
  assert.equal(banks.added.filter(([verb])=>regular.has(verb)).length,15);
  assert.equal(banks.added.filter(([verb])=>!regular.has(verb)).length,15);
  for(const [verb,second,third,example,theory] of banks.added){
    assert.deepEqual([second,third],expected[verb]);
    assert.ok(example.includes(` ${third} `)||example.includes(` ${third}.`),example);
    assert.ok(theory.trim());
    assert.equal(banks.verbs.find(q=>q.prompt.startsWith(`${verb} →`)).answer,`${verb} - ${second} - ${third}`);
  }
});
