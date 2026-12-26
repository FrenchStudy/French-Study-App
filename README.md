# French-Study-App

A browser-based French learning suite backed by Supabase (schema `French-schema`) and Groq AI.

## Pages

| Page | Purpose |
|---|---|
| `index.html` | Home: your NCLC goal and four levels (`js/nclc.js`; the goal is kept on the device as `nclc_goal`, 9 by default), one Continue button, the four skills, the courses with your next step, mock exams and a quick translator. Look: `css/look.css`, pictures in `icons/art/` |
| `login.html` | Sign in, create account, forgot password, Google |
| `welcome.html` | First-time setup: goal, level or a 14-question placement test (A1–C2) |
| `reset.html` | Choose a new password from the reset email |
| `lesson.html` | Grammar: one course of 93 lessons (A1–C2), the 78 grammar lessons plus the verb lessons; practice is typed and checked, and a lesson is marked done when you get 75% right |
| `vocab.html` | Vocabulary by topic (56 themes A1–C2 once `supabase/vocab-themes/06` is run, plus 4 basics): Learn (hands-on lesson and words), Practise (flashcards), Test (quiz); Review of due words; the 5,000 most common words in sets of 50 (our own list, from `supabase/vocab-themes/07`); **🎧 Words by ear** (2,007 words A1–C2 from `content/by-ear/words.json`, with a memory hook and an example each, filters, a topic menu and a Play list); **📋 TCF exam words**: the 1,066 words of Mon lexique TCF sit in their topics as amber chapters after the topic's own words (`content/vocab/exam-words.json`, made by `tools/exam-bank/exam_words.py`), topics 66–70 hold the exam subjects Vocab had no topic for (in the B2 list), topics with exam words show 📋 +50, and the word filter has 📋 exam words only / core / useful / specialised. Topic numbers and names: the 70 shared themes in `js/themes.js` |
| `conjugations.html` | Conjugations: **Verbs** (the 2,062 verbs of `content/by-ear/verbs.json`, each with a picture and a memory hook; filters for level, verb type, reflexive and like-English; search by any form; Play list; Learned ticks; Copy for Excel; open a verb for every tense with « means » and « built from » rows), **Patterns & notes** (the pattern of every tense for -er / -ir / -re, the basic forms and the tense notes) and **Practice** (fill in the six forms, any of the 2,062 verbs); no AI |
| `reading.html` | Reading: texts by level A1–C2 (built-in, shared library, your `reading_topics`), a new AI text by subject and type, or paste your own; tap any word for its meaning and add it to Vocab; questions with explanations |
| `listening.html` | Listening: recordings by level A1–C2 (its own built-in recordings, shared library, your `listening_topics`); sentence-by-sentence player, questions, transcript and dictation |
| `writing.html` | Writing (new look, `<body class="nx-app nx-is-writing">`): the three TCF tasks with themes beside the list, one question with help tabs, results from `js/result-card.js`. A new AI question from a subject and format, your own posted question, or 30 ready-made tasks (A1–C2); checklist, word bank, model answer or AI sample reply; AI corrections shown inside your text. The exam question lists also hold 258 writing subjects from past TCF exams (81 Tâche 1, 81 Tâche 2, 96 Tâche 3), marked 📋 Past exam #n · seen n× (ranked by how often they were seen); their sample is written by the AI in the shape of the task (`tools/exam-bank/writing/`). |
| `speaking.html` | Speaking (new look, `<body class="nx-app">`; styles in `css/look.css`, all named `nx-…`): Conversation (12 AI characters or your own scene, voice or text, hints, report), Shadowing (7 tracks, listen and repeat with a word check, no AI) and **Questions**: the three TCF tasks (Tâche 1 interview, 2 role-play, 3 opinion) in one list of 1,422 bank questions (702 from past exams 📋, 720 practice 📖) plus your own (✨ New writes one with the AI, 📝 Paste), filtered by the 70 shared themes (`js/themes.js`) and by source, with 🔀 Random and progress. A question: timer, Speaking 2 preparation, score /20 ≈ NCLC, corrections, sample answer and **Your attempts** (every answer kept: `supabase/speaking`). On a laptop the list stays beside the open question. Bank data: `tools/exam-bank/` → `content/tcf/speaking-list.json`. |
| `terms.html`, `privacy.html` | Terms of use and Privacy policy (Canada: PIPEDA and Quebec Law 25), linked in every page's footer and at sign-up; brand and date come from `SITE` in `config.js` |
| `contact.html` | Contact form (no email address shown): messages go to the `contact_messages` table, admins read them on the Admin page; needs `supabase/contact/01_contact.sql` |
| `exam.html` (Mon lexique TCF) | The Exam guide's second tab (`exam.html?tab=lexique`) now points to Vocab, where the 1,066 exam words live inside their topics |
| `exam-test.html` | Timed TCF Canada parts: `?part=reading` (39 questions, 60 min) and `?part=listening` (39 questions, 35 min, each recording heard once), scored with the usual TCF points per level (3 for A1 … 33 for C2, total 699) and shown as an estimated NCLC level; `?part=writing` (the 3 writing tasks with one 60-minute timer, marked by the AI /20 ≈ NCLC). Tests: `content/tcf/tests/` (first option = right answer, shown shuffled) |
| `exam.html` | Mock exams: the four parts with a timed test each (`exam-test.html`), your last tests, how a full mock exam works, each TCF task on its own, the 24 themes, TCF or TEF. `exam.html#progress` goes to `progress.html` |
| `progress.html` | My progress: the four NCLC levels against your goal, what to work on first, your last answers and tests, and what you have learned (`js/progress.js`) |
| `mistakes.html` | My mistakes: every correction from Speaking and Writing, grouped by rule (`js/mistakes.js`), with practice that comes back after 1, 3, 7 and 21 days. Wrong corrections can be removed |
| `settings.html` | Settings: name, email, password, exam date (`ExamDate` in `config.js`; Home counts the days), NCLC goal, level and why you learn |
| `stories.html` | Histoires en images: 96 picture stories (1,379 words, five tenses, two games) and a list of 491 A1-A2 words. Data `content/stories/stories.json`, one picture sheet per story in `media/stories/`. Ticks go through `js/word-bank.js`; the number of stories fully known is `story_stats` |
| `translator.html` | Translator French ⇄ English with grammar notes, a tutor chat and Save to Vocab; one visit counts as one AI use |
| `admin.html` | Admins only: AI status and a dashboard (students, activity, AI use); needs `supabase/admin/01_dashboard.sql` |

## Admin-only parts (5 Dec 2026)

To keep the course simple for students, some material shows only to accounts with `profiles.role = 'admin'`
(`Admin` in `config.js`; mark an element `data-admin-only`, or read `Admin.on` and listen for the `admin-change` event):
the 720 practice questions of the theme packs in Speaking, and in Vocab the 5,000 most common words, Words by ear,
the 📋 TCF exam words and topics 66–70. Nothing is deleted; ticks on hidden words stay in the word bank.
Since 18 Dec 2026 the Vocab → Words tab shows everyone the whole list (the A1–C2 words and the sample-answer words)
with all its filters, including 📋 TCF exam words.
It also holds every verb of Conjugations (content/by-ear/verbs.json; Source → Conjugation verbs), each with a link
to its tenses; a verb already in the list is shown once.
Filter Priority for NCLC 9 (TCF Canada): 1 use actively (3+ sample answers, or TCF core/useful) · 2 learn (A1–B2) ·
3 recognise (C1, and phrases in 2 answers) · 4 later (C2, phrases in 1 answer).

Speaking's past-exam questions use the exam themes of `js/exam-themes.js` (7 for Tâche 2, 9 for Tâche 3) instead of the 70
shared themes. Tâche 2 past-exam questions have a 🖼️ Scene (`js/s2-scenes.js`); Tâche 3 past-exam questions have a 🧱 Structure
(6 steps, 3 ways each) and, for those with a written model answer (`content/tcf/s3-models.json`, keyed by past-exam number),
🔤 words and a 📖 sample answer with the advanced grammar highlighted (`js/s3-guide.js`).

## Shared configuration

`config.js` holds the Supabase schema and placeholders for the URL and anon key, creates the shared client
(`window.mySupabase`), and exposes AI settings through `CONFIG`. It also provides `Account`
(the signed-in student's profile), `Activity` (days practised, for the streak), draws the shared
page header (Home, Practise, Learn, Mock exams, My progress, Translate, and the account menu; styles in `css/look.css`) into `<header id="app-header">`, and hides Admin links from everyone except admins. Every page that
talks to Supabase loads it right after the Supabase SDK.

## Publishing

The Supabase URL and anon key are not stored in this repository. `.github/workflows/pages.yml`
publishes the site to GitHub Pages on every change to `main`: it runs `tools/build-site.sh`, which
copies the app (without `supabase/` and `tools/`) and writes the two values from the repository
secrets `SUPABASE_URL` and `SUPABASE_ANON_KEY` into `config.js`. Settings → Pages → Source must be
**GitHub Actions**. To try the app on your own computer, build it the same way:
`SUPABASE_URL=… SUPABASE_ANON_KEY=… bash tools/build-site.sh` and serve the `_site` folder.

## Shared scripts (`js/`)

| File | Purpose |
| --- | --- |
| `lessons-index.js` | Course order and topic titles/levels only, for Home (generated) |
| `result-card.js` | The results of a corrected answer, the same on Speaking and Writing: score and NCLC blocks, marks per part, mistakes to tap, things to work on, corrected and stronger French |
| `nclc.js` | TCF Canada scores as NCLC levels (IRCC table: /20 for writing and speaking, /699 for reading and listening), the test results (`tcf_tests`) and the four-skill summary on exam.html (`NCLC.summary()`) |
| `ai.js` | `askAI()` for every AI call (through the server, see `AIServer` in config.js), `escapeHtml()`, `speakFrench()` |
| `word-memory.js` | Free memory aids for Vocab: `WordMemory.picture(word)` (emoji for about 1,460 words you can picture) `WordMemory.tips(word)` (false friends, words that look like English, gender by ending) and `WordMemory.hook(word)` (about 780 written memory hooks for the most common words and the A1–A2 topics) |
| `memory-palace.js` | The Memory palace step in Vocab: a place cut open (house, station, street of shops), drawn as rooms of big picture tiles, each word in the room where it happens; on a phone the rooms stack, three tiles a row, and the word card stays at the bottom of the screen. Explore, Walk through and Quiz (quiz answers count in reviews). `MemoryPalace.has(themeId)`, `MemoryPalace.mount(el, themeId, words, { say, grade })`. Palace data: `palaces-data.js` (A1–A2) and `palaces-data-2.js` (B1–C2) |
| `palace-icons.js` | The 3D picture for each palace emoji (`window.PALACE_ICONS`, emoji → `media/palace/<name>.webp`; Microsoft Fluent Emoji 3D, MIT). Made by `tools/palace-icons.py`; an emoji with no picture is drawn as plain emoji |
| `media/flags/` | Flag pictures (flag-icons by Panayiotis Lipiridis, MIT, licence file alongside). Windows draws flag emoji as two letters, so `flagHtml()` in `word-memory.js` swaps them for these pictures in word pictures, the memory palaces, the translator and the hands-free player |
| `clock.js` | The interactive clock for Telling Time (Vocab theme 6, in the palace step): drag the hands or use ±5 min / ±1 h; shows the time in everyday French (trois heures moins le quart du soir) and 24-hour French; Set the clock, Read the clock and Listen quizzes. `FrenchClock.say(h, m)` gives both sentences |
| Vocab topic steps | 1 the topic's picture, memory palace, video or chart (when it has one: it teaches the words in a scene), 2 Words (the hands-on lesson if the topic has one, then the words as Cards by chapter or as a List, with search, a filter, Copy and Download; tap a word to hear it and see its example; the choice of view is remembered), 3 Flashcards, 4 Games. `&step=list` opens Words as a List. A link without `&step=` opens step 1 |
| `vocab-tools.js` | Hands-on tools in step 1 of topics about rules: Number builder (theme 4: French words for any number, colour blocks for 70–99, rules for et / -s / mille, listen / read / write quizzes), Calendar (theme 5: month grid from lundi, le premier, hier / demain…, find and listen quizzes), Colour dresser (theme 14: agreement, invariable colours, clair / foncé, quiz). Registry `VocabTools[themeId] = { name, next, mount }`; `VocabTools.numberFr(n)` |
| `time-line.js` | The Time line for Frequency & Time Adverbs (theme 7, in the palace step): one chart with sliders for how often (jamais → toujours), when (past → maintenant → future, with dernier / prochain), how long (pendant, depuis, longtemps) and tôt / tard; says each word and an example |
| `scale-tool.js` + `scale-data.js` | Slider tools in step 1 of topics whose words sit on a line: 12 Personality and 16 Opposites (slide between two opposites; the middle is « ni … ni … »), 13 Emotions (sad → happy, a little → very, hate → love, and j'ai… or je suis… ?), 44 Ideas & Opinions (doubt → certainty, and connectors by what they do), 55 Precise verbs (weak → strong), 54 Formal French and 56 Slang (register slider: familier · courant · soutenu). Rule charts in the same tool: 26 Hobbies (faire du / jouer au / jouer du; verb and noun; inviting), 2 Question words (what each one asks for; quel / quelle / quels / quelles), 3 Connectors (and / but / because / so / first-then-finally; peu → trop; small words), 50 Arguing (the order of an essay; the words of a debate). Also: 30 False friends and 53 Idioms (cards: what it looks like or says word for word, and what it really means), 34 Relationships (a life line from la rencontre to la famille; seul → ensemble), 36 Festivals (the French year from le Nouvel An to la Saint-Sylvestre), 49 History (from l'Antiquité to commémorer), 52 Philosophy (pairs of opposite ideas). Explore speaks each word with an example; Check yourself asks 10 questions that count in reviews. The words are in `scale-data.js` |
| `weather-video.js` | The weather video for La Météo & Les Saisons (theme 8, in the palace step): a 79-second animated video with French voices (`media/meteo/`), and Check yourself: a still from the video with four answers where the wrong ones are the usual il fait / il y a mistakes; answers count in reviews. Made with `tools/meteo-video/` |
| `video-page.js` | Short animated videos in step 1 with Watch (chapters, rules) and Check yourself (situation questions and stills from the video; wrong answers explained; answers count in reviews). `VIDEO_PAGES[themeId]`. Now: 1 Greetings (Léa says hello to her neighbour, at a new office and to friends in the evening: tu or vous, bonjour or bonsoir; `media/greet/`, made with `tools/greet-video/`) · 27 Work & School (a school memory, university and exams, looking for a job, the interview, the first day at the office; `media/travail/`, made with `tools/work-video/`) · 24 Money (Léa's card is refused in a café, the cash machine and the bank, a bureau de change before New York, lending money to Camille; `media/argent/`, made with `tools/money-video/`) · 23 Hotel (the hotel is full, Léa finds a chambre d'hôte by the sea, sorts out the price and breakfast, then asks for a towel, a pillow and a blanket; `media/hotel/`, made with `tools/hotel-video/`) · 22 Transport (Léa buys a train ticket, takes the train to Lyon, her flight home is cancelled and she drives back; `media/transport/`, made with `tools/transport-video/`) · 18 Café (Léa orders breakfast, lunch and a goûter from Chloé the waitress; `media/cafe/`, made with `tools/cafe-video/`) |
| `opposites-page.js` | Step 1 of Vocab topic 16 (High-Frequency Opposites): the 31 pairs as 3D pictures (Microsoft Fluent Emoji, MIT, from `media/palace` and `media/pictures`), a tab per chapter plus « À retenir » (false friends, feminine forms, BAGS); Explore, Point and Name it, which count like the memory palace. Same look as the picture pages |
| `picture-page.js` | Bilingual picture pages in step 1 of topics about things you can see: a drawn scene with each object labelled in French (blue = le, pink = la) and English; Explore (tap to hear), Point (hear, tap) and Name it (pick from four); answers count in reviews. `PicturePages[themeId]` holds the scene and objects. Now: Professions (11), Survival 50 (17), Clothing (19), Body (20: the face and the body are drawn), Technology (28), Animals & Nature (29: with a drawn landscape) and Sport (32), made by `tools/picture-pages/topics.py`; Cooking (35, the kitchen) and House (15: three pictures in tabs, the house cut open, the block of flats, the furniture; made by `tools/picture-pages/house.py`). Objects are Microsoft Fluent Emoji 3D pictures (MIT licence, `media/pictures/`, licence file alongside; a credit line shows under the page), with a few drawn in the same soft style where the set has no picture (oil, sugar, plate, glass, cream) |
| `people-pages.js` | Made by `tools/people-pages/people.py`: the picture pages with people for 12 Personality (Le physique, Les cheveux, Le caractère) and 13 Emotions (Les émotions, J'ai faim / j'ai froid, J'aime / j'ai besoin); faces in `media/people/` (DiceBear toon-head). Each label shows the form that fits the person (grand / grande). Shown by `picture-page.js` (`window.PICTURE_PAGES_EXTRA`) |
| `watch.js` | Watch mode in Vocab → Learn: a hands-free slideshow (picture, French spoken twice, English spoken, example spoken), with pause, next/previous, slow, English voice and examples on/off. `WatchMode.open(words, { title })` |
| `conjugate.js` | Rule-based conjugation engine (296 built-in verbs, 12 tenses); `Conjugator.fromRow()` turns any of the 2,062 verbs of `content/by-ear/verbs.json` into an engine verb for the tables and Practice |
| `by-ear-kit.js` | Shared by the three « by ear » lists: filter chips with counts, the Play list (French and English voices, pause / stop / previous / next on a bar at the bottom) and their styles |
| `word-bank.js` | One « do I know this word? » for the whole app: Vocab topics, Review, Reading's add-to-review, Words by ear, Mon lexique TCF and the Verbs list all tick and review words in the same store (`vocab_progress` / `vocab_words`, synced to the account). `WordBank.setKnown()`, `WordBank.review()`, `WordBank.reader()`; old per-list ticks move in once |
| `word-list.js` | The word list used by Vocab → Words by ear and Exam → Mon lexique TCF: search, topic menu, filters, rows with hooks, Learned ticks, Play list and Copy |
| `content/by-ear/` | `verbs.json`, `words.json`, `lexique.json`: made by `tools/by-ear/build.py` from the three « by ear » study pages; corrections kept on top in `tools/by-ear/`: `levels.txt` (each word's A1–C2 level), `examples.txt` (example sentences), `verb_levels.txt` (verbs on A1–C2, by frequency with everyday verbs moved down); the hooks that used Hindi or Marathi sound-alikes are replaced by English ones |
| `cheatsheet-data.js` | Cheat sheet vocab themes (fallback for Vocab) |
| `writing-tasks.js` | The built-in writing tasks |
| `scenes.js` | The 17 conversation scenes (A1–C2) and their phrases |
| `lessons-data.js` | Cheat sheet grammar and conjugation lessons |
| `texts.js` | Ready-made texts: Reading C1–C2 and Listening's own recordings A1–C2 |
| `lesson-kit.js` | The Grammar course (which verb lessons merge into which grammar lesson, teaching order) and the hands-on lessons used by Vocab |

AI requests go through the `ai` Edge Function (`supabase/functions/ai`), which keeps the Groq key on the server and gives each student 5 free AI activities; setup steps are in `supabase/ai/README.md`. `syllabus.html` now redirects to Grammar. Database changes live in `supabase/`; account setup steps are in `supabase/accounts/README.md`.

## Running locally

Serve the folder with any static server, e.g. `npx serve .`, then open `index.html`.
AI needs the `ai` Edge Function (see `supabase/ai/README.md`). After changing classes in a page, rebuild the stylesheet with `tools/build-css.sh`.

## Checking the app before a pull request

`python3 tools/qa/audit.py` opens every page and every step and tab of every Vocab topic on a phone and a desktop screen, and lists JavaScript errors, pages wider than the screen, text under 12px, text outside the size scale (12 14 16 18 20 24 30 px: `--fs-xs` … `--fs-3xl` in `css/tailwind.src.css`) empty screens, words shown twice on one step, boxes with their own scroll bar and videos that do not fit the first screen. It runs 4 browsers at once (`--workers N`) and takes about 4 minutes; `--quick` checks the pages and the first topics in under a minute. Topics 31–56 come from the database: add `--mock FILE` with a script that fakes it (one run then covers every topic). Each published page carries its version (`tools/build-site.sh`), and a page left open offers « Reload » after an update. After adding Tailwind classes, rebuild `css/app.css` (`tools/build-css.sh`).
