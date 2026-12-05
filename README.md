# English tutoring

Static English practice app and student knowledge boards, published from `main` at:
https://coolplaton321-pixel.github.io/english-grammar-swipe-tutor/

## Navigation

In Practice → Grammar drill, **Grammar quiz** mixes 60 swipe cards: 20 Present Perfect Simple / Continuous, 20 modal verbs and 20 -ING spelling tasks. Each card has an optional explanation and example, an answer reveal and self-assessment; results break down by grammar topic. Shuffle restarts the full quiz in a new order.

- `#practice`: existing grammar drills, speaking, reading and hints.
- `#students`: Taras, Marina and Anton.
- `#students/taras`, `#students/marina`, `#students/anton`: individual grammar knowledge boards.
- `#tests`: tests and earlier homework PDFs.
- `#tests/present-perfect`: the 40-question Present Perfect Simple / Continuous and reading test.
- `#tests/ielts-reading-b2`: three B2 reading passages with 40 IELTS-style questions.
- `#tests/48-laws-reading-b2`: a second B2 reading test with 40 questions and original fictional cases inspired by selected themes from Robert Greene’s *The 48 Laws of Power*.
- `#tests/modal-verbs`: a 40-question test for the modal verbs lesson, with 20 questions for Part 1 and 20 for Part 2. Four sections cover meaning and forms, with a separate score for each part, saved browser-local progress, answer explanations, review filters and downloadable results.
- `#tests/student-perfect-reading-modals`: a student test with a front-page guide to present perfect simple and continuous, 16 tense questions, a 613-word B2 passage with six heading matches and eight sentence completions (no more than three words), and 10 modal questions. It saves a separate named attempt, pauses the timer on the guide, and provides automatic scoring, explanations and reading evidence after submission. Rebuild with `python3 scripts/build-student-review-test.py`.

The top-left menu links to Practice, Students, the test library and each interactive test. Tests open inside the app, with an option to open the standalone file in a new tab. They keep separate browser-local attempts, show answers and explanations after submission, and unload when leaving so their timers stop. The B2 reading score is a practice score, not an IELTS band. Self-contained test files are in `tests-content/`; the previous homework, printable test and 20-of-each question worksheet are in `materials/`. Rebuild the power-themed reading test with `python3 scripts/build-power-reading.py`. It covers reputation, attention, practical demonstration, timing and gradual change. The book themes are attributed to the publisher’s overview inside the test, and all cases and questions are original.

Practice includes 100 Present Perfect drills (40 form exercises, 30 past-participle prompts, 15 corrections and 15 sentence builds), 80 verb-form drills and the unchanged 112 mixed-tense drills. The latest 30 verb additions include 15 regular verbs (including try/tried, plan/planned and stop/stopped) and 15 irregular verbs (including forget/forgot/forgotten and steal/stole/stolen). Every new card has V2/V3 answers, a form explanation, and an original Present Perfect example. Existing examples and the pronunciation note for read are preserved. The sidebar counts are calculated from the actual question banks.

There is also a separate **Present Perfect Continuous** grammar deck with exactly 30 units: 10 correct-form exercises, 10 mistake corrections and 10 sentence builds. It covers affirmative and negative forms, questions, for/since, repeated activity and visible recent effects. Each unit includes a model answer and a theory explanation. All deck counts, selection and shuffle use the same bank registry; the original decks are unchanged.

Reading includes 35 stories, with a story picker as well as swipe navigation. Stories 26-30 focus on Present Perfect versus Past Simple through direct dialogue. Stories 31-35 add Present Perfect Continuous with duration, repeated activity, negatives and questions, contrasted with completed results. The newest three are **The first ten-kilometre race**, **A second life at the repair cafe**, and **The photographs at the old station** (33-35), each with for/since practice. All ten stories added since the original 25 include an original, locally hosted SVG illustration with alt text and a caption, writing practice, and a speaking/role-play prompt. Illustrations are not photographs of actual locations; no external image service is required. Reading supports an expanded view with a close button and Escape. Story timelines remain removed, and the Read / Write / Speak workflow is unchanged. Written notes are preserved when switching stories.

Present Perfect usage was checked against the [British Council reference](https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/present-perfect). Exercise sentences are original, not copied from the reference.

Taras has 49 topics in four columns: Tenses & time (15), Conditionals & unreal time (10), Advanced structures (12), and Modals & precision (12). Tenses are the leftmost column on desktop and the first column on smaller screens.

Each topic includes a purpose, structure, original example, teaching focus and grammar reference. Ratings are grey (Not assessed), red (Needs support), yellow (Developing) and green (Confident), matching the maths tutoring board. Taras preserves existing device colours, otherwise starts unassessed. Marina and Anton receive random sample starting colours once; their boards are labelled as samples, not genuine assessments. All colours can be edited.

Stable topic IDs in `students.js` preserve ratings when titles change. Rating controls support arrow keys, Home and End; native dialogs support Escape and return focus to the topic opener.

The separate **-ING spelling** deck has 40 cards based on the spelling lesson: 33 word forms and 7 sentence corrections. It covers final silent e, retained e, ie changing to y, consonant doubling, word stress, final c, and British/American final-l variants. Every card includes optional theory and an original example, with no rule displayed automatically below the prompt. The deck uses the usual reveal, swipe, scoring and shuffle controls.

## Colour sync

Choose **Teacher sign in** and use the existing maths tutoring teacher account. Both apps share the existing Supabase project and browser auth session; English ratings are kept in their own `public.english_student_topic_ratings` table. Maths data is not changed. Only the public publishable key is in the client. Row-level security allows non-anonymous authenticated users to read and write only their own ratings.

Existing device colours are imported for missing topics on the first account used on that browser. Existing cloud colours always take precedence. Other accounts receive fresh starting profiles, not another account’s guest colours. Guest/device caches and account-specific caches remain separate. The old Taras storage key is retained for compatibility. Signed-in changes queue durably on the device and retry on reconnect, every 30 seconds, or with **Retry sync**. Initial cloud loading disables edits to prevent accidental overwrites. A refresh checks for other-device changes every 30 seconds and on focus. Sign-out is blocked while changes are waiting to sync.

The applied schema is documented in `database/schema.sql`. It uses a composite primary key `(owner_id, student_id, topic_id)`, constrained colour values, explicit authenticated grants, and separate SELECT/INSERT/UPDATE RLS policies. Anonymous access has no grants. Grey resets are upserts rather than deletes. No real student ratings are committed to the repository.

Project security check: the existing project has leaked-password protection disabled. See [Supabase password protection](https://supabase.com/docs/guides/auth/password-security#password-strength-and-leaked-password-protection); this unrelated account setting was not changed.

## Curriculum references

This is a tutor’s teaching checklist, not an official fixed CEFR grammar syllabus. Foundational forms are included to assess accurate, flexible use at C1; a grammar-only board does not assess a learner’s whole CEFR proficiency.

- [British Council C1 grammar](https://learnenglish.britishcouncil.org/free-resources/grammar/c1): advanced present forms, conditionals with inversion, unreal time, passives, reporting verbs, emphasis, modals, participle clauses and cohesion.
- [Third and mixed conditionals](https://learnenglish.britishcouncil.org/free-resources/grammar/b1-b2/conditionals-third-mixed): distinguish past–present and present–past time relationships.
- [Cambridge English Grammar Today](https://dictionary.cambridge.org/grammar/british-grammar/English): foundational and broader grammar references.
- [Cambridge C1 Advanced format](https://www.cambridgeenglish.org/exams-and-tests/qualifications/advanced/format/): grammar and vocabulary are assessed as part of wider reading, writing, listening and speaking competence.

Research checked on 6 October 2026. Examples and teaching notes are original.

## Run locally

Serve the repository with a static web server (for example `python3 -m http.server 8765`) and open `http://127.0.0.1:8765/`. The checked-in `vendor/supabase.js` makes deployment fully static. To regenerate the pinned vendor asset, run `npm ci --ignore-scripts` then `npm run build`. Run client sync tests with `npm test`.
