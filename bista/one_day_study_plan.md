# COMP 401: Model Answers for the Photographed Paper

**Source:** the five slide decks in this folder and `qpaper.png`

**Paper:** Kathmandu University, Department of Computer Science and Engineering

**Exam:** First Internal Examination, COMP 401 Software Engineering [Group CE]

**Details:** Time 50 minutes, Full Marks 10, Pass Marks 4, Attempt All Questions, Date 5/20/2026

**Full study plan:** See `STUDY_PLAN.md` and `index.html`. This file holds the three full model answers and supports the final timed-paper pass.

## 1. Paper pattern

| Question | Marks | Paper wording | Source slides |
|---|---:|---|---|
| 1 | 2 + 2 = 4 | Define software and software engineering. Describe Insulin Pump H/W architecture | Ch1 pp. 7, 12, 14, 37–40 |
| 2 | 3 | Explain Capability Maturity Model (CMM) in Software Engineering. | Ch2 pp. 47–55, 58 |
| 3 | 3 | Briefly discuss on scaling up agile method to large system. | Ch3 pp. 44–66 |
| **Total** | **10** | **Attempt all questions** | |

**Pattern:**

- The paper has three compulsory questions. Each question tests one block of the course.
- Question 1 has two parts. The first part carries 2 marks for two definitions. The second part carries 2 marks for one labelled hardware architecture.
- Question 2 asks for one process maturity model. Give its context, its five levels, and its purpose.
- Question 3 asks for one scaling discussion. Give the definition, the reasons and problems, the responses, and the conclusion.
- The paper allows 50 minutes for 10 marks. That gives 5 minutes per mark.
- Chapter 4 is not asked in this paper. The Agile Development deck supports Chapter 3 with extra detail.

**Suggested exam time:** Q1 20 minutes for definitions and diagram, Q2 15 minutes, Q3 15 minutes. Keep the attempt complete before you add extra detail.

## 2. How to use this file

Use `STUDY_PLAN.md` for the full schedule. Use this file as the answer key after the timed paper and as a last recall check.

- **During the timed paper:** write Q1, Q2, and Q3 without notes. Draw the pump diagram from memory.
- **After the timed paper:** compare each answer with Section 3. Mark each missing definition, level, block, arrow, or conclusion.
- **Before the exam:** read `reference/cheatsheet.html` and attempt the recall boxes in Lessons 01, 02, 04, and 06.

## 3. Model answers

### Question 1: Define software and software engineering. Describe Insulin Pump H/W architecture [2 + 2]

#### Part A: Definitions (2 marks)

**Software (Ch1 p. 7):**

Software is **computer programs and associated documentation**. Software products may be developed for a particular customer or for a general market.

**Software engineering (Ch1 pp. 7, 12):**

Software engineering is an **engineering discipline**. It is concerned with **all aspects of software production**. This work runs from the early stages of system specification through to maintaining the system after it goes into use. It uses appropriate theories and methods within organisational and financial constraints. It covers the technical process of development, project management, and the development of tools and methods to support software production.

The four fundamental software engineering activities are software specification, software development, software validation, and software evolution (pp. 7, 14).

#### Part B: Insulin pump H/W architecture (2 marks)

**Purpose and safety (Ch1 p. 37):**

The insulin pump control system collects data from a blood sugar sensor. It calculates the amount of insulin required to be injected from the rate of change of blood sugar levels. It sends signals to a micro-pump to deliver the correct dose of insulin.

It is a safety-critical system. Low blood sugar can lead to brain malfunctioning, coma, and death. High blood sugar can lead to long-term damage to the eyes and kidneys.

**Hardware architecture (Ch1 p. 38):**

Draw the block diagram with these blocks, bands, and connections:

- **Outer bands:** Insulin reservoir at the top and Power supply at the bottom.
- **Inner blocks:** Needle assembly, Pump, Clock, Sensor, Controller, Alarm, Display1, and Display2.
- **Inputs to Controller:** Sensor to Controller and Clock to Controller.
- **Outputs from Controller:** Controller to Pump, Alarm, Display1, and Display2.
- **Pump links:** Needle assembly to Pump, and Pump to the Insulin reservoir.

**Answer text:**

The hardware architecture centres on a Controller. The Sensor collects blood sugar data and sends it to the Controller. The Clock also sends a signal to the Controller. The Controller sends signals to the Pump, Alarm, Display1, and Display2. The Pump connects to the Needle assembly and the Insulin reservoir. The whole hardware set sits inside the Power supply boundary.

**Essential high-level requirements (Ch1 p. 40):**

1. The system shall be available to deliver insulin when required.
2. The system shall perform reliably and deliver the correct amount of insulin to counteract the current level of blood sugar.
3. The system must therefore be designed and implemented to ensure that the system always meets these requirements.

**Exam note:** Page 38 is the hardware architecture. Page 39 is the activity model. The question asks for H/W architecture, so use the page 38 block diagram.

### Question 2: Explain Capability Maturity Model (CMM) in Software Engineering. [3]

**Context (Ch2 pp. 48–49):**

Process improvement means understanding existing processes and changing them to increase product quality or reduce costs and development time. Page 49 gives two approaches: the process maturity approach and the agile approach.

CMM belongs to the process maturity approach. This approach improves process and project management and introduces good software engineering practice. The level of process maturity reflects the extent to which good technical and management practice has been adopted in organisational software development processes.

**Definition:**

The Capability Maturity Model (CMM) is the SEI capability maturity model. It is a process maturity framework with five levels.

**The five levels (Ch2 p. 55):**

| Level | Name | Meaning |
|---:|---|---|
| 1 | Initial | Essentially uncontrolled. |
| 2 | Repeatable | Product management procedures defined and used. |
| 3 | Defined | Process management procedures and strategies defined and used. |
| 4 | Managed | Quality management strategies defined and used. |
| 5 | Optimising | Process improvement strategies defined and used. |

**Purpose and key point (Ch2 p. 58):**

The SEI process maturity framework identifies maturity levels that essentially correspond to the use of good software engineering practice.

**Slide label note:**

- Page 54 ladder: Level 1 Initial, Level 2 Managed, Level 3 Defined, Level 4 Quantitatively managed, Level 5 Optimizing.
- Page 55 list: Level 1 Initial, Level 2 Repeatable, Level 3 Defined, Level 4 Managed, Level 5 Optimising.

For the written answer, use the page 55 list. That slide has the title “The SEI capability maturity model”. If you draw the page 54 ladder, copy its labels.

### Question 3: Briefly discuss on scaling up agile method to large system. [3]

**Definitions (Ch3 p. 46):**

**Scaling up** is concerned with using agile methods for developing large software systems that cannot be developed by a small team.

**Scaling out** is concerned with how agile methods can be introduced across a large organisation with many years of software development experience.

**Why scaling is difficult (Ch3 pp. 45, 47–50):**

Agile methods work well for small co-located teams with informal communication, close customer involvement, and minimal documentation. Large projects break these assumptions in three practical ways:

- Informality conflicts with the legal approach to contract definition used in large companies.
- Agile methods suit new software development more than software maintenance. Most software costs in large companies come from maintaining existing systems.
- Agile methods suit small co-located teams. Much software development uses worldwide distributed teams.

Lack of product documentation, keeping customers involved, and keeping the same team over a long system lifetime add more problems.

**Characteristics of large systems (Ch3 pp. 58–60):**

Large systems are usually collections of separate communicating systems. Separate teams develop each system, often in different places and time zones. They are often brownfield systems that include existing systems. Much development is system configuration rather than original code. External rules and regulations constrain development. Procurement and development take a long time. Many stakeholders have different needs. Page 60 groups six factors: system of systems, brownfield development, diverse stakeholders, prolonged procurement, system configuration, and regulatory constraints.

**Changes needed when scaling up (Ch3 p. 62):**

1. A completely incremental approach to requirements engineering is impossible.
2. There cannot be a single product owner or customer representative.
3. Teams cannot focus only on the code of the system.
4. Cross-team communication mechanisms have to be designed and used.
5. Continuous integration is practically impossible. However, teams must maintain frequent system builds and regular releases.

**Responses (Ch3 p. 63):**

Multi-team Scrum uses four practices:

- **Role replication:** each team has a Product Owner for its work component and a ScrumMaster.
- **Product architects:** each team chooses a product architect. The architects collaborate to design and evolve the overall system architecture.
- **Release alignment:** teams align release dates so that they produce a demonstrable and complete system.
- **Scrum of Scrums:** representatives from each team meet daily to discuss progress and plan work.

**Conclusion (Ch3 p. 66):**

Scaling agile methods for large systems is difficult. Large systems need up-front design and some documentation. Organisational practice may conflict with the informality of agile approaches. Many practical development methods mix plan-based and agile development.

## 4. Final recall list

Close this file and write these items from memory:

1. The exact page 7 definition of software.
2. The exact pages 7 and 12 definition of software engineering.
3. The four fundamental software engineering activities.
4. The purpose and safety reason for the insulin pump.
5. The eight inner blocks, two outer bands, and all connections in the page 38 diagram.
6. The five CMM levels from page 55 with the meaning of each level.
7. The page 58 CMM key point.
8. The page 46 definitions of scaling up and scaling out.
9. The page 62 changes and page 63 Multi-team Scrum practices.
10. The page 66 key conclusion about scaling agile methods.
