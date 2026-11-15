"""Build an original B2 reading test using the existing offline reading-test UI."""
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


def q(kind, prompt, answer, paragraph, evidence, explanation, options=None, accepted=None, limit=None):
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


passage('Being noticed, being trusted',
        'Reputation and attention: an original case inspired by Laws 5 and 6.', [
('A', "In The 48 Laws of Power, Robert Greene presents reputation and attention as sources of influence. The two ideas raise a useful question: does being widely noticed also mean being trusted? Attention makes people aware of someone, while reputation shapes what they expect from that person. The following fictional case explores this difference through Nora, a designer opening a small studio. She needed potential customers to discover her work, but she also needed them to feel comfortable paying for a service they could not judge fully in advance."),
('B', "Nora's first approach focused on visibility. She posted a colourful design challenge online and invited people to share it. The post reached far more people than her earlier photographs of finished work. Her inbox filled with questions, but several enquiries concerned services she did not offer, such as printing hundreds of posters overnight. A week later, she had gained followers without gaining a single paying customer. The experience showed her that a larger audience was not necessarily an audience that understood what her studio could provide."),
('C', "She then changed how she introduced her services. Every proposal included a proof sheet showing sample colours and lettering, together with a clear schedule and price. Customers could see what they were approving before production began. Nora also created a checklist for checking names, dates and contact details. Each Friday, she reviewed any errors and adjusted her process. These routines attracted less public attention than the online challenge, but they helped customers understand the service. People began recommending the studio because it delivered what they had agreed to buy."),
('D', "That reputation faced a test when a supplier delivered paper late for a restaurant's new menus. Nora contacted the owner before the agreed collection date and explained what had happened. She offered replacement paper immediately or the original paper two days later. The owner chose the replacement, and the menus arrived on time. Nora did not describe the problem as the customer's responsibility, nor did she pretend that nothing had gone wrong. By explaining the choices clearly, she gave the owner a way to make a decision rather than simply wait."),
('E', "At a local business fair, another designer attracted a crowd with a large screen and a prize draw. Nora had a smaller stand, so she decided to answer visitors' questions about preparing designs for print. She showed examples of common errors and explained how to avoid them. Fewer people stopped at her table, but several returned later with actual projects. This did not prove that large displays were useless. It suggested that the quality of a conversation could matter more to her business than the number of people who briefly noticed her."),
('F', "As the studio grew, Nora became more careful about promises. Before confirming a deadline, she checked her existing bookings and the availability of materials. Sometimes she refused a job that she could not complete reliably. A colleague thought this meant losing valuable opportunities, but Nora believed repeated failures would cost more than one rejected order. Her approach combined visibility with evidence of dependable work. In this case, attention helped potential customers find the studio, while the experience of working with it gave them a reason to return.")
], [
('i', 'A public display that failed to attract anyone'),
('ii', 'Useful advice instead of a large audience'),
('iii', 'A problem handled through clear choices'),
('iv', 'The difference between visibility and confidence'),
('v', 'Routines that give customers confidence'),
('vi', 'Attention without suitable customers'),
('vii', 'Promises that match the available capacity'),
('viii', 'A plan to stop offering printed designs')
])
group('Matching headings', 'Choose the correct heading, i–viii, for paragraphs A–F. Use each heading once. Two headings are extra.')
for letter, answer, evidence, explanation in [
('A', 'iv', 'Attention makes people aware of someone, while reputation shapes what they expect from that person.', 'The paragraph introduces the difference between attracting attention and earning confidence.'),
('B', 'vi', 'A week later, she had gained followers without gaining a single paying customer.', 'The post attracted people, but it did not produce customers who understood the services.'),
('C', 'v', 'These routines attracted less public attention than the online challenge, but they helped customers understand the service.', 'The proof sheet, checklist and regular reviews made the service clear and dependable.'),
('D', 'iii', 'She offered replacement paper immediately or the original paper two days later.', 'The paragraph focuses on explaining a difficulty and giving the customer practical choices.'),
('E', 'ii', 'It suggested that the quality of a conversation could matter more to her business than the number of people who briefly noticed her.', 'Nora attracted fewer visitors, but useful discussions led to actual projects.'),
('F', 'vii', 'Before confirming a deadline, she checked her existing bookings and the availability of materials.', 'Nora limited her promises to work that her studio could realistically complete.')
]:
    q('heading', f'Paragraph {letter}', answer, letter, evidence, explanation,
      [dict(value=n, label=n) for n, _ in passages[-1]['headings']])

group('True / False / Not Given', TF_INSTRUCTIONS)
q('tfng', 'The passage presents attention and reputation as having exactly the same function.', 'FALSE', 'A',
  'Attention makes people aware of someone, while reputation shapes what they expect from that person.',
  'The passage explicitly distinguishes the functions of attention and reputation.', TF)
q('tfng', 'Some people asked Nora about work that her studio did not provide.', 'TRUE', 'B',
  'Her inbox filled with questions, but several enquiries concerned services she did not offer, such as printing hundreds of posters overnight.',
  'Some enquiries were about services outside the studio’s offer.', TF)
q('tfng', 'Nora needed less than ten minutes to create her checklist.', 'NOT GIVEN', 'C',
  'Nora also created a checklist for checking names, dates and contact details.',
  'The purpose of the checklist is described, but the time needed to create it is not stated.', TF)
q('tfng', 'The restaurant owner could choose how to deal with the paper delay.', 'TRUE', 'D',
  'She offered replacement paper immediately or the original paper two days later.',
  'Nora offered two alternatives, and the owner selected the replacement.', TF)

group('Sentence completion', GAP_INSTRUCTIONS)
q('completion', 'Customers saw sample colours and lettering on a ______.', 'proof sheet', 'C',
  'Every proposal included a proof sheet showing sample colours and lettering, together with a clear schedule and price.',
  'Proof sheet names the document that showed the samples.', limit=2)
q('completion', 'The restaurant owner selected ______ instead of waiting for the original material.', 'replacement paper', 'D',
  'The owner chose the replacement, and the menus arrived on time.',
  'The replacement offered in the preceding sentence was replacement paper.', limit=2)
q('completion', 'Nora checked bookings and materials before confirming a ______.', 'deadline', 'F',
  'Before confirming a deadline, she checked her existing bookings and the availability of materials.',
  'She checked whether the promised deadline was realistic.', limit=2)


passage('The right moment for a proposal',
        'Actions and timing: an original case inspired by Laws 9 and 35.', [
('A', "Two themes in Greene's book are the influence of practical action and the importance of timing. A fictional arts college provides a useful setting for examining them. Its photography rooms often received two bookings for the same hour because staff used separate paper diaries. Leo, an administrator, suggested a shared digital calendar. His manager understood the problem but rejected an immediate change during a period of budget cuts. Leo could have repeated his argument at every meeting. Instead, he decided to prepare a small demonstration that colleagues could judge for themselves."),
('B', "He waited until the examination period had ended, when staff had fewer urgent duties. He then asked permission to test the calendar in one room rather than across the whole college. The trial would run for four weeks, and teachers could still telephone the office if they needed help. This limited the amount of unfamiliar work colleagues had to take on. Leo also asked two experienced room assistants to help plan the trial. Their knowledge of daily bookings helped him notice difficulties that the original proposal had ignored."),
('C', "Before the trial, staff counted booking conflicts during an earlier four-week period. During the trial, they recorded new conflicts in a shared log. Leo measured this practical problem instead of counting how often people opened the calendar. Conflicts decreased, but he was careful about what the result meant. Summer bookings were lighter than bookings during the teaching term, so the trial could not establish how the system would perform in the busiest month. His report included that limitation rather than presenting the figures as complete proof of success."),
('D', "The demonstration also produced criticism that improved the design. One assistant found the coloured booking blocks difficult to distinguish on an older screen. Another sometimes selected the wrong room because the room names appeared in small letters. Leo enlarged the labels and made sure that the calendar did not rely only on colour. He recorded these changes in the same log as the booking conflicts. Colleagues could therefore see that their comments led to changes, rather than disappearing into a report that nobody would read."),
('E', "When the annual planning meeting arrived, Leo brought a short report and invited an assistant to demonstrate the calendar. He included a cost estimate covering the subscription, staff training and technical support. The subscription had been free during the trial, but it would become a regular expense if the college continued. Showing this cost reduced the risk of an unpleasant surprise later. The manager asked several questions about busy periods and staff cover. This time, the discussion concerned the conditions for using the calendar rather than whether a digital system was worth discussing at all."),
('F', "The college approved an extension to two more rooms and scheduled a review after six weeks. If serious problems appeared, staff could return to the paper diaries while they investigated. Leo had not removed every doubt or persuaded every colleague to prefer the calendar. He had created a situation in which people could compare an idea with visible results. The case suggests that timing involves preparation as well as waiting. A demonstration can make an argument clearer, particularly when it includes its limits and gives other people a meaningful role in the next decision.")
])
group('Multiple choice', 'Choose ONE answer, A, B, C or D, for each question.')
mc('What problem did Leo want to address?', 'C', 'A',
   'Its photography rooms often received two bookings for the same hour because staff used separate paper diaries.',
   'The proposal aimed to prevent conflicting bookings for the same room and time.',
   ['Too few people attended photography classes', 'Staff could not afford new cameras', 'Separate records caused conflicting room bookings', 'The college had no rooms for teaching'])
mc('Why did Leo wait until the examination period had finished?', 'A', 'B',
   'He waited until the examination period had ended, when staff had fewer urgent duties.',
   'After examinations, colleagues had fewer urgent tasks and could give the trial more attention.',
   ['Staff had fewer urgent responsibilities then', 'The calendar could work only in summer', 'Students had asked him to stop using paper', 'The manager had promised a larger budget'])
mc('What did Leo use as the main measure of the trial?', 'D', 'C',
   'Leo measured this practical problem instead of counting how often people opened the calendar.',
   'The preceding sentences identify the practical problem as booking conflicts, recorded in a shared log.',
   ['The number of people who viewed the calendar', 'The price of replacing the computers', 'The number of photography courses offered', 'The number of booking conflicts'])
mc('Why did Leo avoid claiming that the trial proved complete success?', 'B', 'C',
   'Summer bookings were lighter than bookings during the teaching term, so the trial could not establish how the system would perform in the busiest month.',
   'The quiet trial period did not represent the college’s busiest conditions.',
   ['He had forgotten to collect any figures', 'The trial took place during a less busy period', 'The assistants refused to explain their opinions', 'The system had not reduced any conflicts'])

group('Matching information', 'Which paragraph contains the following information? Choose A–F. You may use a letter more than once.')
q('information', 'Changes to the display after staff found it difficult to read', 'D', 'D',
  'Leo enlarged the labels and made sure that the calendar did not rely only on colour.',
  'Paragraph D describes how feedback about the screen and labels led to design changes.', LETTERS)
q('information', 'A way of reversing the change if major difficulties developed', 'F', 'F',
  'If serious problems appeared, staff could return to the paper diaries while they investigated.',
  'Paragraph F explains the option of returning temporarily to the earlier system.', LETTERS)
q('information', 'A payment that would be necessary after the trial', 'E', 'E',
  'The subscription had been free during the trial, but it would become a regular expense if the college continued.',
  'Paragraph E identifies the subscription as an ongoing cost after free trial use.', LETTERS)
q('information', 'A decision to test the idea in a limited part of the organisation', 'B', 'B',
  'He then asked permission to test the calendar in one room rather than across the whole college.',
  'Paragraph B describes limiting the first trial to a single room.', LETTERS)

group('Note completion', 'Complete the project notes. Choose NO MORE THAN TWO WORDS from the passage for each answer.')
q('completion', 'Initial scale: the first trial covered ______.', 'one room', 'B',
  'He then asked permission to test the calendar in one room rather than across the whole college.',
  'The first trial covered one room, before a later extension.', accepted=['one room', '1 room'], limit=2)
q('completion', 'Record keeping: booking conflicts went into a ______.', 'shared log', 'C',
  'During the trial, they recorded new conflicts in a shared log.',
  'Shared log is the two-word phrase naming the record used.', limit=2)
q('completion', 'Display: the revised calendar no longer depended only on ______.', 'colour', 'D',
  'Leo enlarged the labels and made sure that the calendar did not rely only on colour.',
  'The new labels made colour less essential to distinguishing bookings.', accepted=['colour', 'color'], limit=2)
q('completion', 'Costs: Leo included the subscription, staff ______ and technical support.', 'training', 'E',
  'He included a cost estimate covering the subscription, staff training and technical support.',
  'Training completes staff training, one of the three costs listed.', limit=2)
q('completion', 'Next stage: a review would take place after ______.', 'six weeks', 'F',
  'The college approved an extension to two more rooms and scheduled a review after six weeks.',
  'The review of the extended trial was scheduled after six weeks.', accepted=['six weeks', '6 weeks'], limit=2)


passage('Why a new system met resistance',
        'People and gradual change: an original case inspired by Laws 43 and 45.', [
('A', "Greene connects influence with people's feelings and warns that changing too much at once can create resistance. These themes appear in a fictional museum trying to improve its volunteer timetable. The museum director, Bea, wanted a digital system because last-minute changes to the paper rota often went unnoticed. Her aim was to make shifts easier to organise and reduce unexpected gaps at the reception desk. She assumed that once volunteers saw a more efficient method, they would naturally accept it. The first attempt showed that the change involved more than choosing software."),
('B', "Bea announced that everyone would use the new system from the following Monday. Only eight of the twenty-seven volunteers came to the museum every day, so many missed the short demonstration. Some could not read the instructions comfortably on their phones. Others worried that their usual shifts would change without a conversation. Bea initially understood these reactions as a lack of interest in learning. Several volunteers, however, said they felt decisions about their work had been made without them. They wanted a reliable timetable, but also a voice in how it operated."),
('C', "The volunteer coordinator, Jon, suggested individual conversations before another announcement. He met each volunteer privately so that people could raise concerns without criticising the director in front of the group. Some problems concerned technology, but others concerned habits. Several volunteers checked the noticeboard when they arrived because it also carried news about museum events. The paper rota was therefore part of a familiar routine, not simply an old version of a digital list. Jon reported these different needs without treating every objection as a demand to keep everything unchanged."),
('D', "The museum restarted the project with two teams that agreed to test the system for three weeks. A printed copy remained on the noticeboard, and volunteers could ask Jon to enter changes on their behalf. The teams compared the printed and digital versions to see whether the information matched. This arrangement involved extra work, so Bea did not intend to maintain two separate records permanently. For the trial, however, it allowed people to check the new system while keeping access to a format they already understood."),
('E', "Training changed too. Instead of showing every function in one meeting, Jon introduced one task at a time, beginning with checking a shift. Volunteers used a practice account where mistakes could not alter the real timetable. People who understood a task could help a partner before moving on. The sessions also gave Bea a clearer view of which instructions needed rewriting. A volunteer who had opposed the first announcement later suggested a better way to display emergency contact details. Her involvement showed that criticism of the original process did not necessarily mean opposition to the project's purpose."),
('F', "After the trial, the museum continued with the digital system but kept a printed weekly summary for anyone who wanted it. Bea agreed to publish a monthly update explaining what had changed and why. She also accepted that consulting people would sometimes slow down a decision. In return, she received information that her first announcement had missed. The lesson of this case is not that every objection must determine the outcome. It is that a change becomes easier to sustain when people understand its purpose, can practise using it and have a reasonable way to question how it works.")
])
group('True / False / Not Given', TF_INSTRUCTIONS)
q('tfng', 'The museum hoped to reduce occasions when nobody was available for reception work.', 'TRUE', 'A',
  'Her aim was to make shifts easier to organise and reduce unexpected gaps at the reception desk.',
  'Unexpected gaps at reception mean periods when the planned cover was missing.', TF)
q('tfng', 'All twenty-seven volunteers attended the museum every day.', 'FALSE', 'B',
  'Only eight of the twenty-seven volunteers came to the museum every day, so many missed the short demonstration.',
  'Eight attended daily, which directly contradicts the claim that all twenty-seven did.', TF)
q('tfng', 'Most volunteers owned a laptop that they used at home.', 'NOT GIVEN', 'B',
  'Some could not read the instructions comfortably on their phones.',
  'Phone use is mentioned, but ownership or use of laptops at home is not described.', TF)
q('tfng', 'Jon spoke to volunteers separately to learn about their concerns.', 'TRUE', 'C',
  'He met each volunteer privately so that people could raise concerns without criticising the director in front of the group.',
  'Private individual conversations allowed volunteers to explain their concerns.', TF)
q('tfng', 'During the second trial, volunteers could see the timetable only through the digital system.', 'FALSE', 'D',
  'A printed copy remained on the noticeboard, and volunteers could ask Jon to enter changes on their behalf.',
  'A printed version remained available, so digital access was not the only option.', TF)

group('Sentence completion', GAP_INSTRUCTIONS)
q('completion', 'Volunteers used the ______ to check museum news as well as their shifts.', 'noticeboard', 'C',
  'Several volunteers checked the noticeboard when they arrived because it also carried news about museum events.',
  'The noticeboard served more than one purpose in the volunteers’ routine.', limit=2)
q('completion', 'The restarted project initially involved ______.', 'two teams', 'D',
  'The museum restarted the project with two teams that agreed to test the system for three weeks.',
  'Two teams took part in the restarted project.', accepted=['two teams', '2 teams'], limit=2)
q('completion', 'Volunteers learnt tasks safely by using a ______.', 'practice account', 'E',
  'Volunteers used a practice account where mistakes could not alter the real timetable.',
  'The practice account allowed learning without changing real shifts.', limit=2)
q('completion', 'Bea promised a monthly ______ about changes to the system.', 'update', 'F',
  'Bea agreed to publish a monthly update explaining what had changed and why.',
  'The monthly update would explain changes and their reasons.', limit=2)

group('Multiple choice', 'Choose ONE answer, A, B, C or D, for each question.')
mc('What did Bea initially misunderstand about some volunteers?', 'B', 'B',
   'Bea initially understood these reactions as a lack of interest in learning.',
   'Some concerns were about participation in decisions, although Bea first interpreted them as unwillingness to learn.',
   ['She thought they wanted to work more shifts', 'She treated their concerns as unwillingness to learn', 'She believed they had already mastered the software', 'She assumed they wanted to leave the museum'])
mc('Why did Jon meet volunteers privately?', 'D', 'C',
   'He met each volunteer privately so that people could raise concerns without criticising the director in front of the group.',
   'Private meetings made it easier to raise concerns without publicly challenging Bea.',
   ['To keep the timetable secret from the director', 'To prevent volunteers from helping one another', 'To remove the need for any written instructions', 'To make it easier to express concerns about the decision'])
mc('What was the purpose of keeping printed and digital versions during the trial?', 'A', 'D',
   'For the trial, however, it allowed people to check the new system while keeping access to a format they already understood.',
   'Keeping both versions supported the transition and allowed volunteers to check the new information.',
   ['To test the new system while preserving a familiar way to check it', 'To make two independent records permanent', 'To prove that paper records were always incorrect', 'To allow the director to stop consulting volunteers'])
mc('What did the practice account allow volunteers to do?', 'C', 'E',
   'Volunteers used a practice account where mistakes could not alter the real timetable.',
   'Learners could make mistakes without affecting actual volunteer shifts.',
   ['Contact visitors without permission', 'Change every real shift at the same time', 'Try tasks without affecting the real timetable', 'Avoid learning any of the new tasks'])
mc('Which statement best expresses the writer’s overall message?', 'B', 'F',
   'It is that a change becomes easier to sustain when people understand its purpose, can practise using it and have a reasonable way to question how it works.',
   'The case supports explaining change and involving the people who will use the new process.',
   ['A new system succeeds only when everyone likes every detail', 'Lasting change benefits from explanation, practice and participation', 'Efficient leaders should make every decision without discussion', 'A single complaint is enough reason to abandon a useful project'])


assert len(questions) == 40
for p in passages:
    p['wordCount'] = len(re.findall(r"\b\w+(?:['’-]\w+)*\b", ' '.join(t for _, t in p['paragraphs'])))
    for g in p['groups']:
        g['range'] = f"{g['ids'][0]}–{g['ids'][-1]}"
for item in questions:
    paragraph = dict(passages[item['section']]['paragraphs'])[item['paragraph']]
    assert item['evidence'] in paragraph, item['id']
    if item['kind'] == 'completion':
        # A completion answer must occur somewhere in the named paragraph.
        assert item['answer'].lower() in paragraph.lower(), item['id']

data = dict(passages=passages, questions=questions)
template = (ROOT/'tests-content/ielts-reading-b2-test.html').read_text()
pattern = r'const DATA=.*?;\nconst TOTAL='
assert len(re.findall(pattern, template)) == 1
template = re.sub(pattern, lambda _: 'const DATA='+json.dumps(data, ensure_ascii=False)+';\nconst TOTAL=', template)
replacements = {
    '<title>Reading Practice · B2 IELTS-style Test</title>': '<title>The 48 Laws of Power · B2 Reading Test</title>',
    'English Tutor Swipe · reading test</div>': 'English Tutor Swipe · reading test 2</div>',
    '<h1>Read closely.<br>Find the evidence.</h1>': '<h1>Power and<br>influence.</h1>',
    'Three original passages at roughly B2 level, with accessible language and IELTS-style tasks.': 'Three original B2 passages inspired by themes from Robert Greene’s The 48 Laws of Power.',
    "const KEY='ielts-reading-b2-original-v1'": "const KEY='ielts-reading-48-laws-v1'",
    'Reading Practice · B2</h1>': 'The 48 Laws of Power · B2 Reading</h1>',
    "'READING PRACTICE · B2 IELTS-STYLE'": "'THE 48 LAWS OF POWER · B2 READING PRACTICE'",
    "a.download='ielts-reading-b2-results.txt'": "a.download='48-laws-reading-b2-results.txt'",
}
for before, after in replacements.items():
    assert before in template, before
    template = template.replace(before, after)
source_note = ('Independent IELTS-style practice at roughly B2 level. Original passages and fictional cases explore selected themes from '
               'Robert Greene’s <i>The 48 Laws of Power</i>. Theme references: Laws 5, 6, 9, 35, 43 and 45, '
               'checked against the <a href="https://penguinrandomhouselibrary.com/book/?isbn=9780140280197" target="_blank" rel="noopener">publisher’s overview</a>. '
               'All answers come from these passages. This is a practice score, not an IELTS band. '
               '<a href="https://ielts.org/take-a-test/test-types/ielts-academic-test/ielts-academic-format-reading" target="_blank" rel="noopener">IELTS Reading task format</a>.')
template, changes = re.subn(r'<p class="source-note">.*?</p>', lambda _: '<p class="source-note">'+source_note+'</p>', template)
assert changes == 1
target = ROOT/'tests-content/48-laws-reading-b2-test.html'
target.write_text(template)
print('Built 48 Laws B2 reading:', [p['wordCount'] for p in passages], 'words;', len(questions), 'questions')
