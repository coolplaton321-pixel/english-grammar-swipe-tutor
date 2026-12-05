"""Build the standalone perfect-forms, reading and modals student test."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
questions = []
sections = [
    dict(title='Perfect forms', note='Present perfect simple vs present perfect continuous.', groups=[]),
    dict(title='Reading', note='Read the passage, match the headings and complete the sentences.', groups=[]),
    dict(title='Modal verbs', note='Meaning, verb forms and deductions about the past.', groups=[]),
]
current = 0


def group(title, instruction):
    sections[current]['groups'].append(dict(title=title, instruction=instruction, ids=[]))


def q(kind, prompt, answer, explanation, options=None, accepted=None, paragraph=None, evidence=None, limit=None):
    item = dict(id=len(questions)+1, section=current, kind=kind, prompt=prompt,
                answer=answer, accepted=accepted or [answer], explanation=explanation)
    for key, value in dict(options=options, paragraph=paragraph, evidence=evidence, limit=limit).items():
        if value is not None:
            item[key] = value
    questions.append(item)
    sections[current]['groups'][-1]['ids'].append(item['id'])


group('Choose the best answer', 'Choose ONE answer. Pay attention to the meaning and the stated focus, not just a time expression.')
q('choice', 'Leo ______ three chapters so far. The sentence counts completed chapters.', 'has read',
  'Use the simple form to report how many chapters are complete. Read is also the past participle.',
  ['has read', 'has been reading', 'has reading'])
q('choice', 'Which sentence focuses on the activity over the morning without saying that the report is finished?',
  'She has been writing the report all morning.',
  'The continuous form emphasises the activity and its duration; it does not establish that the report is complete.',
  ['She has written the report.', 'She has been writing the report all morning.', 'She has already completed the report.'])
q('choice', 'I ______ Sam since primary school. Know describes a state.', 'have known',
  'Know is normally a stative verb. Use the simple form for a state continuing from the past until now.',
  ['have been knowing', 'have knew', 'have known'])
q('choice', 'Choose the form that focuses on recent activity: Your boots are muddy. ______ through the fields?',
  'Have you been walking',
  'The continuous form focuses on the recent activity that explains the muddy boots. The walk may have just stopped.',
  ['Have you been walking', 'Have you walked', 'Have you been walk'])
q('choice', 'A student says, “I have been reading that novel.” What can you conclude?',
  'The sentence does not tell us whether the student has finished the novel.',
  'The continuous form describes the reading activity without guaranteeing a completed book.',
  ['The student has definitely finished the novel.', 'The sentence does not tell us whether the student has finished the novel.', 'The student has never opened the novel.'])
q('choice', '“I have painted all four walls.” What does the simple form emphasise here?',
  'The completed result.',
  'All four walls identifies a completed amount of work. The simple form presents that result.',
  ['Only the duration of the activity.', 'A future plan.', 'The completed result.'])
q('choice', 'We ______ this car since 2018. Own describes possession.', 'have owned',
  'Own normally describes a state, so use the simple form even with since.',
  ['have been owning', 'have owned', 'have own'])
q('choice', 'Which question has the correct word order?', 'How long have you been learning French?',
  'Question order: How long + have + subject + been + verb-ing?',
  ['How long you have been learning French?', 'How long has you been learning French?', 'How long have you been learning French?'])

group('Complete and correct', 'For 9–12, write only the missing word. For 13–16, rewrite the complete sentence correctly.')
q('completion', 'Use finish: I have already ______ the first task.', 'finished',
  'After have, use the past participle. Finish is regular: finished.')
q('completion', 'Use run: He has been ______ in the park for forty minutes.', 'running',
  'After has been, use the -ing form. Double the final n in run: running.')
q('completion', 'Use write: She has ______ three letters today.', 'written',
  'Write → wrote → written. The past participle after has is written.')
q('completion', 'Use try: We have been ______ to fix the printer all morning.', 'trying',
  'Keep the y in try when adding -ing: trying.')
q('correction', 'Correct the sentence: She have been preparing for the interview all week.',
  'She has been preparing for the interview all week.',
  'Use has with she. Keep been + preparing for the activity over the week.',
  accepted=['She has been preparing for the interview all week.', "She's been preparing for the interview all week."])
q('correction', 'Correct the sentence: I have knew my neighbour for ten years.',
  'I have known my neighbour for ten years.',
  'Know → knew → known. Use known after have. Know is normally used in the simple form.',
  accepted=['I have known my neighbour for ten years.', "I've known my neighbour for ten years.",
            'I have known my neighbor for ten years.', "I've known my neighbor for ten years."])
q('correction', 'Correct the sentence: Has he been work on the project since Monday?',
  'Has he been working on the project since Monday?',
  'After has been, use the -ing form working.')
q('correction', 'Correct the sentence: They have been waiting since two hours.',
  'They have been waiting for two hours.',
  'Two hours is a duration, so use for. Since introduces a starting point.',
  accepted=['They have been waiting for two hours.', "They've been waiting for two hours."])

current = 1
sections[1]['passage'] = dict(title='A library of useful things', paragraphs=[
('A', 'Most people need a drill only occasionally, yet many households own one. The same is true of carpet cleaners, camping equipment and large cooking pots. These objects cost money, occupy cupboards and may spend most of their lives unused. In the fictional town of Millbridge, a group of residents began asking whether access mattered more than ownership. Their answer was a library that would lend useful objects instead of books. The aim was not to persuade everyone to stop buying things. It was to make occasional tasks affordable without requiring every household to store the same collection of rarely used equipment.'),
('B', 'Before opening a permanent service, the organisers ran a short trial. They invited residents to list items they needed and objects they could offer. The responses were surprisingly different from the organisers’ first guesses: decorating tools were requested much more often than expensive electronic equipment. The group then arranged to use a former ticket office near the bus station. Its central location mattered more than its size, because members needed to collect and return items easily. Rather than accepting every donation, volunteers selected equipment that was useful, complete and straightforward to maintain. Several impressive-looking machines were refused because essential pieces were missing.'),
('C', 'A clear borrowing system made the small collection easier to manage. Members could search an online catalogue, which included photographs, instructions and information about availability. Most items could be borrowed for three weeks, giving people enough time to finish a modest home project. At collection, borrowers had to show a membership card so that volunteers could connect each loan to the correct account. The same volunteers checked that everything was present when an object came back. A set of labels inside each box identified its contents. This reduced disagreements about missing pieces and helped users pack equipment correctly before returning it.'),
('D', 'Having access to a tool does not automatically mean knowing how to use it. For certain items, a borrower first attended a safety demonstration led by a trained volunteer. These sessions covered basic operation, protective equipment and the limits of the tool. They were not professional qualifications, and volunteers were careful to explain when a task required a specialist. Some members initially saw this preparation as an unnecessary delay. Later, several said it had made them more confident about asking questions. The organisers found that a service based on sharing equipment also needed a practical way to share knowledge and recognise the limits of that knowledge.'),
('E', 'Maintenance soon became as important as lending. Volunteers kept repair logs for frequently borrowed items, recording faults, replacement dates and work already completed. These records helped them notice repeated problems instead of treating each failure as a new surprise. The group also kept spare parts for equipment that could be repaired economically. However, the organisers avoided claiming that every loan prevented a new purchase. Some borrowers would otherwise have hired a tool, borrowed from a friend or postponed the job. The environmental benefit therefore depended on how members would have acted without the library, a question that loan numbers alone could not answer.'),
('F', 'After the first year, the main difficulty was finding enough people to keep the service open. The organisers introduced weekend shifts so that volunteers with weekday jobs could help. They also made instructions clearer, allowing new team members to take responsibility without repeatedly asking the original founders. The library has now lent hundreds of objects, and volunteers have been improving the system since it opened. Its future depends on more than a popular idea or an impressive collection. A dependable service requires ordinary routines, realistic promises and enough shared responsibility to continue when its most enthusiastic supporters need a break.')
], headings=[
('i', 'Why electronic equipment became the main attraction'),
('ii', 'Learning to use equipment responsibly'),
('iii', 'Testing demand before choosing a location and collection'),
('iv', 'Keeping the service going through shared responsibility'),
('v', 'Access as an alternative to owning rarely used objects'),
('vi', 'A system for borrowing and returning equipment'),
('vii', 'Replacing volunteers with a commercial delivery service'),
('viii', 'Maintaining equipment and questioning environmental claims')
])
group('Matching headings', 'Choose the correct heading, i–viii, for paragraphs A–F. Use each heading once. Two headings are extra. Match the main idea, not just a repeated word.')
for letter, answer, evidence, explanation in [
('A', 'v', 'whether access mattered more than ownership.', 'Paragraph A introduces sharing as an alternative to owning equipment that is rarely needed.'),
('B', 'iii', 'Before opening a permanent service, the organisers ran a short trial.', 'The paragraph describes checking what people need, choosing a convenient site and selecting suitable donations.'),
('C', 'vi', 'A clear borrowing system made the small collection easier to manage.', 'The catalogue, loan period, membership checks and box labels form the borrowing and returning system.'),
('D', 'ii', 'a borrower first attended a safety demonstration led by a trained volunteer.', 'The main idea is helping people use equipment safely and understand when specialist help is needed.'),
('E', 'viii', 'the organisers avoided claiming that every loan prevented a new purchase.', 'The paragraph links maintenance records with a careful evaluation of the library’s environmental benefits.'),
('F', 'iv', 'A dependable service requires ordinary routines, realistic promises and enough shared responsibility', 'The final paragraph focuses on the people and routines needed to sustain the service.')
]:
    q('heading', f'Paragraph {letter}', answer, explanation,
      options=[n for n, _ in sections[1]['passage']['headings']], paragraph=letter, evidence=evidence)

group('Sentence completion', 'Complete the sentences. Choose NO MORE THAN THREE WORDS from the passage for each answer. Copy the words exactly. Answers follow the order of the information in the passage.')
for prompt, answer, letter, evidence, explanation in [
('The group used a ______ close to the bus station as its base.', 'former ticket office', 'B', 'use a former ticket office near the bus station.', 'The base was a former ticket office. Ticket office is also accepted because it identifies the same building.'),
('Photographs and availability information were provided in an ______.', 'online catalogue', 'C', 'Members could search an online catalogue', 'The online catalogue contained the photographs, instructions and availability information.'),
('The usual loan period for most objects was ______.', 'three weeks', 'C', 'Most items could be borrowed for three weeks', 'Three weeks is the period explicitly given for most loans.'),
('Borrowers needed to show a ______ when collecting an item.', 'membership card', 'C', 'borrowers had to show a membership card', 'The membership card linked the loan to the borrower’s account.'),
('Before borrowing certain items, members had to attend a ______.', 'safety demonstration', 'D', 'a borrower first attended a safety demonstration', 'The required preparation was a safety demonstration, not a professional qualification.'),
('Volunteers recorded faults and previous maintenance in ______.', 'repair logs', 'E', 'Volunteers kept repair logs for frequently borrowed items, recording faults', 'Repair logs contained the faults, replacement dates and completed maintenance.'),
('For items worth repairing, the group kept ______ available.', 'spare parts', 'E', 'The group also kept spare parts for equipment that could be repaired economically.', 'Spare parts supported repairs that were economically worthwhile.'),
('To involve people who worked during the week, the group introduced ______.', 'weekend shifts', 'F', 'The organisers introduced weekend shifts', 'Weekend shifts let volunteers with weekday jobs contribute.')
]:
    q('completion', prompt, answer, explanation, paragraph=letter, evidence=evidence, limit=3)

current = 2
questions[22]['accepted'] = ['former ticket office', 'ticket office']
group('Choose the correct meaning', 'Choose ONE answer that fits the context.')
q('choice', 'The notice says NO ENTRY. You ______ go through this door.', 'mustn’t',
  'Mustn’t expresses prohibition. Don’t have to would mean that entering is optional.',
  ['mustn’t', 'don’t have to', 'might'])
q('choice', 'Lunch is provided, so bringing your own food is optional. You ______ bring a sandwich.', 'don’t have to',
  'Don’t have to means there is no obligation. It does not forbid bringing food.',
  ['mustn’t', 'don’t have to', 'can’t'])
q('choice', 'I can hear music and see her bag by the door. She ______ be at home.', 'must',
  'Must expresses a strong deduction based on evidence, rather than a rule or obligation.',
  ['must', 'mustn’t', 'should have'])
q('choice', 'Which is a correctly formed polite request?', 'Could you wait a moment, please?',
  'Could you + base verb makes a polite request. Do not put to after could.',
  ['Could you to wait a moment, please?', 'Could you waiting a moment, please?', 'Could you wait a moment, please?'])
group('Complete and correct', 'For 35–38, write only the missing words. For 39–40, rewrite the complete corrected sentence.')
q('completion', 'Use can + speak: She ______ three languages.', 'can speak',
  'A core modal takes the base verb: can speak, not can speaks.')
q('completion', 'Use have to in the negative: We ______ bring any equipment; everything is supplied.', 'do not have to',
  'Do not have to expresses no necessity. The contracted form don’t have to is also correct.',
  accepted=['do not have to', "don't have to"])
q('completion', 'Use must + leave for a deduction about the past: His coat is gone. He ______ already.', 'must have left',
  'Must + have + past participle expresses a strong deduction about the past. Leave → left → left.',
  accepted=['must have left', "must've left"])
q('completion', 'Use should + tell for a missed action: You didn’t warn me. You ______ me earlier.', 'should have told',
  'Should have + past participle can criticise an action that did not happen. Tell → told → told.',
  accepted=['should have told', "should've told"])
q('correction', 'Correct the sentence: He can speaks Italian very well.', 'He can speak Italian very well.',
  'Use the base form speak after can. Do not add a third-person -s.')
q('correction', 'Correct the sentence: We might must change our plans.', 'We might have to change our plans.',
  'Two core modals do not normally go together. Might have to expresses possible necessity.')

assert len(questions) == 40
passage = sections[1]['passage']
passage['wordCount'] = len(re.findall(r"\b\w+(?:['’-]\w+)*\b", ' '.join(t for _, t in passage['paragraphs'])))
for s in sections:
    for g in s['groups']:
        g['range'] = f"{g['ids'][0]}–{g['ids'][-1]}"
for item in questions:
    if item.get('paragraph'):
        text = dict(passage['paragraphs'])[item['paragraph']]
        assert item['evidence'] in text, item['id']
        if item['kind'] == 'completion':
            assert item['answer'] in text and len(item['answer'].split()) <= 3, item['id']

css = (ROOT/'tests-content/modal-verbs-test.html').read_text().split('<style>', 1)[1].split('</style>', 1)[0]
extra_css = '''
.guide-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}.guide-card{background:white;border:1px solid var(--line);border-radius:12px;padding:24px}.guide-card h3{margin-bottom:13px}.guide-card p{font-size:14px;margin-bottom:12px}.structure{padding:10px 12px;border-radius:7px;background:var(--mint);font-size:13px!important}.marker-list{font-size:14px;line-height:1.9}.guide-note{margin-top:18px;padding:17px 20px;background:#edf1e9;border-radius:10px;font-size:14px}.guide-note p:last-child{margin-bottom:0}.guide-actions{margin:24px 0;display:flex;gap:12px;flex-wrap:wrap}.guide-meta{display:flex;gap:16px;flex-wrap:wrap;align-items:center;margin:15px 0}.guide-meta label{font-size:13px}.guide-meta input{border:1px solid var(--line);padding:8px 10px;border-radius:7px;width:210px;max-width:100%;background:white}.top .btn{font-size:12px;padding:7px 10px}.task-group{margin-bottom:25px}.task-group+.task-group{border-top:1px solid var(--line);padding-top:22px}.reading-layout{grid-template-columns:minmax(0,1.1fr) minmax(290px,.9fr)}.reading-layout .passage-column{position:sticky;top:15px;min-width:0}.passage{max-height:calc(100vh - 120px)}.passage p{margin-bottom:24px}.reading-questions .answer-input{min-width:0}.heading-list ol{list-style-type:lower-roman;margin:0;padding-left:22px}.heading-list li{margin:4px 0}.heading-select{max-width:220px}.stats{grid-template-columns:repeat(3,1fr)}.review-options{font-size:12px;color:var(--muted)}.print-reading{display:none}#evidence-dialog{width:min(850px,calc(100vw - 28px));max-height:90vh;overflow:auto}#evidence-dialog .passage{max-height:none;border:0;padding:0}.evidence-quote{border-left:3px solid #9dbca6;padding-left:12px;margin:12px 0}.reading-questions h3{margin-top:0}.question:focus{outline:2px solid var(--green);outline-offset:3px}
@media(max-width:1050px){.reading-layout{grid-template-columns:1fr}.reading-layout .passage-column{position:static}.passage{max-height:65vh}}
@media(max-width:700px){.guide-grid{grid-template-columns:1fr}.guide-card{padding:19px}.top .meta{gap:8px}.stats{grid-template-columns:1fr}.guide-meta{display:grid;gap:10px}}
@media print{#front-page{display:block!important;break-after:page}.guide-actions,.guide-meta,.top,.hero,.pills,dialog{display:none!important}.guide-grid{grid-template-columns:1fr 1fr}.guide-card{padding:14px}.guide-card p,.guide-note,.marker-list{font-size:10pt}.guide-note{padding:12px}.print-reading{display:block;break-after:page}.print-reading p{font:11pt/1.6 Georgia,serif}.stats{grid-template-columns:repeat(3,1fr)}}
'''
guide = '''
<section id="front-page" aria-labelledby="guide-title">
<div class="eyebrow">Front page · grammar reference</div><h2 id="guide-title" tabindex="-1">Present perfect: simple &amp; continuous</h2>
<div class="guide-grid">
<article class="guide-card"><h3>Present perfect simple</h3>
<p>Focus on a result, experience, completed amount, or a state continuing until now.</p>
<p class="structure"><b>Positive</b><br>Subject + have/has + past participle (V3)</p>
<p class="structure"><b>Negative</b><br>Subject + have/has + not + V3</p>
<p class="structure"><b>Question</b><br>Have/Has + subject + V3?</p>
<p>I have repaired the chair.<br>She hasn’t read the email.<br>Have you ever ridden a horse?</p>
<b>Common marker words</b><p class="marker-list">already · just · yet · ever · never · so far · up to now · today · this week</p>
</article>
<article class="guide-card"><h3>Present perfect continuous</h3>
<p>Focus on an activity over time, repeated recent activity, or recent activity with a visible effect. It may still be happening or may have just stopped.</p>
<p class="structure"><b>Positive</b><br>Subject + have/has + been + verb-ing</p>
<p class="structure"><b>Negative</b><br>Subject + have/has + not + been + verb-ing</p>
<p class="structure"><b>Question</b><br>Have/Has + subject + been + verb-ing?</p>
<p>I have been repairing the chair.<br>She hasn’t been sleeping well.<br>Have you been waiting long?</p>
<b>Common time expressions</b><p class="marker-list">for · since · how long · all morning · all day · lately · recently</p>
</article></div>
<div class="guide-note"><p><b>Meaning comes first.</b> Marker words are clues, not automatic tense rules. <b>For</b>, <b>since</b>, <b>how long</b>, <b>lately</b> and <b>recently</b> can occur with both forms. Use <b>for</b> with a duration and <b>since</b> with a starting point.</p>
<p><b>Compare:</b> “I have written three emails” counts completed results. “I have been writing emails for an hour” focuses on the activity.</p>
<p><b>State verbs:</b> normally use the simple form with <b>know, believe, own, understand</b>: “I have known her for years.”</p></div>
<div class="guide-meta"><label>Student name <input id="student-name" autocomplete="name" maxlength="100"></label><span class="tiny">40 questions · about 50–60 minutes · answers after submission</span></div>
<div class="guide-actions"><button class="btn primary" id="start-test" type="button">Start test →</button></div>
</section>'''

body = '''
<header class="top"><div class="brand"><i>S.</i>Student Test</div><div class="meta"><button class="btn" id="guide-button" type="button">Grammar guide</button><span id="timer" aria-label="Time spent">00:00</span></div></header>
<div class="layout"><aside><div class="sticky"><div class="eyebrow">Your student test</div><nav class="side-nav" aria-label="Test sections" id="navigation"></nav><div class="progress-track" role="progressbar" aria-label="Questions answered" aria-valuemin="0" aria-valuemax="40" aria-valuenow="0" id="progress"><div id="progress-fill" style="width:0%"></div></div><div class="tiny" id="progress-label">0 of 40 answered</div><div class="jump-grid" id="jumps" aria-label="Jump to a question"></div><div class="side-note">One point per question.<br>Change any answer before submitting.<br><br><span id="save-state">Your progress stays in this browser.</span><br><button class="btn text" id="reset-side" type="button">Start a fresh attempt</button></div></div></aside>
<main><div class="hero" id="cover-hero"><div><div class="eyebrow">English Tutor Swipe · student test</div><h1>Grammar.<br>Reading. Meaning.</h1><p class="lede">Present perfect simple &amp; continuous, an original B2 reading passage and modal verbs. Review the guide, then begin.</p></div><div class="hero-badge"><b>40</b>questions<br>three sections</div></div>
GUIDE
<div id="work-area" hidden><div id="sections"></div><div class="section-controls"><button class="btn" id="previous" type="button">← Previous section</button><span class="tiny" id="section-count"></span><button class="btn primary" id="next" type="button">Next section →</button></div></div>
<section id="results" hidden aria-labelledby="result-title"><div class="print-only"><h1>Student Test · Results</h1><p id="print-student"></p></div><div class="eyebrow">Attempt complete</div><h2 id="result-title" tabindex="-1">Your student test results</h2><div id="score-summary"></div><div class="toolbar"><label class="sr-only" for="review-filter">Filter questions</label><select id="review-filter" class="answer-input"><option value="all">All questions</option><option value="incorrect">Incorrect &amp; unanswered</option><option value="correct">Correct only</option><option value="section-0">Perfect forms only</option><option value="section-1">Reading only</option><option value="section-2">Modal verbs only</option></select><button class="btn" id="download" type="button">Download results</button><button class="btn" id="print" type="button">Print review</button><button class="btn primary" id="retry" type="button">Retake test</button></div><p class="tiny" id="filter-count"></p><div class="print-reading" id="print-reading"></div><div id="review-list" class="q-grid"></div></section>
<p class="source-note">Original practice at roughly B2 level. The reading tasks follow <a href="https://ielts.org/take-a-test/test-types/ielts-academic-test/ielts-academic-format-reading" target="_blank" rel="noopener">IELTS Reading conventions</a>; this is not an official IELTS paper or band score. Grammar reference: British Council <a href="https://learnenglish.britishcouncil.org/free-resources/grammar/b1-b2/present-perfect" target="_blank" rel="noopener">present perfect</a> and <a href="https://learnenglish.britishcouncil.org/free-resources/grammar/b1-b2/present-perfect-simple-continuous" target="_blank" rel="noopener">simple and continuous</a>. Millbridge and its library are fictional. Use the passage to answer the reading questions.</p><footer>Student Test · Works offline · Separate saved attempt</footer></main></div>
<dialog id="submit-dialog"><h2>Ready to see your results?</h2><p id="submit-description"></p><div class="toolbar"><button class="btn" id="cancel-submit" type="button">Keep working</button><button class="btn primary" id="confirm-submit" type="button">Submit test</button></div></dialog>
<dialog id="reset-dialog"><h2>Start a new attempt?</h2><p>This clears only this student test’s answers, name and results in this browser.</p><div class="toolbar"><button class="btn" id="cancel-reset" type="button">Keep my attempt</button><button class="btn primary" id="confirm-reset" type="button">Start again</button></div></dialog>
<dialog id="evidence-dialog"><div class="eyebrow" id="evidence-label"></div><h2 id="evidence-title"></h2><div class="passage" id="evidence-text"></div><button class="btn" id="close-evidence" type="button">Close passage</button></dialog>
<div class="sr-only" aria-live="polite" id="announcement"></div>
'''.replace('GUIDE', guide)

core = r'''
const TOTAL=DATA.questions.length;
function normalize(value){return String(value??'').normalize('NFKC').toLowerCase().replace(/[‘’]/g,"'").replace(/[.,!?;:]/g,'').replace(/\s+/g,' ').trim();}
function wordCount(value){const s=String(value??'').trim();return s?s.split(/\s+/).length:0;}
function gradeQuestion(q,answer){const clean=normalize(answer);return clean!==''&&(!q.limit||wordCount(answer)<=q.limit)&&q.accepted.some(a=>normalize(a)===clean);}
function gradeAll(answers){return DATA.questions.map(q=>({id:q.id,correct:gradeQuestion(q,answers[q.id]),unanswered:!String(answers[q.id]||'').trim()}));}
function summarize(answers){const grades=gradeAll(answers);return {correct:grades.filter(g=>g.correct).length,total:TOTAL,sections:DATA.sections.map((_,s)=>grades.filter((g,i)=>DATA.questions[i].section===s&&g.correct).length),unanswered:grades.filter(g=>g.unanswered).length};}
function escapeHTML(value){return String(value??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
'''

ui = r'''
const KEY='student-perfect-reading-modals-v1';
const $=id=>document.getElementById(id);
const freshState=()=>({answers:{},section:0,submitted:false,started:false,elapsed:0,name:''});
let state=freshState(),view='guide',canSave=true;
try{const saved=JSON.parse(localStorage.getItem(KEY));if(saved&&typeof saved==='object'){
  state.answers=Object.fromEntries(DATA.questions.map(q=>[q.id,typeof saved.answers?.[q.id]==='string'?saved.answers[q.id].slice(0,1000):'']));
  state.section=Number.isInteger(saved.section)&&saved.section>=0&&saved.section<DATA.sections.length?saved.section:0;
  state.submitted=saved.submitted===true;state.started=saved.started===true||state.submitted;
  state.elapsed=Number.isFinite(saved.elapsed)&&saved.elapsed>=0?saved.elapsed:0;
  state.name=typeof saved.name==='string'?saved.name.slice(0,100):'';
}}catch(e){canSave=false;}
let lastTick=Date.now();
function save(){try{localStorage.setItem(KEY,JSON.stringify(state));}catch(e){canSave=false;}$('save-state').textContent=canSave?'Your progress stays in this browser.':'Browser saving is unavailable. Keep this tab open.';}
function announce(text){$('announcement').textContent=text;}
function setView(next){view=next;lastTick=Date.now();$('front-page').hidden=next!=='guide';$('cover-hero').hidden=next!=='guide';$('work-area').hidden=next!=='work';$('results').hidden=next!=='results';renderNavigation();}
function showGuide(focus=true){setView('guide');$('start-test').textContent=state.submitted?'Return to results →':state.started?'Resume test →':'Start test →';if(focus)$('guide-title').focus();}
function renderNavigation(){
  $('navigation').innerHTML=DATA.sections.map((s,i)=>`<button type="button" class="nav ${view==='work'&&state.section===i?'active':''}" data-section="${i}" ${view==='work'&&state.section===i?'aria-current="step"':''}><span>${i+1}</span>${escapeHTML(s.title)}</button>`).join('')+(state.submitted?`<button type="button" class="nav ${view==='results'?'active':''}" id="results-nav">Your results</button>`:'');
  $('navigation').querySelectorAll('[data-section]').forEach(b=>b.onclick=()=>{if(state.submitted){$('review-filter').value='section-'+b.dataset.section;showResults();}else setSection(Number(b.dataset.section));});
  $('results-nav')?.addEventListener('click',()=>{$('review-filter').value='all';showResults();});
  const marks=state.submitted?gradeAll(state.answers):[];
  $('jumps').innerHTML=DATA.questions.map((q,i)=>`<button type="button" class="jump ${state.submitted?(marks[i].correct?'right':'wrong'):(state.answers[q.id]?.trim()?'answered':'')}" data-id="${q.id}" aria-label="Question ${q.id}${state.submitted?(marks[i].correct?', correct':', incorrect or unanswered'):(state.answers[q.id]?.trim()?', answered':', unanswered')}">${q.id}</button>`).join('');
  $('jumps').querySelectorAll('button').forEach(b=>b.onclick=()=>jumpTo(Number(b.dataset.id)));
}
function updateProgress(){const count=DATA.questions.filter(q=>state.answers[q.id]?.trim()).length;$('progress-fill').style.width=count/TOTAL*100+'%';$('progress').setAttribute('aria-valuenow',count);$('progress-label').textContent=`${count} of ${TOTAL} answered`;renderNavigation();}
function questionHTML(q){
  let input;
  if(q.kind==='heading')input=`<label class="sr-only" for="answer-${q.id}">Answer for question ${q.id}</label><select class="answer-input heading-select" id="answer-${q.id}" data-q="${q.id}"><option value="">Choose a heading…</option>${q.options.map(o=>`<option value="${o}" ${state.answers[q.id]===o?'selected':''}>${o}</option>`).join('')}</select>`;
  else if(q.options)input='<div class="options">'+q.options.map(o=>`<label class="option"><input type="radio" name="q${q.id}" data-q="${q.id}" value="${escapeHTML(o)}" ${state.answers[q.id]===o?'checked':''}><span>${escapeHTML(o)}</span></label>`).join('')+'</div>';
  else input=`<label class="sr-only" for="answer-${q.id}">Answer for question ${q.id}</label><input class="answer-input" id="answer-${q.id}" data-q="${q.id}" value="${escapeHTML(state.answers[q.id]||'')}" placeholder="${q.kind==='correction'?'Write the complete corrected sentence…':q.limit?'No more than three words…':'Write only the missing word(s)…'}" autocomplete="off" autocapitalize="off" spellcheck="false" maxlength="1000">`;
  return `<article class="question" id="question-${q.id}" role="group" aria-labelledby="prompt-${q.id}"><div class="q-top"><span class="q-number">${q.id}</span><div class="q-content"><p class="q-prompt" id="prompt-${q.id}">${escapeHTML(q.prompt)}</p>${input}</div></div></article>`;
}
function passageHTML(evidence){const p=DATA.sections[1].passage;return `<h2>${escapeHTML(p.title)}</h2>`+p.paragraphs.map(([l,t])=>{let content=escapeHTML(t);if(evidence?.paragraph===l){const at=t.indexOf(evidence.evidence);content=escapeHTML(t.slice(0,at))+'<mark class="evidence-mark">'+escapeHTML(evidence.evidence)+'</mark>'+escapeHTML(t.slice(at+evidence.evidence.length));}return `<p><span class="para-label">${l}</span>${content}</p>`;}).join('');}
function renderSections(){
  $('sections').innerHTML=DATA.sections.map((s,i)=>{const tasks=s.groups.map(g=>`<section class="task-group" aria-label="Questions ${g.range}: ${escapeHTML(g.title)}"><h3>Questions ${g.range} · ${escapeHTML(g.title)}</h3><p class="reading-instructions">${escapeHTML(g.instruction)}</p>${g.title==='Matching headings'?`<div class="heading-list"><b>List of headings</b><ol>${s.passage.headings.map(([,h])=>`<li>${escapeHTML(h)}</li>`).join('')}</ol></div>`:''}<div class="q-grid">${g.ids.map(id=>questionHTML(DATA.questions[id-1])).join('')}</div></section>`).join('');return `<section id="section-${i}" ${state.section===i?'':'hidden'} aria-labelledby="section-title-${i}"><div class="section-heading"><div><div class="eyebrow">Section ${i+1} of ${DATA.sections.length}</div><h2 id="section-title-${i}" tabindex="-1">${escapeHTML(s.title)}</h2><p>${escapeHTML(s.note)}</p></div><span class="pill">${DATA.questions.filter(q=>q.section===i).length} questions</span></div>${s.passage?`<div class="reading-layout"><div class="passage-column"><article class="passage" aria-label="Reading passage" tabindex="0"><div class="eyebrow">Original B2 reading · ${s.passage.wordCount} words</div>${passageHTML()}</article></div><div class="reading-questions">${tasks}</div></div>`:tasks}</section>`;}).join('');
  $('sections').querySelectorAll('[data-q]').forEach(input=>input.addEventListener(input.tagName==='INPUT'&&input.type!=='radio'?'input':'change',()=>{state.answers[input.dataset.q]=input.value;save();updateProgress();}));
}
function setSection(section,focus=true){state.section=section;state.started=true;setView('work');document.querySelectorAll('#sections > section').forEach((el,i)=>el.hidden=i!==section);$('previous').disabled=section===0;$('next').textContent=section===DATA.sections.length-1?'Submit test →':'Next section →';$('section-count').textContent=`Section ${section+1} of ${DATA.sections.length}`;save();if(focus){$('section-title-'+section).focus({preventScroll:true});$('work-area').scrollIntoView({behavior:'smooth',block:'start'});}}
function jumpTo(id){const q=DATA.questions[id-1];if(state.submitted){$('review-filter').value='all';showResults();$('review-'+id).scrollIntoView({block:'center'});$('review-'+id).focus({preventScroll:true});}else{setSection(q.section,false);const el=$('question-'+id);el.scrollIntoView({block:'center'});el.querySelector('input,select').focus({preventScroll:true});}}
function requestSubmit(){const missing=DATA.questions.filter(q=>!state.answers[q.id]?.trim()).length;$('submit-description').textContent=missing?`You have ${missing} unanswered question${missing===1?'':'s'}. These will score 0. Submit now or keep working.`:`You have answered all ${TOTAL} questions. Submit to see your score, explanations and reading evidence.`;$('submit-dialog').showModal();}
function submit(){state.submitted=true;save();$('submit-dialog').close();showResults();$('result-title').focus();$('results').scrollIntoView({block:'start'});announce('Test submitted. Your results are ready.');}
function answerLabel(q,value){if(!value)return 'Not answered';if(q.kind==='heading'){const h=DATA.sections[1].passage.headings.find(([n])=>n===value);return h?value+' · '+h[1]:value;}return value;}
function showResults(){
  setView('results');const grades=gradeAll(state.answers),score=summarize(state.answers);
  $('score-summary').innerHTML=`<div class="score-intro"><div class="score-ring" style="--score:${score.correct/TOTAL*100}%"><div><b>${Math.round(score.correct/TOTAL*100)}%</b><span class="tiny">${score.correct} / ${TOTAL}</span></div></div><div><h2>${state.name?escapeHTML(state.name)+' · ':''}Your practice score</h2><p class="lede">${TOTAL-score.correct} incorrect or unanswered · ${score.unanswered} left blank<br>${formatTime(state.elapsed)} spent · One point per question</p></div></div><div class="stats">${DATA.sections.map((s,i)=>`<div class="stat"><b>${score.sections[i]}<small> / ${DATA.questions.filter(q=>q.section===i).length}</small></b><span>${escapeHTML(s.title)}</span></div>`).join('')}</div>`;
  $('review-list').innerHTML=DATA.questions.map((q,i)=>{const g=grades[i];return `<article class="question ${g.correct?'correct':'incorrect'}" id="review-${q.id}" tabindex="-1" data-correct="${g.correct}" data-section="${q.section}"><div class="q-top"><span class="q-number">${q.id}</span><div class="q-content"><div class="review-heading">${escapeHTML(DATA.sections[q.section].title)}</div><p class="q-prompt">${escapeHTML(q.prompt)}</p>${q.kind==='choice'?`<p class="review-options">${q.options.map(escapeHTML).join(' · ')}</p>`:''}<div class="feedback"><p class="${g.correct?'':'your-wrong'}"><b>Your answer:</b> ${escapeHTML(answerLabel(q,state.answers[q.id]))}</p><p class="correct-answer"><b>Correct answer:</b> ${escapeHTML(answerLabel(q,q.answer))}</p><p class="explanation">${escapeHTML(q.explanation)}</p>${q.limit&&wordCount(state.answers[q.id])>q.limit?'<p class="your-wrong">This answer exceeds the three-word limit.</p>':''}${q.evidence?`<p class="evidence-quote"><b>Paragraph ${q.paragraph}:</b> ${escapeHTML(q.evidence)}</p><button class="btn text" type="button" data-evidence="${q.id}">Read passage evidence →</button>`:''}</div></div><span class="status">${g.correct?'✓ Correct':g.unanswered?'— Unanswered':'✕ Incorrect'}</span></div></article>`;}).join('');
  $('review-list').querySelectorAll('[data-evidence]').forEach(b=>b.onclick=()=>{const q=DATA.questions[Number(b.dataset.evidence)-1];$('evidence-label').textContent='Question '+q.id+' · paragraph '+q.paragraph;$('evidence-title').textContent=DATA.sections[1].passage.title;$('evidence-text').innerHTML=passageHTML(q);$('evidence-dialog').showModal();$('evidence-text').querySelector('.evidence-mark').scrollIntoView({block:'center'});});
  $('print-reading').innerHTML=passageHTML();$('print-student').textContent=state.name?'Student: '+state.name:'';applyFilter();updateProgress();
}
function applyFilter(){const f=$('review-filter').value;let count=0;$('review-list').querySelectorAll('article').forEach(card=>{const visible=f==='all'||f==='incorrect'&&card.dataset.correct==='false'||f==='correct'&&card.dataset.correct==='true'||f==='section-'+card.dataset.section;card.hidden=!visible;if(visible)count++;});$('filter-count').textContent=`Showing ${count} of ${TOTAL} questions`;}
function formatTime(seconds){const s=Math.floor(seconds);return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');}
function reset(){state=freshState();$('reset-dialog').close();$('student-name').value='';$('review-filter').value='all';save();renderSections();updateProgress();showGuide();$('timer').textContent='00:00';announce('A fresh student test is ready.');}
function download(){const grades=gradeAll(state.answers),score=summarize(state.answers);const result={test:'Student Test · Perfect forms, reading & modals',student:state.name,completedAt:new Date().toISOString(),score,elapsedSeconds:Math.floor(state.elapsed),answers:DATA.questions.map((q,i)=>({question:q.id,section:DATA.sections[q.section].title,prompt:q.prompt,yourAnswer:state.answers[q.id]||'',correctAnswer:answerLabel(q,q.answer),correct:grades[i].correct,explanation:q.explanation,...(q.evidence?{paragraph:q.paragraph,evidence:q.evidence}:{})}))};const url=URL.createObjectURL(new Blob([JSON.stringify(result,null,2)],{type:'application/json'})),a=document.createElement('a');a.href=url;a.download='student-perfect-reading-modals-results.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);}
$('student-name').value=state.name;$('student-name').oninput=e=>{state.name=e.target.value;save();};
$('start-test').onclick=()=>state.submitted?showResults():setSection(state.section);
$('guide-button').onclick=()=>showGuide();
$('previous').onclick=()=>setSection(Math.max(0,state.section-1));$('next').onclick=()=>state.section===DATA.sections.length-1?requestSubmit():setSection(state.section+1);
$('cancel-submit').onclick=()=>$('submit-dialog').close();$('confirm-submit').onclick=submit;
$('reset-side').onclick=$('retry').onclick=()=>$('reset-dialog').showModal();$('cancel-reset').onclick=()=>$('reset-dialog').close();$('confirm-reset').onclick=reset;
$('close-evidence').onclick=()=>$('evidence-dialog').close();$('review-filter').onchange=applyFilter;$('download').onclick=download;$('print').onclick=()=>window.print();
renderSections();updateProgress();if(state.submitted)showResults();else if(state.started)setSection(state.section,false);else showGuide(false);save();$('timer').textContent=formatTime(state.elapsed);
setInterval(()=>{const now=Date.now();if(state.started&&!state.submitted&&!document.hidden&&view==='work')state.elapsed+=(now-lastTick)/1000;lastTick=now;$('timer').textContent=formatTime(state.elapsed);},1000);
setInterval(save,10000);document.addEventListener('visibilitychange',()=>{lastTick=Date.now();save();});window.addEventListener('pagehide',save);
'''

data = json.dumps(dict(sections=sections, questions=questions), ensure_ascii=False)
output = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
          '<meta name="theme-color" content="#244d40"><title>Student Test · Perfect Forms, Reading &amp; Modals</title>\n<style>'
          +css+extra_css+'</style></head><body>'+body+'\n<script id="test-core">\nconst DATA='+data+';\n'+core+'</script>\n<script id="test-ui">'
          +ui+'</script></body></html>\n')
(ROOT/'tests-content/student-perfect-reading-modals-test.html').write_text(output)
print('Built student test:', len(questions), 'questions;', passage['wordCount'], 'reading words')
