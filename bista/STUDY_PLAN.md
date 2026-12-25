# COMP 401: One-Day Study Plan for the First Internal Paper

**Course:** COMP 401 Software Engineering, Department of Computer Science and Engineering, Kathmandu University

**Paper:** First Internal Examination, 50 minutes, 10 marks, pass marks 4, attempt all questions

**Date on the paper:** 5/20/2026

**Sources:** the five PDF slide sets in this folder and the photographed paper `qpaper.png`

**Companion files:** `index.html` is the landing page. `lessons/` holds seven topic lessons. `one_day_study_plan.md` holds full model answers for the paper. `reference/cheatsheet.html` is the printable revision sheet.

![First internal question paper](qpaper.png)

## 1. What the paper tells us

The paper has three compulsory questions. Each question tests one topic. The total is 10 marks in 50 minutes. That gives 5 minutes per mark.

| Q | Paper wording | Marks | Command words | Lesson |
|---|---|---:|---|---|
| 1 | Define software and software engineering. Describe Insulin Pump H/W architecture | 2 + 2 | Define, describe | 01 and 02 |
| 2 | Explain Capability Maturity Model (CMM) in Software Engineering. | 3 | Explain | 04, with 03 as context |
| 3 | Briefly discuss on scaling up agile method to large system. | 3 | Briefly discuss | 06, with 05 as context |
| **Total** | **Attempt all questions** | **10** | | |

### The pattern to copy

- **Q1, first 2 marks:** two short definitions. Each definition needs the exact slide phrases and one short expansion.
- **Q1, second 2 marks:** describe one hardware architecture. A labelled block diagram is the fastest way to earn the marks. Add the role of each block and the main connections.
- **Q2, 3 marks:** explain one process model. Give the context, the five levels with their meanings, and the purpose of the model.
- **Q3, 3 marks:** discuss one scaling problem. Define the term, give the reasons and problems, give the responses from the slides, and close with the key conclusion.

## 2. Paper-first schedule

This schedule puts the three paper questions first. Leave the optional coverage pass until the paper answers are secure.

| Time | Pass | Study | Checkpoint |
|---|---|---|---|
| 09:00–09:10 | Diagnostic | Read `qpaper.png`. Write one-line skeletons for Q1, Q2, and Q3. | One page of gaps |
| 09:10–09:35 | 1: Q1 definitions | Lesson 01. Read Chapter 1, pages 7, 12, and 14. | Write both definitions from memory |
| 09:35–10:10 | 2: Q1 architecture | Lesson 02. Read Chapter 1, pages 37–40. | Draw and label the pump diagram from memory |
| 10:10–10:25 | Break | Rest. | |
| 10:25–11:05 | 3: Q2 CMM | Lesson 04. Read Chapter 2, pages 47–55 and 58. Open Lesson 03 for the process definitions. | Write the 3-mark CMM answer |
| 11:05–11:45 | 4: Q3 scaling up | Lesson 06. Read Chapter 3, pages 44–66. Open Lesson 05 for the agile basics. | Write the 3-mark scaling answer |
| 11:45–12:15 | Lunch | Rest. | |
| 12:15–12:45 | 5: Chapter coverage | Lesson 03, Lesson 05, and Lesson 07. This pass is optional for this paper. | One-line summary for each chapter |
| 12:45–12:55 | Break | Rest. | |
| 12:55–13:45 | Timed paper | Answer Q1, Q2, and Q3 without notes. Use 20 minutes for Q1, 15 minutes for Q2, and 15 minutes for Q3. | Full answer script |
| 13:45–14:10 | Mark and recall | Compare with `one_day_study_plan.md`. Redraw the pump diagram once. Rewrite weak sentences. | Corrected script |

### If the day starts late

Keep the paper order and skip Pass 5 first:

1. Read `qpaper.png` for 10 minutes.
2. Study Lesson 01 and Lesson 02 for Q1.
3. Study Lesson 04 for Q2.
4. Study Lesson 06 for Q3.
5. Attempt the paper in 50 minutes.
6. Mark your answers and redraw the pump diagram once.

Return to Lesson 03, Lesson 05, and Lesson 07 only after the three paper answers are secure.

## 3. Pass checkpoints

Write each checkpoint on blank paper before you open any notes.

### Pass 1: Q1 definitions

- Define software from Chapter 1, page 7.
- Define software engineering from Chapter 1, pages 7 and 12.
- Name the four fundamental software engineering activities from page 14.
- Name the four essential attributes of good software from page 11.
- State one difference between software engineering and computer science.
- State one difference between software engineering and system engineering.

### Pass 2: Q1 insulin pump architecture

- State what the insulin pump control system does from page 37.
- State why it is a safety-critical system from page 37.
- Draw the hardware architecture from page 38 with these labels: Insulin reservoir, Power supply, Needle assembly, Pump, Clock, Sensor, Controller, Alarm, Display1, and Display2.
- Show Sensor to Controller, Clock to Controller, Controller to Pump, and Controller to Alarm.
- Show Controller to Display1, Controller to Display2, Needle assembly to Pump, and Pump to Insulin reservoir.
- State the three essential high-level requirements from page 40.

### Pass 3: Q2 CMM

- Define a software process from Chapter 2, page 3.
- Name the four activities in a software process from page 3.
- Define process improvement from page 48.
- Name the two approaches to improvement from page 49.
- Define the process maturity approach from page 49.
- List the five levels from page 55 with the meaning of each level.
- State the key point about the SEI framework from page 58.
- Note the label difference between the ladder on page 54 and the list on page 55.

### Pass 4: Q3 scaling up

- Define scaling up and scaling out from page 46.
- Name the agile fundamentals that must remain from page 46.
- List three practical problems with agile methods from page 47.
- List three large-system factors from pages 58–60.
- List the five scaling changes from page 62.
- List the four Multi-team Scrum practices from page 63.
- State the key conclusion from page 66.

### Pass 5: Chapter coverage (optional for this paper)

- Name the three software process models and one strength or weakness of each.
- Name the four basic process activities.
- State the four values of the Agile Manifesto.
- Name three XP practices and three Scrum terms.
- Define functional and non-functional requirements.
- Name the five requirements checks and the three steps of change management.

## 4. Full chapter map

### Chapter 1: Introduction (57 pages)

| Pages | Topic | Priority | Lesson |
|---|---|---|---|
| 3–14 | Software, software engineering, attributes, process activities | High for Q1 | 01 |
| 15–25 | Issues, application types, web software engineering, fundamentals | Low | 01 |
| 26–33 | Ethics and professional responsibility | Low | 01 |
| 34–40 | Case studies, insulin pump control system and architecture | High for Q1 | 02 |
| 41–55 | Mentcare, wilderness weather station, iLearn | Low for this paper | 02 |
| 56–57 | Key points | High | 01 and 02 |

### Chapter 2: Software Processes (58 pages)

| Pages | Topic | Priority | Lesson |
|---|---|---|---|
| 3–5 | Software process, process descriptions, plan-driven and agile | Medium for Q2 context | 03 |
| 6–18 | Waterfall, incremental development, integration and configuration | Medium | 03 |
| 19–32 | Specification, design, validation, evolution | Medium | 03 |
| 33–46 | Coping with change, prototyping, incremental delivery | Low to medium | 03 |
| 47–55 | Process improvement, approaches, metrics, CMM levels | High for Q2 | 04 |
| 56–58 | Key points | High | 04 |

### Chapter 3: Agile Software Development (66 pages)

| Pages | Topic | Priority | Lesson |
|---|---|---|---|
| 3–11 | Rapid development, agile methods, manifesto, principles | Medium for Q3 context | 05 |
| 12–32 | Extreme programming practices and techniques | Medium | 05 |
| 33–43 | Agile project management and Scrum | Medium | 05 |
| 44–57 | Scaling agile, practical problems, contracts, maintenance, plan-driven balance | High for Q3 | 06 |
| 58–64 | Large systems, factors, IBM model, scaling up, Multi-team Scrum | High for Q3 | 06 |
| 65–66 | Key points | High | 06 |

### Agile Development deck (42 pages)

| Pages | Topic | Priority | Lesson |
|---|---|---|---|
| 4–18 | Agile philosophy, agility, cost of change, principles, human factors | Low to medium | 05 |
| 19–31 | Extreme Programming values, process, practices | Medium | 05 |
| 32–37 | Industrial Extreme Programming and the XP debate | Low | 05 |
| 38–42 | Other agile models and Scrum | Low to medium | 05 |

### Chapter 4: Requirements Engineering (88 pages)

| Pages | Topic | Priority | Lesson |
|---|---|---|---|
| 3–24 | Requirements, stakeholders, functional and non-functional types | Not on this paper | 07 |
| 25–49 | Requirements elicitation and analysis techniques | Not on this paper | 07 |
| 50–70 | Requirements specification and the requirements document | Not on this paper | 07 |
| 71–88 | Validation, change, management, key points | Not on this paper | 07 |

## 5. How to use a lesson

Each lesson has the same parts:

1. A plain explanation of the idea.
2. The exact slide image where a diagram matters.
3. The slide facts and page references.
4. A model answer or answer plan for the matching paper question.
5. Exam traps and mark-saving sentences.
6. Check-yourself questions with answers that open when you click.
7. A self-marking practice quiz and a final recall box.

The Check-yourself questions, quizzes, and recall boxes are our own practice. They are not questions from the PDFs or from a past paper. The model answers use only the facts on the cited slides.

Do not read an answer before you attempt the question. Attempt first, then open the answer. That step makes recall work in the exam.

## 6. Sources and gaps

- **Chapter 1 Introduction:** `Ch1 Introduction.pdf`, 57 pages. Covers Q1 definitions and the insulin pump case study.
- **Chapter 2 SW Processes:** `Ch2 SW Processes.pdf`, 58 pages. Covers process models, process improvement, and CMM.
- **Chapter 3 Agile SW Dev:** `Ch3. Agile SW Dev.pdf`, 66 pages. Covers agile methods, XP, Scrum, and scaling up.
- **Agile Development deck:** `Ch3.1. AGILE DEVELOPMENT.pdf`, 42 pages. Covers agile philosophy, XP, IXP, and Scrum.
- **Chapter 4 Req Eng:** `Ch4 Req Eng.pdf`, 88 pages. Covers requirements engineering. This chapter is not on the photographed paper.
- **No official marking scheme was supplied.** The model answers come from the cited slides.
- **CMM coverage is short.** Chapter 2 gives the context on pages 47–55 and one key point on page 58. It does not give a full CMM or CMMI chapter. The 3-mark answer uses only those slides.
- **The two CMM slides use different level names.** Page 54 labels the ladder Level 1 Initial, Level 2 Managed, Level 3 Defined, Level 4 Quantitatively managed, and Level 5 Optimizing. Page 55 lists Initial, Repeatable, Defined, Managed, and Optimising. Lesson 04 explains how to handle this difference in the exam.
- **The paper does not ask about Chapter 4.** Study Lesson 07 only after Q1, Q2, and Q3 are secure, or keep it for the next test.
