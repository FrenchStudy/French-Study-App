-- 99_undo.sql
-- Removes the Writing tables and everything in them: the question bank copy, every student's own
-- questions and every checked text. The app goes back to keeping them on each device.
drop table if exists "French-schema".writing_attempts;
drop table if exists "French-schema".writing_questions;
