-- 99_undo.sql
-- Removes the Speaking tables and everything in them: the question bank copy, every student's own
-- questions and every recorded attempt. The app goes back to keeping them on each device.
drop table if exists "French-schema".speaking_attempts;
drop table if exists "French-schema".speaking_questions;
