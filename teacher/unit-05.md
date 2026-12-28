# Unit 5: WinForms — Teacher Guide

## At a glance
**Hours:** 12 (twelve 60-minute sessions). Sessions 2, 4, 8, 10 and 12 work best in the lab. The others need a projector with Visual Studio.

**Learning objectives**
1. Explain how a form, its designer file and the message loop work together.
2. Build forms with basic controls, containers, lists, menus and toolbars.
3. Draw with GDI+ and use a timer.
4. Compare SDI with MDI, and modal with modeless dialogs.
5. Reuse interface code by form inheritance and custom controls.
6. Validate input with `ErrorProvider` and the validation events.
7. Explain delegates and events, and write handlers.
8. Judge where exceptions should be handled.

**Hardest ideas**
- **The loop waits for the handler.** A slow handler freezes the window (5.1, Figure 5.3).
- **Drawing is not permanent.** Draw in `OnPaint`, never once in a click handler (5.8, Figure 5.7).
- **A box that was never visited was never validated** (5.14).

## Run this once in the lab before class
The windows were compiled but never opened, so every result below is expected, not observed. [verify] Allow about an hour.

| Form (listing) | Do this | Expect |
|---|---|---|
| `GreetForm` (5.1, 5.2) | Follow the seven steps in 5.1 exactly; press Enter in the text box | Menu names match your Visual Studio; the greeting appears |
| `NoticeForm` (5.6) | Right-click; choose Clear; right-click again | Copy is grey the second time |
| `EditorForm` (5.7) | Type a line; press Ctrl+N | Text not hidden under the toolbar; box empties |
| `ElectiveForm` (5.9) | Select Cloud and Mobile, then Add | Right list: Mobile, Cloud |
| `AdmissionForm` (5.11) | Click Day, then Bus, then Morning | Rs. 28000, 32000, 29000 |
| `ChartForm` (5.13) | Minimise and restore | The chart is still there |
| `QuizForm` (5.15) | Start, then drag the window | The clock counts down from 2:00 |
| `MdiMainForm` (5.16) | Open three notes; Cascade; Tile; close the parent | Children stay inside; all close |
| `StudentsForm` (5.18) | Click Help twice; Add with an empty name; close | One Help window; a warning; "Close the program?" |
| `SubjectForm` (5.20) | Build, open in the designer, run, Save empty | Inherited controls appear; "Not saved. Check the data." |
| `QuantityPicker`, `MarkBar` (5.21, 5.23) | Build; drag from the Toolbox | Picker stops at 1 and 20 |
| `RegisterForm` (5.25) | Type `abc` as age; go to Mobile; Save; Cancel. Open again, type `abc`, click X | Focus moves, icon stays, no save; Cancel and X both close |
| `PinForm` (5.28) | Click four digits; press Esc | Box empties |
| `MarksForm` with `ProgramWithNet` (5.31, 5.32) | Ctrl+F5; open a file with `absent`, then one with `99999999999`. Then put `throw new Exception("test");` first in `btnOpen_Click` | Local message twice; then the global message and a line in `marks-errors.log` in the temp folder |
| `CanteenForm` (5.35) | 3 Tea, 2 Momo; Staff; Remove line; Save | Rs. 270, then 300; total updates; text file written |
| `PatientForm` (Answer Q15; add an empty `ReminderForm`) | Type `abc` as age; click Reminder twice; Save; X | One reminder; no save; the window closes |

`RegisterForm` and `PatientForm` matter most: without their `AutoValidate` setting and `FormClosing` handler the user is locked in. Correct the notes before printing if a result differs.

## Session plan

### Session 1 (60 min): Forms and the message loop (5.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 3 questions in "Before you start" | Before you start |
| 5-10 | The admission desk: why a console program cannot serve the clerk | The big picture, Figure 5.1 |
| 10-25 | Live build of `GreetForm`, all seven steps | 5.1 |
| 25-35 | Open the designer file; match each line to a step | 5.1, Listing 5.2, Figure 5.2 |
| 35-45 | Message loop on the board; then demonstrate a frozen window | 5.1, Figure 5.3 |
| 45-55 | ConcepTest 1: vote, pair discussion, re-vote | 5.1 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min): Basic controls and containers (5.2, 5.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.1 "Check yourself" Q1-Q3 | 5.1 |
| 5-17 | Mini-lecture: `Control`, common properties, choosing a control | 5.2, Figure 5.4 |
| 17-35 | Lab: students build the mess bill | 5.2, Listings 5.4, 5.5 |
| 35-40 | Resize the form: `Anchor` against `Dock` | 5.2 |
| 40-55 | Group box and panel: build `AddressForm`; test that children follow | 5.5, Listing 5.8 |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min): Menus and toolbars (5.3, 5.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.2 "Check yourself" Q1-Q3 | 5.2 |
| 5-15 | Menu words; old and new classes (a common exam point) | 5.3 |
| 15-28 | Demo `NoticeForm`; forget to attach the menu on purpose | 5.3, Listing 5.6 |
| 28-35 | Pairs: 5.3 "Check yourself" | 5.3 |
| 35-50 | Build a MenuStrip and ToolStrip in the designer; one shared handler | 5.4, Figure 5.5, Listing 5.7 |
| 50-55 | 5.4 "Check yourself" Q1 and Q3 | 5.4 |
| 55-60 | Exit ticket, Session 3 | |

### Session 4 (60 min): Lists, radio buttons, check boxes (5.6, 5.7)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: access key or shortcut key? 5.5 "Check yourself" Q1, Q2 | 5.4, 5.5 |
| 5-18 | `ListBox` members; trace the loop of `ElectiveForm` on the board | 5.6, Listing 5.9 |
| 18-26 | ConcepTest 2: vote, pair discussion, re-vote | 5.6 |
| 26-36 | Pairs: "Your turn" (`btnUp`) | 5.6 |
| 36-55 | Lab: `AdmissionForm`; first place all radio buttons without groups and see the fault | 5.7, Figure 5.6 |
| 55-60 | Exit ticket, Session 4 | |

### Session 5 (60 min): Graphics (5.8)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.7 "Check yourself" Q1-Q3 | 5.7 |
| 5-17 | GDI and GDI+, coordinates; students plot (30, 70) on squared paper | 5.8 |
| 17-27 | Draw with `CreateGraphics`, minimise, restore: gone. Why? Replay it on the interactive page "Drawing with Graphics and OnPaint" | 5.8 misconception, Figure 5.7 |
| 27-42 | Calculate the first bar by hand, then run `ChartForm` | 5.8, Listings 5.12, 5.13 |
| 42-50 | Pairs: "Your turn" (pass line) | 5.8 |
| 50-55 | What to dispose: 5.8 "Check yourself" Q3 | 5.8 |
| 55-60 | Exit ticket, Session 5 | |

### Session 6 (60 min): Timer, SDI and MDI (5.9, 5.10)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.8 "Check yourself" Q1, Q2 | 5.8 |
| 5-22 | Timer members; run `QuizForm`; why store the end time? | 5.9, Listing 5.15 |
| 22-30 | Pairs: 5.9 "Check yourself" | 5.9 |
| 30-47 | Build the MDI note program from its four steps | 5.10, Figure 5.8, Listing 5.16 |
| 47-55 | Pairs: SDI or MDI for a clinic, a bank, a photo editor? One reason each | 5.10 |
| 55-60 | Exit ticket, Session 6 | |

### Session 7 (60 min): Dialog boxes (5.11)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.10 "Check yourself" Q1-Q3 | 5.10 |
| 5-18 | Modal and modeless, `DialogResult`; project the interactive page "Modal and modeless dialogs" | 5.11, Figure 5.9 |
| 18-36 | Build `StudentDialog` and `StudentsForm` | 5.11, Listings 5.17, 5.18 |
| 36-42 | Set the OK button's `DialogResult` and find the fault | 5.11 "Check yourself" Q2 |
| 42-55 | Pairs: "Your turn" (`MayClose`) | 5.11 |
| 55-60 | Exit ticket, Session 7 | |

### Session 8 (60 min): Form inheritance and composite controls (5.12, 5.13)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.11 "Check yourself" Q1, Q3 | 5.11 |
| 5-25 | `EntryForm` and `SubjectForm`; change the base, build, look again | 5.12, Figure 5.10 |
| 25-32 | Three kinds of custom control | 5.13, Figure 5.11 |
| 32-55 | Lab: build `QuantityPicker` and drag two onto a form | 5.13, Listing 5.21 |
| 55-60 | Exit ticket, Session 8 | |

### Session 9 (60 min): Other custom controls; validation starts (5.13, 5.14)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.12 "Check yourself" Q1-Q3 | 5.12 |
| 5-20 | `DigitBox` and `MarkBar`; paste letters into `DigitBox` | 5.13, Listings 5.22, 5.23 |
| 20-28 | Pairs: "Your turn" (`UpperBox`) | 5.13 |
| 28-43 | Validation events, `CausesValidation`, `AutoValidate` | 5.14, Figure 5.12 |
| 43-55 | Write `StudentRules` together; students propose limit values | 5.14, Listing 5.24 |
| 55-60 | Exit ticket, Session 9 | |

### Session 10 (60 min): Validation in use; delegates (5.14, 5.15)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.14 "Check yourself" Q1-Q3 | 5.14 |
| 5-25 | Lab activity: "Attack the form" on `RegisterForm` | 5.14, Listing 5.25 |
| 25-33 | ConcepTest 3: vote, pair discussion, re-vote | 5.14 |
| 33-40 | Remove the `AutoValidate` setting and the `FormClosing` handler; feel the trap | 5.14 |
| 40-55 | Delegates: predict, then run `DelegateDemo` | 5.15, Listing 5.26 |
| 55-60 | Exit ticket, Session 10 | |

### Session 11 (60 min): Events and local exception handling (5.15, 5.16)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.15 "Check yourself" Q1, Q3 | 5.15 |
| 5-17 | `EventDemo`: students predict the output; check with the interactive page "Events: who is told, and in what order?" | 5.15, Listing 5.27, Figure 5.13 |
| 17-25 | ConcepTest 4: vote, pair discussion, re-vote | 5.15 |
| 25-40 | Types and order of events; `PinForm`; the VB.NET box | 5.15, Listings 5.28, 5.29 |
| 40-55 | Local handling: `MarksForm` with a good, a wrong and a locked file | 5.16, Listing 5.31 |
| 55-60 | Exit ticket, Session 11 | |

### Session 12 (60 min): Safety net and the Canteen program (5.16)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.16 "Check yourself" Q1, Q2 | 5.16 |
| 5-13 | Global handlers | 5.16, Figure 5.14, Listing 5.32 |
| 13-20 | Logic first: run `BillTest` | 5.16, Listings 5.33, 5.34 |
| 20-50 | Lab: build `CanteenForm`. Order: item, quantity, Add, list; then radio buttons; then menus | 5.16, Listing 5.35 |
| 50-55 | Read case Q15 together; set it as homework | Practice questions |
| 55-60 | Exit ticket, Session 12 | |

Give students the `CanteenForm` controls already placed if typing is slow. Saving and the clock can be homework. Use Q8 to Q14 in tutorials.

## ConcepTests
The wrong options are listed with the belief behind each one. Results 2 and 4 were checked by running the logic as console code; 1 and 3 follow from 5.1 and 5.14.

**ConcepTest 1.** A click handler runs `lblInfo.Text = "Working..."; Thread.Sleep(5000); lblInfo.Text = "Done";`. What does the user see?
A. "Working..." for 5 seconds, then "Done"  B. The old text for 5 seconds, then "Done"  C. "Done" at once  D. An error
**Answer: B.** The paint message waits until the handler returns. A: a new `Text` is painted at once. C: `Sleep` runs beside the handler. D: a blocked window is an exception.

**ConcepTest 2.** A list holds A, B, C, D; B and C are selected. A loop runs *forwards*, `i = 0, 1, 2 …`, and calls `RemoveAt(i)` if item `i` is selected. What stays?
A. A, D  B. A, C, D  C. A, B, D  D. Nothing: an exception
**Answer: B.** When B goes, C moves to index 1, but `i` is already 2. A: positions do not move. C: the first selected item is skipped. D: confuses `for` with `foreach`.

**ConcepTest 3.** In a form like `RegisterForm`, Save does *not* call `ValidateChildren()`. The user fills in the name and mobile, never enters the age box, and clicks Save. What happens?
A. The record is saved without an age  B. The icon appears beside the age  C. The focus jumps to the age box  D. An exception
**Answer: A.** B: `Validating` comes for every box on each click. C: WinForms searches for empty boxes. D: an empty text box is an error in itself.

**ConcepTest 4.** Handlers `A` and `B` print their names. The code runs `E += A; E += B; E += A; E -= A;` and raises `E`. What is printed?
A. `A B`  B. `B`  C. `A B A`  D. `B A`
**Answer: A.** B: `-=` removes all copies. C: `-=` does nothing. D: `-=` removes the first copy; in fact it removes the last one.

## In-class activity
**"Attack the form"** (20 min, Session 10, pairs)

1. (3 min) Each pair predicts *accepted* or *refused* for every row.
2. (9 min) Type each value in `RegisterForm`, leave the box and note the result.
3. (4 min) Find one more value that the form should refuse but accepts.
4. (4 min) Whole class: which control would make the age rows unnecessary?

| Box | Value | Expected result (hide) |
|---|---|---|
| Age | `017` | Accepted as 17 |
| Age | ` 18` (space first) | Accepted |
| Age | `+18` | Accepted |
| Age | `-20` | Refused: range |
| Age | `6.5` | Refused: whole number |
| Age | `61` | Refused: range |
| Age | `१८` (Devanagari digits) | Refused: whole number |
| Mobile | `98123 4567` | Refused |
| Mobile | `8812345678` | Refused |

**Expected output:** the filled table and one extra value, for example the name `123` or the mobile `9000000000`. Step 4: a `NumericUpDown` with limits 16 and 60. The results come from running `StudentRules`; the icons need the lab check above.

## Exit ticket
**Session 1**
1. What does `Application.Run` start? *(the message loop)*
2. Which file must you not edit by hand? *(the `.Designer.cs` file)*

**Session 2**
1. Which property stops typing in a `ComboBox`? *(`DropDownStyle = DropDownList`)*
2. Which container can scroll? *(`Panel`, with `AutoScroll`)*

**Session 3**
1. What replaced `MainMenu`? *(`MenuStrip`)*
2. How do you make the access key Alt+F? *(`&File`)*

**Session 4**
1. What is `SelectedIndex` if nothing is selected? *(-1)*
2. What decides a radio-button group? *(the container)*

**Session 5**
1. Which call asks for a repaint? *(`Invalidate()`)*
2. Do you dispose `Pens.Black`? *(no)*

**Session 6**
1. `Interval` for two seconds? *(2000)*
2. Which property puts a child inside the parent? *(`MdiParent`)*

**Session 7**
1. Which method waits for the user? *(`ShowDialog`)*
2. What does the X of a modal dialog return? *(`DialogResult.Cancel`)*

**Session 8**
1. What must you do after changing a base form? *(build)*
2. Base class of a composite control? *(`UserControl`)*

**Session 9**
1. Which kind of control is `DigitBox`? *(extended)*
2. On which button do you set `CausesValidation` to `false`? *(Cancel or Help)*

**Session 10**
1. Why call `ValidateChildren()` in Save? *(boxes never visited were not checked)*
2. What does a delegate refer to? *(methods)*

**Session 11**
1. What is `sender`? *(the object that raised the event)*
2. Where do you catch an unreadable file? *(in the handler that opens it)*

**Session 12**
1. Which event receives uncaught exceptions on the UI thread? *(`Application.ThreadException`)*
2. Why is `Bill` a separate class? *(it can be tested without a window)*

## Common sticking points
- **"My handler does not run."** Pasting code does not connect it. Open the Events page and choose the handler.
- **Frozen window.** One waiter serves the whole restaurant. While he cooks, nobody is served.
- **y grows downwards.** Think of line numbers on a page: line 10 is below line 1.
- **"The dialog closed, so it is gone."** It is only hidden, which is why its properties can be read; `using` removes it.
- **Delegates.** A delegate is a list of phone numbers; raising the event calls each number in turn.
- **`Timer` is ambiguous.** A `using System.Threading;` in the same file causes it. Write `System.Windows.Forms.Timer`.

## Assignment idea
**Bus ticket counter** (two weeks, individual). The clerk picks a route (Itahari Rs. 400, Dharan Rs. 350), a number of seats and the passenger type, and adds tickets to a list. Students pay 10% less. Include a menu, a context menu to remove a ticket, a dialog for the passenger's name, validation and a save command. Put the fare rule in its own class.

Test values: 3 seats to Itahari, adult → Rs. 1200; 2 seats to Dharan, student → Rs. 630.

| Criterion | Marks |
|---|---|
| Fare class correct for the test values, separate from the form | 2 |
| Suitable controls, menu and context menu with shared handlers | 3 |
| Modal dialog with `DialogResult`, disposed | 2 |
| Validation with `ErrorProvider`; the form can always be closed | 2 |
| File errors caught with a useful message | 1 |
