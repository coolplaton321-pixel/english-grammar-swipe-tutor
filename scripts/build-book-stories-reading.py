"""Build a C1 reading test: historical cases used in Greene, with original commentary.

Only the three law titles and one four-word maxim quote Greene (23 words total).
Historical context is checked against the sources linked in the finished test.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
passages, questions = [], []


def passage(title, subtitle, paragraphs, headings=None):
    passages.append(dict(title=title, subtitle=subtitle, paragraphs=paragraphs,
                         headings=headings or [], groups=[]))


def group(title, instruction):
    passages[-1]['groups'].append(dict(title=title, instruction=instruction, ids=[]))


def q(kind, prompt, answer, paragraph, evidence, explanation, options=None, limit=None, accepted=None):
    item = dict(id=len(questions)+1, section=len(passages)-1, kind=kind, prompt=prompt,
                answer=answer, accepted=accepted or [answer], paragraph=paragraph,
                evidence=evidence, explanation=explanation)
    if options:
        item['options'] = options
    if limit:
        item['limit'] = limit
    questions.append(item)
    passages[-1]['groups'][-1]['ids'].append(item['id'])


TF = [dict(value=v, label=v) for v in ['TRUE', 'FALSE', 'NOT GIVEN']]
LETTERS = [dict(value=v, label=f'Paragraph {v}') for v in 'ABCDEF']
TF_INSTRUCTIONS = 'Do the statements agree with the passage? TRUE = agrees; FALSE = contradicts; NOT GIVEN = the passage does not say. Use only information in the text.'
GAP_INSTRUCTIONS = 'Complete each sentence. Choose NO MORE THAN TWO WORDS from the passage for each answer.'


def mc(prompt, answer, paragraph, evidence, explanation, options):
    q('choice', prompt, answer, paragraph, evidence, explanation,
      [dict(value=chr(65+i), label=f'{chr(65+i)} · {value}') for i, value in enumerate(options)])


passage('Fouquet: the danger of a brilliant evening',
        'Law 1 · Nicolas Fouquet, Louis XIV and the interpretation of a downfall.', [
('A', 'Robert Greene opens his discussion of Law 1, “Never outshine the master”, with the downfall of Nicolas Fouquet. In seventeenth-century France, Fouquet was superintendent of finances under Louis XIV. His position required access to the monarch, but access was not the same as security. A minister could possess wealth, cultivated taste and influential connections while remaining dependent on royal favour. The case therefore raises a problem of interpretation: qualities intended to advertise a servant’s usefulness may also suggest that he possesses an independent centre of power. An impressive performance can communicate more than its author intends.'),
('B', 'On 17 August 1661, Fouquet received the king at Vaux-le-Vicomte. The entertainment included a sumptuous feast, a performance by Molière and fireworks. The estate itself supplied an equally conspicuous display of resources. In the familiar reading of this episode, hospitality becomes a hazardous form of comparison: the guest is honoured, yet the host appears capable of commanding extraordinary magnificence. The crucial distinction is between intention and reception. An offering designed as a compliment may be interpreted as a challenge when the recipient is particularly sensitive to the distribution of prestige. The occasion makes that tension unusually visible.'),
('C', 'Fouquet was arrested at Nantes on 5 September 1661 by d’Artagnan. The proceedings that followed were concerned with financial wrongdoing and the exercise of political authority, rather than the quality of an evening’s entertainment. His trial lasted three years. Although the judges voted for banishment, Louis XIV imposed life imprisonment instead. These details complicate an account in which the minister merely loses a competition in elegance. The eventual punishment depended on institutions and on a sovereign able to override the judges’ chosen penalty. Personal vulnerability was embedded in a wider imbalance of power, not confined to the etiquette of a reception.'),
('D', 'There is also a chronological difficulty with treating the fête as the decisive cause of the arrest. The château’s historical account states that Louis had already resolved to move against Fouquet before the celebration. Colbert’s campaign against the minister and the king’s determination to govern without a chief minister belong to this earlier political context. The sequence of two events, however dramatic, does not by itself establish that the first produced the second. The fête can remain an illuminating symbol of Fouquet’s exposure without being the single event that created it. A memorable turning point is not necessarily an adequate causal explanation.'),
('E', 'What, then, can a reader reasonably take from the story? One useful interpretation concerns audience awareness: a display acquires meaning through the interests of the person judging it. Yet a stronger conclusion, that conspicuous excellence invariably brings punishment, would outrun the evidence. To establish such a rule, one would need comparison cases in which equally brilliant ministers were rewarded, tolerated or dismissed under different circumstances. Selecting only a spectacular failure makes the proposed principle difficult to test. The vividness of an example can make an explanation feel persuasive while leaving its reliability as a general prediction unresolved.'),
('F', 'The distinction matters when historical narratives are transferred to ordinary professional life. A royal court offered limited protection against arbitrary punishment; a workplace may distribute authority through contracts, procedures and competing responsibilities. The analogy is therefore informative only after its limits have been recognised. A cautious reader might ask whose interests are threatened by a particular display, what alternative explanations exist and which safeguards constrain the decision-maker. Those questions preserve the episode’s practical value without turning every capable colleague into a potential victim. Historical examples become more useful when readers examine the mechanism being proposed, rather than merely remember the dramatic ending.')
], [
('i', 'The constitutional protection enjoyed by every minister'),
('ii', 'A display with two possible meanings'),
('iii', 'The limits of transferring the lesson'),
('iv', 'Introducing a dependent position'),
('v', 'A chronology that challenges a simple cause'),
('vi', 'A punishment shaped by unequal authority'),
('vii', 'Why one example cannot establish a universal rule'),
('viii', 'The financial benefits of hosting royal visitors')
])
group('Matching headings', 'Choose the correct heading, i–viii, for paragraphs A–F. Use each heading once. Two headings are extra.')
for letter, answer, evidence, explanation in [
('A', 'iv', 'His position required access to the monarch, but access was not the same as security.', 'Paragraph A introduces Fouquet’s apparent influence and underlying dependence on the king.'),
('B', 'ii', 'An offering designed as a compliment may be interpreted as a challenge', 'The central contrast is between hospitality as intended praise and as a perceived rival display.'),
('C', 'vi', 'The eventual punishment depended on institutions and on a sovereign able to override the judges’ chosen penalty.', 'The paragraph explains how the king’s authority shaped the outcome of the legal proceedings.'),
('D', 'v', 'Louis had already resolved to move against Fouquet before the celebration.', 'The prior decision undermines the claim that the celebration alone caused the arrest.'),
('E', 'vii', 'Selecting only a spectacular failure makes the proposed principle difficult to test.', 'The paragraph questions whether a single striking failure establishes a general law.'),
('F', 'iii', 'The analogy is therefore informative only after its limits have been recognised.', 'The final paragraph considers the limits of applying a royal-court story to modern workplaces.')
]:
    q('heading', f'Paragraph {letter}', answer, letter, evidence, explanation,
      [dict(value=n, label=n) for n, _ in passages[-1]['headings']])

group('True / False / Not Given', TF_INSTRUCTIONS)
q('tfng', 'Fouquet’s proximity to the king guaranteed the stability of his position.', 'FALSE', 'A',
  'His position required access to the monarch, but access was not the same as security.',
  'Access and security are explicitly distinguished; proximity did not guarantee a secure position.', TF)
q('tfng', 'The penalty imposed by Louis XIV was more severe than the judges’ preferred sentence.', 'TRUE', 'C',
  'Although the judges voted for banishment, Louis XIV imposed life imprisonment instead.',
  'The king replaced banishment with life imprisonment, increasing the severity of the sentence.', TF)
q('tfng', 'Colbert attended the entire performance by Molière at Vaux-le-Vicomte.', 'NOT GIVEN', 'B',
  'The entertainment included a sumptuous feast, a performance by Molière and fireworks.',
  'The entertainments are listed, but the passage does not describe Colbert’s attendance or movements.', TF)
q('tfng', 'According to the historical account cited, the decision against Fouquet preceded the fête.', 'TRUE', 'D',
  'Louis had already resolved to move against Fouquet before the celebration.',
  'The text places the king’s decision before the event, rather than presenting it as a new response to the fête.', TF)

group('Sentence completion', GAP_INSTRUCTIONS)
q('completion', 'The judges originally chose ______ as Fouquet’s punishment.', 'banishment', 'C',
  'Although the judges voted for banishment, Louis XIV imposed life imprisonment instead.',
  'Banishment was the judges’ choice; imprisonment was the king’s replacement penalty.', limit=2)
q('completion', 'The writer says that ______ are needed to test the proposed rule beyond this single failure.', 'comparison cases', 'E',
  'To establish such a rule, one would need comparison cases',
  'The writer calls for comparison cases showing different outcomes under different circumstances.', limit=2)
q('completion', 'Before transferring the lesson, readers should consider which ______ limit the decision-maker’s power.', 'safeguards', 'F',
  'which safeguards constrain the decision-maker.',
  'Safeguards are the protections that may constrain authority in the new setting.', limit=2)


passage('Michelangelo: an alteration that never happened',
        'Law 9 · David, Piero Soderini and the difference between evidence and appearance.', [
('A', 'Law 9 of The 48 Laws of Power is entitled “Win through your actions, never through an argument”. One of its examples concerns Michelangelo and the Florentine official Piero Soderini. The episode is also told by Giorgio Vasari in his Lives of the Artists. It should be read as an attributed anecdote, rather than as a modern experimental record. Its interest lies in the competing judgements it invites: admiration for an artist who protects his work, amusement at a confident critic and unease about persuasion that succeeds without correcting the critic’s understanding.'),
('B', 'In Vasari’s account, Soderini inspects Michelangelo’s David and declares that the nose is too thick. The sculptor notices that the official is standing below the statue, where his viewing position prevents a proper assessment. This spatial detail is essential. The disagreement is not initially evidence that the sculpture is defective; it may instead arise from the conditions under which it is being observed. A straightforward response would have been to invite Soderini to inspect the work from a more suitable position. The anecdote, however, turns on Michelangelo’s decision to avoid an explicit correction of the official’s judgement.'),
('C', 'Michelangelo climbs onto the staging with a chisel and a small quantity of marble dust. He makes light movements with the tool and allows the dust to fall, creating the appearance that he is removing material. In fact, he leaves the nose unchanged. When invited to look again, Soderini approves the result. What has altered is the official’s belief about the sculpture, not the sculpture itself. The falling particles function as a visual cue: because the observer expects chiselling to produce a change, the visible by-product persuades him that an improvement has taken place. The performance supplies an apparent confirmation of his earlier criticism.'),
('D', 'Greene’s concise maxim is “Demonstrate, do not explicate.” The anecdote nevertheless exposes an ambiguity in the word demonstrate. An action may reveal a genuine difference, as when a working model establishes that a design functions. Alternatively, it may merely encourage an audience to infer a difference that does not exist. Michelangelo’s performance belongs to the second category. He secures approval while preserving the work, and Soderini need not acknowledge that his first assessment was mistaken. From the artist’s perspective, this is an economical resolution: neither the sculpture nor the relationship has to bear the cost of a direct confrontation.'),
('E', 'From the perspective of reliable judgement, the outcome is less satisfactory. Soderini acquires confidence without acquiring a better method of observation. If the same difficulty arose again, nothing in the encounter would necessarily help him identify it. Nor does the anecdote establish how he would have reacted to a polite explanation; that alternative remains untested. It would therefore be excessive to conclude that argument inevitably fails or that every successful demonstration is trustworthy. The episode separates immediate compliance from lasting understanding. A technique can settle a disagreement while leaving the underlying error fully intact, which is a significant limitation if learning is the objective.'),
('F', 'The account also depends on an asymmetry between audience and reader. Soderini sees the falling dust but does not know that the marble has been left untouched; the reader is given precisely that information. This privileged knowledge makes the official’s approval appear comic and the sculptor’s manoeuvre ingenious. Remove it, and the same sequence might look like an ordinary revision following useful feedback. The story’s persuasive force consequently rests partly on how it is narrated. A critical reader can appreciate the artist’s resourcefulness while asking whether a tactic that conceals the truth deserves the same approval as a demonstration that makes the truth easier to verify.')
])
group('Multiple choice', 'Choose ONE answer, A, B, C or D, for each question.')
mc('Why does the writer identify Vasari as a source?', 'B', 'A',
   'It should be read as an attributed anecdote, rather than as a modern experimental record.',
   'The attribution clarifies the status of the story and limits the certainty readers should assign to it.',
   ['To prove that every detail has been experimentally verified', 'To clarify the kind of evidence the story provides', 'To suggest that Vasari personally carved David', 'To establish that Soderini wrote the account'])
mc('What is the significance of Soderini’s viewing position?', 'D', 'B',
   'it may instead arise from the conditions under which it is being observed.',
   'The apparent defect may result from how the statue is viewed, rather than from the statue’s shape.',
   ['It proves that the sculptor deliberately enlarged the nose', 'It shows why marble dust could not be seen', 'It prevents him from hearing an explanation', 'It offers an alternative explanation for his criticism'])
mc('How does the marble dust influence Soderini?', 'A', 'C',
   'the visible by-product persuades him that an improvement has taken place.',
   'The dust is treated as evidence of an alteration even though no alteration occurs.',
   ['It appears to confirm that material has been removed', 'It enables him to compare two different sculptures', 'It reveals that the nose has remained unchanged', 'It draws his attention to the sculptor’s written instructions'])
mc('Which distinction is central to paragraph D?', 'C', 'D',
   'An action may reveal a genuine difference',
   'The paragraph contrasts a demonstration that reveals a real difference with one that creates a false inference.',
   ['Public criticism versus private criticism', 'A costly revision versus an inexpensive revision', 'Revealing a real change versus suggesting an imaginary one', 'Artistic achievement versus commercial success'])

group('Matching information', 'Which paragraph, A–F, contains the following information? You may use a letter more than once.')
q('information', 'A practical alternative to pretending that the statue needs alteration.', 'B', 'B',
  'invite Soderini to inspect the work from a more suitable position.',
  'The writer proposes changing the viewing position as an alternative response to the criticism.', LETTERS)
q('information', 'An explanation of how the reader’s knowledge differs from the official’s.', 'F', 'F',
  'the reader is given precisely that information.',
  'Paragraph F contrasts the reader’s awareness of the unchanged marble with Soderini’s limited information.', LETTERS)
q('information', 'A warning that resolving a dispute may fail to improve someone’s understanding.', 'E', 'E',
  'A technique can settle a disagreement while leaving the underlying error fully intact',
  'Paragraph E separates agreement in the moment from a lasting improvement in judgement.', LETTERS)
q('information', 'A description of how the artist simulated the removal of material.', 'C', 'C',
  'He makes light movements with the tool and allows the dust to fall',
  'These movements and falling dust create the appearance of chiselling without changing the nose.', LETTERS)

group('Note completion', GAP_INSTRUCTIONS.replace('each sentence', 'the notes'))
q('completion', 'Soderini considers the statue’s ______ too thick.', 'nose', 'B',
  'declares that the nose is too thick.',
  'The nose is the part of the sculpture criticised by the official.', limit=2)
q('completion', 'The sculptor carries a chisel and some ______ onto the staging.', 'marble dust', 'C',
  'Michelangelo climbs onto the staging with a chisel and a small quantity of marble dust.',
  'Marble dust supplies the visible particles used in the simulated alteration.', limit=2)
q('completion', 'The apparent revision allows the artist to avoid a ______.', 'direct confrontation', 'D',
  'the cost of a direct confrontation.',
  'The performance protects the relationship from a direct challenge to Soderini’s judgement.', limit=2)
q('completion', 'The writer contrasts lasting understanding with ______.', 'immediate compliance', 'E',
  'The episode separates immediate compliance from lasting understanding.',
  'Immediate compliance describes agreement now, without necessarily understanding why.', limit=2)
q('completion', 'The humour depends on the reader possessing ______ about the unchanged marble.', 'privileged knowledge', 'F',
  'This privileged knowledge makes the official’s approval appear comic',
  'The reader knows that no marble was removed, while Soderini does not.', limit=2)


passage('Bismarck: victory and the discipline of stopping',
        'Law 29 · German unification, restraint after victory and the limits of hindsight.', [
('A', 'In Law 29, “Plan all the way to the end”, Greene uses Otto von Bismarck’s role in German unification to illustrate purposeful strategy. The principle directs attention beyond the next success to the settlement that success is meant to produce. A victory has limited strategic value if it generates consequences that undermine the original objective. Bismarck’s career offers a particularly demanding case because military operations, diplomatic arrangements and domestic authority were closely connected. The relevant question is not simply whether he could defeat an opponent, but what political order would remain once the fighting had stopped.'),
('B', 'The nineteenth-century German lands were divided among states with different rulers and interests, while Prussia and Austria competed for predominance. The wars associated with unification involved Denmark in 1864, Austria in 1866 and France in 1870–71. This sequence can look, in retrospect, like a set of predetermined steps. Yet a list of successful outcomes does not disclose how much uncertainty surrounded each decision when it was taken. Rivals could resist, allies could withdraw and military expectations could prove mistaken. To describe a sequence is therefore not automatically to establish that its eventual result was fully specified at the beginning.'),
('C', 'The settlement with Austria in 1866 provides a more concrete example of limits serving a political purpose. After Prussia’s decisive victory at Königgrätz, the peace imposed no territorial losses on the Habsburg Empire itself. Prussia nevertheless made annexations in northern Germany, and the North German Confederation subsequently established its leadership over much of the region. The distinction is crucial: restraint towards Austria did not mean abandoning expansion altogether. It meant distinguishing between gains that advanced Prussian leadership and demands that might make a defeated great power more difficult to deal with afterwards. A settlement could consolidate influence without extracting every concession that military superiority seemed to permit.'),
('D', 'In January 1871, during the war with France, the German Empire was proclaimed at Versailles under Prussian leadership. That outcome gives the earlier events a powerful narrative destination. It also creates a temptation to treat every preceding action as evidence of an unchanging master plan. A reader should resist that shortcut. An eventual achievement may reflect both sustained purpose and adaptation to opportunities that could not be guaranteed. The distinction does not diminish the importance of strategy; it changes what strategic competence means. Competence may consist in preserving a broad objective while revising the route, rather than in predicting every development with exceptional precision.'),
('E', 'Contemporary reactions help restore some of the uncertainty that later accounts can suppress. The British ambassador Lord Augustus Loftus initially regarded Bismarck’s course as dangerously risky, but later acknowledged Prussia’s apparent capacity to lead German unification. His changing assessment is useful precisely because it does not begin with knowledge of the final outcome. Hindsight can make success seem inevitable and an opponent’s doubts seem foolish. A fair evaluation instead asks what evidence was available at the time, which alternatives were plausible and how severe the cost of failure might have been. Judgement about a decision and knowledge of its eventual result are related, but they are not interchangeable.'),
('F', 'The practical value of this case lies in defining a stopping condition before enthusiasm for success becomes an objective of its own. In a negotiation, for instance, securing a workable agreement may matter more than obtaining one additional concession at the expense of future cooperation. This is an analogy, not a claim that ordinary negotiations reproduce nineteenth-century diplomacy. Nor does an effective strategy settle the moral question of whether the means used were justified. A sound reading keeps separate the desired outcome, the uncertainty surrounding the route and the human costs incurred along it. The ability to stop is most meaningful when the purpose of continuing has been examined.')
])
group('True / False / Not Given', TF_INSTRUCTIONS)
q('tfng', 'The writer treats the sequence of victories as sufficient proof of a fully predetermined plan.', 'FALSE', 'B',
  'To describe a sequence is therefore not automatically to establish that its eventual result was fully specified at the beginning.',
  'The passage explicitly rejects the inference from a successful sequence to a fully specified original plan.', TF)
q('tfng', 'Prussia’s restraint towards the Habsburg Empire meant that it acquired no territory anywhere in 1866.', 'FALSE', 'C',
  'Prussia nevertheless made annexations in northern Germany',
  'There were annexations in northern Germany despite the absence of territorial losses for the Habsburg Empire itself.', TF)
q('tfng', 'The German Empire was proclaimed after the fighting with France had already ended.', 'FALSE', 'D',
  'In January 1871, during the war with France, the German Empire was proclaimed',
  'The proclamation took place during the war, not after the fighting had ended.', TF)
q('tfng', 'Loftus revised his judgement of Bismarck’s policy.', 'TRUE', 'E',
  'initially regarded Bismarck’s course as dangerously risky, but later acknowledged Prussia’s apparent capacity to lead German unification.',
  'The contrast between initially and later shows a change in the ambassador’s assessment.', TF)
q('tfng', 'Loftus discussed his revised assessment with Bismarck on the day of the proclamation.', 'NOT GIVEN', 'E',
  'His changing assessment is useful precisely because it does not begin with knowledge of the final outcome.',
  'The passage discusses a change of assessment but gives no such conversation or date.', TF)

group('Sentence completion', GAP_INSTRUCTIONS)
q('completion', 'Austria and Prussia competed for ______ among the German states.', 'predominance', 'B',
  'Prussia and Austria competed for predominance.',
  'Predominance names the leading position sought by the competing powers.', limit=2)
q('completion', 'Prussia won a decisive victory at ______ before the settlement discussed in paragraph C.', 'Königgrätz', 'C',
  'After Prussia’s decisive victory at Königgrätz',
  'Königgrätz is the battle named in the passage. Common unaccented spellings are also accepted.',
  limit=2, accepted=['Königgrätz', 'Koniggratz', 'Koeniggraetz'])
q('completion', 'The writer warns that ______ can make a successful outcome appear unavoidable.', 'Hindsight', 'E',
  'Hindsight can make success seem inevitable',
  'Hindsight means interpreting earlier events with knowledge of how they eventually turned out.', limit=2)
q('completion', 'Paragraph F recommends establishing a ______ before the pursuit of success becomes self-sustaining.', 'stopping condition', 'F',
  'defining a stopping condition before enthusiasm for success becomes an objective of its own.',
  'A stopping condition identifies when the purpose of continuing has been achieved or should be reconsidered.', limit=2)

group('Multiple choice', 'Choose ONE answer, A, B, C or D, for each question.')
mc('What does paragraph A suggest about military victory?', 'C', 'A',
   'A victory has limited strategic value if it generates consequences that undermine the original objective.',
   'Victory must be evaluated by the political conditions it creates in relation to the original purpose.',
   ['It always produces a durable political settlement', 'It is irrelevant to diplomatic negotiations', 'Its value depends partly on the situation it leaves behind', 'It removes the need to consider domestic authority'])
mc('How does the writer interpret the settlement with Austria?', 'A', 'C',
   'It meant distinguishing between gains that advanced Prussian leadership and demands that might make a defeated great power more difficult to deal with afterwards.',
   'Selective restraint is presented as compatible with advancing Prussia’s broader position.',
   ['As selective restraint compatible with wider expansion', 'As an admission that Prussia had lost the decisive battle', 'As a refusal to acquire territory in any region', 'As proof that all future opposition had disappeared'])
mc('According to paragraph D, strategic competence may involve', 'D', 'D',
   'preserving a broad objective while revising the route',
   'The paragraph allows for a consistent objective pursued through an adaptable route.',
   ['abandoning the objective whenever opportunities change', 'making every detail of the future predictable', 'treating adaptation as evidence of complete failure', 'maintaining an objective while adjusting the means'])
mc('Why is Loftus’s changing assessment valuable to the writer?', 'B', 'E',
   'it does not begin with knowledge of the final outcome.',
   'A contemporary observer helps reveal uncertainty that hindsight can conceal.',
   ['It proves that military failure was impossible', 'It helps recover the uncertainty experienced at the time', 'It identifies the exact day on which every plan was completed', 'It shows that British diplomats controlled Prussian policy'])
mc('Which statement best captures the writer’s final position?', 'C', 'F',
   'Nor does an effective strategy settle the moral question of whether the means used were justified.',
   'The writer separates strategic effectiveness from moral justification and calls for attention to costs.',
   ['Successful outcomes automatically justify their human costs', 'Ordinary negotiations are identical to nineteenth-century wars', 'Strategic success and moral justification require separate judgements', 'Continuing to seek concessions is always better than stopping'])

assert len(questions) == 40
for p in passages:
    p['wordCount'] = len(re.findall(r"\b\w+(?:['’-]\w+)*\b", ' '.join(t for _, t in p['paragraphs'])))
    for g in p['groups']:
        g['range'] = f"{g['ids'][0]}–{g['ids'][-1]}"
for item in questions:
    paragraph_text = dict(passages[item['section']]['paragraphs'])[item['paragraph']]
    assert item['evidence'] in paragraph_text, item['id']
    if item['kind'] == 'completion':
        assert item['answer'].lower() in paragraph_text.lower(), item['id']

data = dict(passages=passages, questions=questions)
template = (ROOT/'tests-content/ielts-reading-b2-test.html').read_text()
pattern = r'const DATA=.*?;\nconst TOTAL='
assert len(re.findall(pattern, template)) == 1
template = re.sub(pattern, lambda _: 'const DATA='+json.dumps(data, ensure_ascii=False)+';\nconst TOTAL=', template)
replacements = {
    '<title>Reading Practice · B2 IELTS-style Test</title>': '<title>The 48 Laws of Power · Book Stories · C1 Reading Test</title>',
    'B2 · IELTS-STYLE': 'C1 · IELTS-STYLE',
    'English Tutor Swipe · reading test</div>': 'English Tutor Swipe · reading test 3</div>',
    '<h1>Read closely.<br>Find the evidence.</h1>': '<h1>Power in<br>perspective.</h1>',
    'Three original passages at roughly B2 level, with accessible language and IELTS-style tasks.': 'Three historical stories used in The 48 Laws of Power, retold with C1-level analysis and IELTS-style tasks.',
    'B2 · upper intermediate': 'C1 · advanced',
    "const KEY='ielts-reading-b2-original-v1'": "const KEY='ielts-reading-48-laws-stories-c1-v1'",
    'Reading Practice · B2</h1>': 'The 48 Laws of Power · Book Stories · C1</h1>',
    "'READING PRACTICE · B2 IELTS-STYLE'": "'THE 48 LAWS OF POWER · BOOK STORIES · C1'",
    "a.download='ielts-reading-b2-results.txt'": "a.download='48-laws-stories-c1-results.txt'",
}
for before, after in replacements.items():
    assert before in template, before
    template = template.replace(before, after)
source_note = ('Independent IELTS-style practice at roughly C1 level; this is a practice score, not an IELTS band. '
               'The historical cases are used in Robert Greene’s <i>The 48 Laws of Power</i> (Laws 1, 9 and 29). '
               'These passages are original retellings and critical commentary, not extracts from the book. '
               'The quoted law titles and short maxim are Greene’s wording, checked against the '
               '<a href="https://penguinrandomhouselibrary.com/book/?isbn=9780140280197" target="_blank" rel="noopener">publisher’s overview</a>. '
               'Historical context: <a href="https://vaux-le-vicomte.com/en/the-estate/famous-figures/" target="_blank" rel="noopener">Vaux-le-Vicomte</a>; '
               '<a href="https://www.justice.gouv.fr/actualites/actualite/proces-nicolas-fouquet" target="_blank" rel="noopener">France’s Ministry of Justice</a>; '
               '<a href="https://www.gutenberg.org/files/32362/32362-h/32362-h.htm" target="_blank" rel="noopener">Vasari’s account of Michelangelo</a> (public-domain translation); '
               '<a href="https://germanhistorydocs.org/en/forging-an-empire-bismarckian-germany-1866-1890/bismarcks-diplomatic-and-military-gamble-through-british-eyes-february-august-1866" target="_blank" rel="noopener">Loftus’s diplomatic accounts</a>; '
               '<a href="https://www.dhm.de/lemo/kapitel/kaiserreich/reich/reichsgruendung" target="_blank" rel="noopener">German Historical Museum</a>. '
               'Answer from the passages; no prior knowledge of the book is needed.')
template, changes = re.subn(r'<p class="source-note">.*?</p>', lambda _: '<p class="source-note">'+source_note+'</p>', template)
assert changes == 1
target = ROOT/'tests-content/48-laws-stories-c1-test.html'
target.write_text(template)
print('Built book-stories C1 reading:', [p['wordCount'] for p in passages], 'words;', len(questions), 'questions')
