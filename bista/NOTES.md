# Notes

## The user

- Preparing for the COMP 401 Software Engineering first internal at Kathmandu University.
  The paper is 50 minutes and 10 marks with three compulsory questions.
- Wants a study workspace in the same style as the `rajani/` and `compiler/` workspaces.
- Wants the study plan to follow the photographed question paper and answer all three
  questions first.
- Wants the workspace hosted on the same website under `/bista`.

## Preferences

- **Plain words first, jargon second.** Define a term before using it.
- **Show the marks.** Answers follow the slide wording and cite exact PDF pages.
- **Print matters.** The cheat sheet and lessons must survive a black-and-white printer.
- **Attempt before reading the answer.** Every lesson has check-yourself questions, a
  self-marking quiz, and a recall box.
- **Use exact slide figures.** Key diagrams use rendered slide images, not hand-built
  reconstructions.

## Teaching decisions

- The lessons follow the paper first, then the rest of the chapters. Question 1 carries
  2 + 2 marks, Question 2 carries 3 marks, and Question 3 carries 3 marks.
- Chapter 1 splits into two lessons. Lesson 01 gives the two definitions and supporting
  facts. Lesson 02 gives the insulin pump case study, the exact page 38 hardware diagram,
  and the page 39 activity model as a contrast.
- Chapter 2 splits into process basics and process improvement. Lesson 04 carries the full
  CMM answer. Lesson 03 gives supporting definitions and the three process models.
- Chapter 3 splits into agile basics and scaling up. Lesson 06 carries the full Question 3
  answer. Lesson 05 gives Agile Manifesto, XP, and Scrum context.
- Chapter 4 is not on this paper. Lesson 07 covers it for later tests and full chapter
  coverage.
- The two CMM slides use different names for levels 2 and 4. Page 54 labels the ladder
  Initial, Managed, Defined, Quantitatively managed, Optimizing. Page 55 lists Initial,
  Repeatable, Defined, Managed, Optimising. Written answers use page 55 because that slide
  is titled “The SEI capability maturity model”. The lessons state this difference.
- The insulin pump diagram is the hardware architecture on page 38. The activity model on
  page 39 is a different diagram. Lesson 02 marks this difference to prevent a common
  mistake.
- Chapter 3.1 overlaps Chapter 3 and supplies extra XP, IXP, and Scrum detail. It is
  supporting coverage, not a separate exam block.

## What exists

| Path | What it is |
| --- | --- |
| `STUDY_PLAN.md` | One-day plan, paper pattern, chapter map, checkpoints, and priority rules. |
| `index.html` | Landing page with the photographed paper, paper map, study plan, and lesson links. |
| `one_day_study_plan.md` | Full model answers for the three questions in the photographed paper. |
| `lessons/0001-software-and-software-engineering.html` | Software and software engineering definitions, activities, attributes. Question 1 definitions. |
| `lessons/0002-insulin-pump-and-cases.html` | Insulin pump purpose, hardware architecture, requirements, and other case studies. Question 1 architecture. |
| `lessons/0003-software-processes.html` | Software process definitions, three process models, four activities, coping with change. |
| `lessons/0004-process-improvement-and-cmm.html` | Process improvement and the five CMM levels. Question 2. |
| `lessons/0005-agile-xp-and-scrum.html` | Agile values, principles, XP practices, and Scrum. |
| `lessons/0006-scaling-agile-up.html` | Scaling up and out, large-system factors, IBM model, Multi-team Scrum. Question 3. |
| `lessons/0007-requirements-engineering.html` | Requirements engineering key points. Secondary coverage. |
| `reference/cheatsheet.html` | Printable revision sheet with definitions, diagram labels, CMM levels, and scaling points. |
| `assets/course.css` | Shared light, dark, and print styling. |
| `assets/quiz.js` | Instant-feedback multiple-choice quiz widget. |
| `assets/slides/` | Exact rendered slide images used in lessons. |
| `qpaper.png` | Source question paper image. |
| `learning-records/0001-paper-pattern-and-source-gaps.md` | Why the plan follows the three paper questions and flags the CMM label gap. |

Each lesson has a plain explanation, exact slide images where needed, exam traps, model
answers, check-yourself questions, practice quizzes, and a final recall box.

## Deferred

- Full CMMI process areas beyond the five-level CMM.
- Detailed industrial XP practices beyond recognition.
- Requirements engineering drills beyond the Chapter 4 key points.
- Chapters after Chapter 4. They are outside this internal paper.
