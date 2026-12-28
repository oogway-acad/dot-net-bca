# Dot Net Programming (BCA478CO)

Notes for final-semester BCA students. Code is C#, with VB.NET beside it in Units 1 and 2, for .NET Framework 4.x and Visual Studio. Unit 7 uses ASP.NET Web Forms.

**Class:** BCA, Year IV, Semester II (8th semester), Purbanchal University  
**Length:** 7 units, 45 theory hours

## Files

| File | For | What it is |
|---|---|---|
| Student Notes: [PDF](<Dot Net Programming - Student Notes.pdf>), [Word](<Dot Net Programming - Student Notes.docx>) | Students | All units, with worked examples and practice questions. |
| Answer Key: [PDF](<Dot Net Programming - Answer Key.pdf>), [Word](<Dot Net Programming - Answer Key.docx>) | Teacher, or students after they try | Answers and marking points for every unit. |
| Teacher Guide: [PDF](<Dot Net Programming - Teacher Guide.pdf>), [Word](<Dot Net Programming - Teacher Guide.docx>) | Teacher only | A plan for each session. |
| [interactive/](<interactive>) | Students and teacher | Pages that open in a web browser and work offline. |

## Giving the notes to students

Share the Student Notes PDF and the whole `interactive` folder together, and keep them side by side. The orange **Interactive** boxes in the notes link to that folder, so the links do not work without it. If a link does not open, open the file named beside it.

## Units and interactive pages

| Unit | Hours | Interactive pages |
|---|---|---|
| 1. Overviews of VB.NET and C#.NET Language | 4 | [Two compilations: MSIL, then JIT](<interactive/jit-compiler.html>) |
| 2. Language Basics | 4 | [String and StringBuilder in memory](<interactive/string-stringbuilder.html>)<br>[Boxing and unboxing in memory](<interactive/boxing-memory.html>) |
| 3. Developing Console Application | 4 | – |
| 4. Essentials of Object-Oriented Programming | 6 | [One checkout, many payments](<interactive/interface-checkout.html>)<br>[Which method runs? virtual, override and new](<interactive/virtual-dispatch.html>) |
| 5. WinForms | 12 | [Drawing with Graphics and OnPaint](<interactive/gdi-paint.html>)<br>[Modal and modeless dialogs](<interactive/modal-modeless.html>)<br>[Events: who is told, and in what order?](<interactive/event-subscribers.html>) |
| 6. Data Access Using ADO.NET | 8 | [RowState: what will Update send?](<interactive/row-states.html>)<br>[DataView: filter, sort, live view](<interactive/dataview-filter-sort.html>) |
| 7. Web Application | 7 | [Postback, ViewState and the page life cycle](<interactive/postback-viewstate.html>)<br>[Cookies and Session: who keeps what?](<interactive/session-cookies.html>)<br>[Client and server validation](<interactive/two-validations.html>) |

## Good to know

- **Try Units 5, 6 and 7 in the lab before class.** Their WinForms, SQL Server and Web Forms programs were compiled but not run, because they need Windows. The teacher guide for each of these units has a "Run this once in the lab before class" list.
- The interactive pages for WinForms, Web Forms and SQL Server are simulations.
- `[verify]` in the notes marks something to confirm. There is one each in Units 1, 3, 5, 6 and 7.

## Changing the notes

Edit the source files, not the Word or PDF files: the next build replaces those.

- `units/unit-NN.md`: the notes and answers for one unit
- `teacher/unit-NN.md`: the teacher guide for one unit
- `course.json`: the course details and settings

Then run these from this folder (the example checks Unit 1):

```bash
python3 units/unit-01.verify.py   # check the examples and answers
python3 ~/.agents/skills/syllabus-to-notes/scripts/check_unit.py course.json 1
python3 ~/.agents/skills/syllabus-to-notes/scripts/build.py course.json
```

These commands need the `syllabus-to-notes` skill, so they work only on a computer that has it.
