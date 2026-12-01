# Speaking: every question and every answer, kept

The Speaking → Questions page keeps every question you practise and every answer you record in your
account, so you can go back and review them: what you said, the time, the score and the corrections.

- `speaking_questions`: the question bank (the 702 past exam and 720 practice questions, shared by
  everyone) and the questions the AI writes for you or that you paste (yours only).
- `speaking_attempts`: every answer you record. Nothing is ever replaced or removed.

**Until you run this, nothing breaks:** the page still shows every bank question (from the site's files),
your own questions and your last score on each, and keeps your attempts on this device (the latest 300).
When the tables are there, attempts kept on a device are copied in the next time you open Speaking.

## Run the SQL (2 minutes)

Supabase → **SQL Editor** → **New query**, then for each file: paste it → **Run**.

1. `01_speaking.sql`: the two tables. You should see `questions = 0, attempts = 0`.
2. `02_bank_s1.sql`: you should see `s1_questions = 285`.
3. `02_bank_s2.sql`: `s2_questions = 587`.
4. `02_bank_s3.sql`: `s3_questions = 550`.

All four are safe to run again (the bank files update the rows; nothing is removed).

Students can read the bank and their own rows and add their own questions and attempts. Nobody can
change or remove anything from the app; you can in **Table Editor**.

## When the bank changes

The bank files are made from `content/tcf/` by `python3 tools/exam-bank/sql.py`. After the questions
change, run the three `02_bank_*.sql` files again.

## Start over

`99_undo.sql` removes both tables and everything in them.
