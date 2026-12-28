# Unit 5: WinForms — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 5.1 Forms and the message loop | 60 min | Medium | slow handler freezes the window | Explain the loop; Clear button |
| 5.2 Basic controls | 40 min | Easy | `Text` vs `(Name)`; choosing controls | Mess bill, right controls |
| 5.3 Context menus | 30 min | Easy | forgetting to attach the menu | Right-click menu with `Opening` |
| 5.4 MenuStrip and ToolStrip | 30 min | Easy | access key vs shortcut key | Editor: one handler, three ways |
| 5.5 GroupBox and Panel | 20 min | Easy | *over* a group is not *in* it | Address form, one-line disable |
| 5.6 ListBox | 30 min | Medium | removing in a forward loop | Electives with two lists |
| 5.7 RadioButton and CheckBox | 30 min | Easy | the container decides the group | Self-updating admission fee |
| 5.8 Graphics and GDI+ | 60 min | Hard | drawing once is not permanent | Bar chart in `OnPaint` |
| 5.9 Timer | 25 min | Medium | `Interval` is in milliseconds | Quiz countdown from end time |
| 5.10 SDI and MDI | 30 min | Medium | `Show()` alone is not MDI | MDI note program |
| 5.11 Modal and modeless dialogs | 60 min | Medium | reading data after `Show()` | Add-student dialog, `DialogResult` |
| 5.12 Form inheritance | 25 min | Medium | `Modifiers`; rebuilding the base | Base and derived entry forms |
| 5.13 Custom and composite controls | 60 min | Medium | choosing among three kinds | Quantity picker `UserControl` |
| 5.14 Field validation | 60 min | Hard | unvisited boxes are never validated | Register form, `ErrorProvider` |
| 5.15 Delegates and events | 65 min | Hard | what `+=` stores; `sender` | Shared handler, many controls |
| 5.16 Exception handling | 75 min | Medium | local catch vs global net | Canteen billing program |

**Needs from before:** Units 2.8, 3, 4 (`try`, `TryParse`, classes, `override`). **Sets up:** Unit 6 (database forms), Unit 7 (web events, validation).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.1 Forms and the message loop

*60 min · Session 1 · Medium*

::: keyidea
`Application.Run` starts a message loop; the loop turns user actions into events; your code lives in short event handlers.
:::

**Open with.** The admission clerk types a name, picks a programme, ticks "Hostel", and may press Save too early. A console program asks in its own fixed order; a window lets the *user* decide. Then: "Calculator does nothing until you press a key. Who is it waiting for?"

**Board example.** Build `GreetForm` live, all seven steps (Ctrl+Shift+N, Windows Forms App (.NET Framework), rename, Toolbox, F4, double-click the button, Ctrl+F5). Open `GreetForm.Designer.cs` and match each line to a step: `new Button()`, `Click += …`, `Controls.Add`. Draw Figure 5.3: click → Windows → queue → loop → handler → back to the loop.

**Ask the class.**

1. (ConcepTest 1) "A handler sets `"Working..."`, sleeps 5 s, sets `"Done"`. What does the user see?" → **the old text for 5 seconds, then "Done"**. "Working..." means they think `Text` paints at once; the paint message waits for the handler to return.
2. "A student deletes `InitializeComponent();`. It compiles. What appears?" → **an empty window**. Nothing created the controls.
3. "A handler loops for 20 s; the user clicks Exit after 5 s. When does it react?" → **after about 20 seconds**. The click waits in the queue.

::: misconception
"`Designer.cs` is ordinary code, so I may tidy it." The designer rewrites it; changes are lost or the form will not open. Rule for the lab: you write only after `InitializeComponent()`, never in the designer file.
:::

**Check before moving on.** "What does `Application.Run` start, and which file must you not edit?" (the message loop; `.Designer.cs`)

**Assign.**

- **Easy:** Practice Q1, Q2.
- **Core:** Practice Q8: the message loop with a diagram, and why a long `Click` handler freezes the window. *Rubric (5): diagram (2), queue and loop explained (2), freeze explained (1).*
- **Stretch:** The "Your turn": add `btnClear` that empties both boxes and puts the cursor back with `txtName.Focus()`.

**Use.** Notes 5.1, Figures 5.2, 5.3, Listings 5.1–5.3 · Lab: Introduction to IDE; Windows Forms · Exam: Q1, Q2, Q8. Window results not run here [verify].

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.2 Basic controls

*40 min · Session 2 · Easy*

::: keyidea
Choose the control that makes wrong input impossible, and keep calculations out of the form.
:::

**Open with.** A mess manager needs a number of days, a meal plan and a total. Which control suits each? "Nobody can type `abc` into a drop-down list." Show Figure 5.4: every control, even `Form`, *is a* `Control`, so they share `Text`, `Enabled`, `TabIndex`, `Anchor`, `Dock`.

**Board example.** The mess bill: Veg Rs. 220 a day, Non-veg Rs. 280. `MessBill.Total(26, "Non-veg")` = 26 × 280 = **7280**; `(30, "Veg")` = **6600**. The form: `NumericUpDown` 1–31 (no `TryParse` needed), `ComboBox` with `DropDownStyle: DropDownList`, a button, a label. The handler only reads controls, calls `MessBill.Total` and shows the answer. Then resize the form: a text box anchored `Top, Left, Right` grows; `Dock = Fill` takes all the space left.

**Ask the class.**

1. "Which control for a date of birth, one of 77 districts, a password?" → **`DateTimePicker`; `ComboBox` with `DropDownList`; `TextBox` with `PasswordChar`**. A plain text box for all three means they have not linked control choice to preventing errors.
2. "A text box must fill the form below a toolbar at every size: `Anchor` or `Dock`?" → **`Dock = Fill`**.
3. "What is wrong when `cboPlan.SelectedIndex` is −1?" → **nothing is selected**; code using it as an index fails. Select an item in the constructor.

::: misconception
"I set `Text` to change the control's name." `Text` is what the user reads; `(Name)` is what code uses. Make them rename *before* double-clicking, then show the handler still called `button1_Click` when they forget.
:::

**In-class activity (18 min, lab).** Students build the mess bill from Listings 5.4 and 5.5 and check 7280.

**Check before moving on.** "Which property stops typing in a `ComboBox`?" (`DropDownStyle = DropDownList`)

**Assign.**

- **Easy:** 5.2 "Check yourself" Q1–Q3 in writing.
- **Core:** A hostel fee form: months in a `NumericUpDown`, room type in a `DropDownList`, total from a separate static class. *Rubric (5): suitable controls (2), calculation in its own class (2), names with prefixes (1).*
- **Stretch:** Practice Q10 (two text boxes, four operator buttons, wrong input).

**Use.** Notes 5.2, Figure 5.4, Listings 5.4, 5.5 · Lab: controls · Exam: Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.3 Context menus

*30 min · Session 3 · Easy*

::: keyidea
A context menu offers the few commands that fit the thing under the pointer, and it must be attached through the `ContextMenuStrip` property.
:::

**Open with.** "Your program grows to twenty commands. Twenty buttons would fill the window. Where do they go?" Then put the old-and-new table on the board: `MainMenu` → `MenuStrip`, `MenuItem` → `ToolStripMenuItem`, `ContextMenu` → `ContextMenuStrip`, `ToolBar` → `ToolStrip`, `StatusBar` → `StatusStrip` (since .NET 2.0). Old names still appear in books and exams.

**Board example.** Demo `NoticeForm` (Listing 5.6): a label with Copy, a separator, Larger text, Clear. First forget the line `lblNotice.ContextMenuStrip = menu;` and right-click: nothing. Add it. Then show `Opening`: Copy goes grey when the label is empty, because `Clipboard.SetText("")` would throw. Designer steps: drag the strip (it lands in the component tray), type items, double-click each, set the owner's `ContextMenuStrip`.

**Ask the class.**

1. "A book says set the form's `Menu` to a `MainMenu`. What do you use today?" → **`MenuStrip`**. If unsure, return to the table.
2. "Why check the text in `Opening`, not in the constructor?" → **the text changes while the program runs; `Opening` comes each time just before the menu shows**. "Constructor" means they think code runs continuously.
3. "A command exists only in a context menu. Why is that bad?" → **it is invisible until right-click, and hard without a mouse**. Put it in the main menu too.

::: misconception
"Adding a `ContextMenuStrip` to the form is enough." It looks finished in the designer. Have pairs find the property that connects it, and show `SourceControl` when one menu serves several controls.
:::

**Check before moving on.** "What replaced `MainMenu`?" (`MenuStrip`)

**Assign.**

- **Easy:** Practice Q3.
- **Core:** Add a right-click menu to a list box with Remove and Clear; grey out Remove in `Opening` when nothing is selected. *Rubric (5): menu attached (1), handlers work (2), `Opening` enables correctly (2).*
- **Stretch:** One context menu shared by two labels; use `SourceControl` to act on the one right-clicked.

**Use.** Notes 5.3, Listing 5.6 · Lab: Windows Forms; events · Exam: Q3.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.4 MenuStrip and ToolStrip

*30 min · Session 3 · Easy*

::: keyidea
Put every command in the menu, the frequent ones also on the toolbar, and connect them all to one handler.
:::

**Open with.** In Notepad you save by File > Save or Ctrl+S, and many programs add a toolbar button. "Must you write the save code three times?" No.

**Board example.** Draw Figure 5.5 (MenuStrip → File → New (Ctrl+N), separator, Exit; View → Word wrap). In the designer: type `&File`, `&New`, a single `-` for a separator; set `ShortcutKeys`; drag a `ToolStrip`, set `Image` and `ToolTipText`; show **Insert Standard Items** (handlers still to write). Then Listing 5.7: `New_Click` serves the menu item, Ctrl+N and the toolbar button. `Keys.Control | Keys.N` joins two keys. Add the `Fill` text box first, because docked controls are placed from the last added to the first.

**Ask the class.**

1. "Difference between `&New` and `ShortcutKeys = Ctrl+N`?" → **`&New` is an access key: Alt+F, then N; the shortcut runs at once with the menu closed**. Mixing them up is the common exam slip.
2. "The first line of text is hidden under the toolbar. Cause?" → **the controls were added in the wrong order**: the `Fill` box must come first, or **Bring to Front** in the designer.
3. "New should be grey while the box is empty. Which event and property?" → **`TextChanged` of the text box; `Enabled` of the button**.

::: misconception
"`&` in `&File` is decoration." Students delete it as a typo. It creates Alt+F, which people who cannot use a mouse depend on. Write `&&` for a real ampersand.
:::

**Check before moving on.** "How do you make the access key Alt+F?" (`&File`)

**Assign.**

- **Easy:** Practice Q3 again, now with one example from your own editor.
- **Core:** Build the editor: File (New Ctrl+N, Exit), View (Word wrap with `CheckOnClick`), one toolbar button, a status line counting characters. *Rubric (6): menu with access and shortcut keys (2), one shared New handler (2), status count updates (1), text not hidden (1).*
- **Stretch:** Disable New on menu *and* toolbar while the box is empty.

**Use.** Notes 5.4, Figure 5.5, Listing 5.7 · Lab: Windows Forms · Exam: Q3.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.5 GroupBox and Panel

*20 min · Session 2 · Easy*

::: keyidea
A container makes many controls behave as one: they move, hide and become disabled together.
:::

**Open with.** An admission form has forty boxes; the clerk cannot see which address is permanent and which temporary. Paper forms use borders and headings. So do windows.

**Board example.** The comparison: `GroupBox` has a caption and a thin frame, no scrolling; `Panel` has no caption, an optional `BorderStyle`, and scrolls with `AutoScroll = true`. Three reasons to use a container: children act together, child `Location` counts from the container's corner, and each container is a separate radio-button group (5.7). Then build `AddressForm` (Listing 5.8): ticking "Temporary address is the same" runs `grpTemporary.Enabled = !chkSame.Checked;`, one line that disables the whole group, and `ClearBoxes` empties its text boxes. `ClearBoxes` takes a `Control`, so it works for a group box, a panel or the form.

**Ask the class.**

1. "A form with 60 questions is taller than the screen. Which container and property?" → **`Panel` with `AutoScroll = true`**. "GroupBox" means they missed that it cannot scroll.
2. "`ClearBoxes` runs on a group box that holds a panel of text boxes. Are they cleared?" → **No**: `Controls` holds only direct children. It would need to call itself for each child that has children.
3. "Which container has a caption?" → **`GroupBox`**.

::: misconception
"A control lying on top of a group box is inside it." If it was drawn on the form and moved over the frame with the arrow keys, its parent is still the form. Test: move the group box. Whatever stays behind is not inside. Drag it in with the mouse.
:::

**Check before moving on.** "Which container can scroll?" (`Panel`, with `AutoScroll`)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** Build `AddressForm`; test that the temporary group greys and empties when the box is ticked. *Rubric (4): controls really inside the groups (2), one-line disable works (1), boxes cleared (1).*
- **Stretch:** Make `ClearBoxes` call itself, so text boxes inside a panel inside a group are also cleared.

**Use.** Notes 5.5, Listing 5.8 · Lab: controls · Exam: Q4.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.6 ListBox

*30 min · Session 4 · Medium*

::: keyidea
A list box holds *objects* and shows their `ToString()`; always test `SelectedIndex` for −1, and remove from the end to the start.
:::

**Open with.** Eighth-semester students choose electives: see all subjects, move some to "chosen", change their minds. What holds such lists?

**Board example.** Members: `Items.Add/Insert/Remove/RemoveAt/Clear`, `SelectedIndex` (−1 if none), `SelectedItems`, `SelectionMode` (`MultiExtended` with Ctrl and Shift), `Sorted`. Trace `ElectiveForm` (Listing 5.9) with Cloud (index 1) and Mobile (index 3) selected. The loop runs from the last selected index: `i = 1` moves Mobile; Cloud is still at index 1; `i = 0` moves Cloud. AI and GIS stay. The right list shows Mobile, then Cloud. The guard refuses more than 3 electives.

**Ask the class.**

1. (ConcepTest 2) "A, B, C, D; B and C selected; a *forward* loop calls `RemoveAt(i)` for each selected `i`. What stays?" → **A, C, D**. When B goes, C moves to index 1 but `i` is already 2. "A, D" means they think positions do not move.
2. "`MessageBox.Show(lstAll.SelectedItem.ToString())` crashes for a user. Why?" → **nothing was selected, so `SelectedItem` is `null`**.
3. "Every line shows `College.Student`. What was forgotten?" → **override `ToString()` in `Student`** (Unit 4).

::: misconception
"`foreach` over `SelectedItems` with `Items.Remove(o)` removes them all." The loop walks a collection the body is changing, so .NET throws `InvalidOperationException`. Run it once so they see the exception; then write the backwards `for`.
:::

**Check before moving on.** "What is `SelectedIndex` if nothing is selected?" (−1)

**Assign.**

- **Easy:** 5.6 "Check yourself" Q1–Q3.
- **Core:** The "Your turn": `btnUp` moves the selected item of `lstChosen` one line up, doing nothing for −1 or 0. *Rubric (4): guard `i <= 0` (1), remove and insert at `i − 1` (2), item stays selected (1).*
- **Stretch:** Add `btnDown`, with the correct guard for the last item.

**Use.** Notes 5.6, Listing 5.9, ListBox/ComboBox/CheckedListBox table · Lab: controls · Exam: no practice question; use 5.6 "Check yourself".

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.7 RadioButton and CheckBox

*30 min · Session 4 · Easy*

::: keyidea
Radio buttons answer "which one?", and their container defines the group; check boxes answer "yes or no?", each by itself.
:::

**Open with.** "Morning or day shift?" has one answer. "Bus? Hostel?" has two independent answers. The round or square shape tells the user which kind of question it is.

**Board example.** Draw Figure 5.6: `AdmissionForm` → GroupBox Shift (Morning, Day) and GroupBox Payment (Cash, Bank). Without the boxes, choosing Cash would uncheck Morning. Then `AdmissionFee.Total`: morning Rs. 25000, day 28000, bus +4000, hostel +18000. Day + bus = 28000 + 4000 = **32000**; all three = **50000**. One handler, `choice_Changed`, serves `radDay`, `chkBus` and `chkHostel`, so there is no Calculate button to forget. `radMorning` needs no handler: clicking it unchecks `radDay`, which raises `CheckedChanged`.

**Ask the class.**

1. "Three questions, four radio buttons each, all directly on the form. What does the user notice?" → **only one of the twelve can be selected**. Each question needs its own container.
2. "Radio buttons, check boxes or combo box for gender (3 options), favourite sports, one of 40 colleges?" → **radio buttons; check boxes; combo box**.
3. "Why check one radio button of each group at the start?" → **the group always has an answer**, so code needs no "nothing selected" case.

::: misconception
"`CheckedChanged` means the button was selected." It fires for every change: one click in a group fires it twice, once for the button losing the mark. In a shared handler, test `((RadioButton)sender).Checked` before acting.
:::

**In-class activity (19 min, lab).** Build `AdmissionForm`. First place all radio buttons without group boxes and see the fault; then add the groups. Expected: Day, Bus, Morning gives Rs. 28000, 32000, 29000 [verify].

**Check before moving on.** "What decides a radio-button group?" (the container)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** Finish `AdmissionForm` with the fee class kept separate. *Rubric (5): two real groups (2), one shared handler (2), fee class tested (1).*
- **Stretch:** Add a Payment group (Cash, Bank) and prove it is independent of Shift.

**Use.** Notes 5.7, Figure 5.6, Listings 5.10, 5.11 · Lab: controls · Exam: Q4.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.8 Graphics and GDI+

*60 min · Session 5 · Hard*

::: keyidea
Keep the data in fields, draw it in `OnPaint` with `e.Graphics`, call `Invalidate()` when it changes, and dispose what you create.
:::

**Open with.** No control shows a bar chart of five marks in college colours. Draw with `CreateGraphics` in a button handler, minimise, restore: gone [verify]. "Why?" Replay it on the interactive page.

**Board example.** Coordinates: (0, 0) top-left, *y* grows **downwards**; students plot (30, 70) on squared paper. Bar for mark 80, 2 px per mark, base line y = 230: height 80 × 2 = 160; top 230 − 160 = **70**. `BarLayout.GetBars` gives `{X=30,Y=70,Width=40,Height=160}`, then `{X=90,Y=140,…,Height=90}`. Run `ChartForm`: `OnPaint` override, `base.OnPaint(e)`, `using` for the new pen and brush. Draw Figure 5.7: shown/uncovered or `Invalidate()` → paint message → `OnPaint`.

**Ask the class.**

1. "A mark changes from 45 to 70. Which two statements?" → **`marks[1] = 70;` and `Invalidate();`**. Calling `OnPaint` directly means they missed the cycle.
2. "`FillPie(brush, 0, 0, 100, 100, 0, 90)`: top right or bottom right?" → **bottom right**: angles run clockwise from the x-axis, so downwards.
3. "Dispose `Pens.Black`? `e.Graphics`? `new Pen(...)`?" → **no; no; yes**.

::: misconception
"I can draw once in a button handler with `CreateGraphics()`." It appears, so it seems right. Sticking point: y grows downwards like line numbers on a page. Fix: data in a field, `Invalidate()`, draw only in `OnPaint`.
:::

**Check before moving on.** "Which call asks for a repaint?" (`Invalidate()`)

**Assign.**

- **Easy:** Practice Q6, Q7.
- **Core:** Practice Q12: four faults in `MovingForm` (timer not started, no `Invalidate`, `CreateGraphics`, pen not disposed) and the fixed code. *Rubric (5): each fault (1 each), correct code (1).*
- **Stretch:** The "Your turn": a red pass line at 40 marks. (y = 230 − 80 = 150; `Pens.Red` needs no `using`.)

**Use.** Notes 5.8, Figure 5.7, Listings 5.12, 5.13 · Interactive: Drawing with Graphics and OnPaint · Lab: Windows Forms · Exam: Q6, Q7, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.9 Timer

*25 min · Session 6 · Medium*

::: keyidea
A WinForms timer raises `Tick` on the UI thread at about every `Interval` milliseconds; use the clock, not the number of ticks, to measure time.
:::

**Open with.** An online quiz closes after two minutes and shows the seconds. A loop with `Thread.Sleep(1000)` would freeze the window (5.1). "You need someone to knock on the door every second."

**Board example.** Members: `Interval` (ms, default 100), `Start()`/`Stop()` (a new timer is off), `Tick`. The timer is a *component*, in the tray. Run `QuizForm` (Listing 5.15): Start stores `endTime = DateTime.Now.AddMinutes(2)`; each tick computes what is left with `Math.Ceiling`, so a late tick causes no error. `Interval: 200` gives 1000 ÷ 200 = 5 ticks a second. `Clock.Format(65)` = **1:05**. Always write the line that stops the timer. Tick precision is only about 55 ms, and ticks wait while another handler runs.

**Ask the class.**

1. "A label must blink every half second. `Interval` and the one statement?" → **500; `lbl.Visible = !lbl.Visible;`**. "0.5" means they think in seconds.
2. "`Interval = 1000` and another handler takes 4 s. What does the clock show? Is the end still right?" → **it stands still about 4 s, then jumps; the end is right**, because the end time is compared with now.
3. "You set `Interval` and wrote `Tick`, but nothing happens." → **never started, or the handler is not connected**.

::: misconception
"`Interval = 60` means one minute." The unit is the millisecond; one minute is 60 × 1000 = 60000. Sticking point: if `Timer` is ambiguous, a `using System.Threading;` causes it; write `System.Windows.Forms.Timer`.
:::

**Check before moving on.** "`Interval` for two seconds?" (2000)

**Assign.**

- **Easy:** Practice Q5. (About 10000 / 250 = 40 ticks; not exact, so store the start time.)
- **Core:** Build `QuizForm` and add a label that blinks red in the last 10 seconds. *Rubric (5): end time stored (2), timer stopped (1), blink correct (2).*
- **Stretch:** Load 5,000 items 50 per `Tick` into a list with a `ProgressBar` (5000 / 50 = 100 ticks).

**Use.** Notes 5.9, Listings 5.14, 5.15 · Lab: events · Exam: Q5, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.10 SDI and MDI

*30 min · Session 6 · Medium*

::: keyidea
One parent with `IsMdiContainer`, many children with `MdiParent`: choose MDI when users compare many documents of one program.
:::

**Open with.** Notepad shows one document in one window. A bank program may show five customer accounts inside one big window. "Which design should you choose?"

**Board example.** Comparison: SDI, one document per independent window, each with its own menu; MDI, children cannot leave the parent, share its menu, close with it, and are hard to spread over two screens. Draw Figure 5.8 with the four members: `IsMdiContainer`, `MdiParent`, `ActiveMdiChild`, `LayoutMdi`. Build the note program (Listing 5.16) in four steps: parent with `IsMdiContainer = true` (inner area turns dark grey), a `MenuStrip` with File and Window, a child form, and in New: create, set `MdiParent = this` *before* `Show()`. `MdiWindowListItem` lists open notes. Cascade and Tile call `LayoutMdi`.

**Ask the class.**

1. "Why does `CloseNote_Click` test `ActiveMdiChild` for `null`?" → **with no child open, `.Close()` would throw `NullReferenceException`**.
2. "Doctors want the report on one screen, the X-ray on another. SDI or MDI?" → **SDI**: MDI children cannot leave the parent. "MDI" means they think only of "many documents".
3. "Three notes open; the user closes the parent. How many stay?" → **none**.

::: misconception
"`child.Show()` from the main form makes it an MDI child." It opens, but floats on the desktop. Only `MdiParent = this`, on a parent with `IsMdiContainer = true`, puts it inside. `ShowDialog()` does not work for a child.
:::

**In-class activity (8 min, pairs).** SDI or MDI for a clinic, a bank, a photo editor? One reason each.

**Check before moving on.** "Which property puts a child inside the parent?" (`MdiParent`)

**Assign.**

- **Easy:** 5.10 "Check yourself" Q1–Q3 in writing.
- **Core:** Practice Q13: MDI vs SDI, and a parent form with a menu to open, arrange and close the active child. *Rubric (10): definition (2), comparison (3), working code (4), null test (1).*
- **Stretch:** Add a Window > Close all command that closes every child.

**Use.** Notes 5.10, Figure 5.8, Listing 5.16 · Lab: Windows Forms · Exam: Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.11 Modal and modeless dialogs

*60 min · Session 7 · Medium*

::: keyidea
`ShowDialog` waits and returns a `DialogResult`; `Show` returns at once. Dispose modal dialogs with `using`.
:::

**Open with.** Close Word without saving: "Do you want to save?" blocks you. Its Find window lets you keep typing. Both are dialog boxes; project the interactive page.

**Board example.** Table: modal (`ShowDialog`) blocks the program, the next line runs after closing, returns a `DialogResult`, is only hidden so dispose it; modeless (`Show`) returns at once, no result, disposed on close. Set `DialogResult` on a button, or in code after checking data. `AcceptButton`/`CancelButton` give Enter and Esc; the X gives `Cancel`. Build `StudentDialog` and `StudentsForm`: `using (…) if (dialog.ShowDialog(this) == DialogResult.OK) lstStudents.Items.Add(dialog.StudentName);`. Help is modeless, kept in a field with `help == null || help.IsDisposed`. Walk Figure 5.9.

**Ask the class.**

1. "OK has `DialogResult = OK` in the designer *and* the handler checks the name. Name empty: what goes wrong?" → **the dialog closes with `OK` and an empty name after the warning**. Leave the button at `None`.
2. "Why test `IsDisposed` as well as `null`?" → **a closed modeless form is disposed but the field still refers to it**.
3. "Modal or modeless: 'Delete this record?'; a calculator beside a bill?" → **modal; modeless**.

::: misconception
"After `Show()` I can read what the user typed on the next line." `Show()` returns before they type. Sticking point: "the dialog closed, so it is gone": a modal one is only hidden, which is why its properties can still be read; `using` removes it.
:::

**Check before moving on.** "Which method waits for the user, and what does the X of a modal dialog return?" (`ShowDialog`; `DialogResult.Cancel`)

**Assign.**

- **Easy:** Practice Q9.
- **Core:** The "Your turn": `MayClose()` with `YesNoCancel`, asking only if the list holds names; `e.Cancel = !MayClose();`. *Rubric (5): empty list returns true (1), three answers handled (3), handler one line (1).*
- **Stretch:** Make Help a single modeless window that the user can keep open beside the form.

**Use.** Notes 5.11, Figure 5.9, Listings 5.17, 5.18 · Interactive: Modal and modeless dialogs · Lab: Windows Forms · Exam: Q9, Q15.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.12 Form inheritance

*25 min · Session 8 · Medium*

::: keyidea
Put common controls and code in a base form, let derived forms override the steps that differ, and rebuild after every change to the base.
:::

**Open with.** A college program has twelve entry forms, each with a logo, Save, Close and a status line. The principal wants a new logo. "Must you edit twelve forms?" A form is a class, so this is Unit 4 applied to windows.

**Board example.** Draw Figure 5.10: `Form` ← `EntryForm` ← `SubjectForm`, `TeacherForm` (`#` protected, `-` private). Steps: design `EntryForm`; set `Modifiers` to `Protected` on controls that derived forms may change (default `Private`: shown, but locked); **build** (Ctrl+Shift+B); Project > Add New Item > Inherited Form. `EntryForm.btnSave_Click` sets `lblStatus.Text = SaveRecord() ? "Saved." : "Not saved. Check the data."`. `SubjectForm` overrides `SaveRecord` to return `txtSubject.Text.Trim() != ""`. The base handler reaches the derived version: run-time polymorphism (4.4). Change the base, build, look again.

**Ask the class.**

1. "You enlarged the logo in the base, but derived forms show the old size. What did you forget?" → **to build**. The designer uses the compiled base.
2. "`SubjectForm` wants Save to say 'Save subject'. What first?" → **set `btnSave`'s `Modifiers` to `Protected` in `EntryForm`, and build**.
3. "Why is `SaveRecord` `protected`, not `private`?" → **a private method cannot be overridden**; protected still hides it from other classes.

::: misconception
"The base form should be `abstract`." Good class design says so, but the designer must create an object of the base form to show a derived one. Use a `virtual` method with a simple default.
:::

**Check before moving on.** "What must you do after changing a base form?" (build)

**Assign.**

- **Easy:** 5.12 "Check yourself" Q1–Q3.
- **Core:** Build `EntryForm` and `SubjectForm`; then add `TeacherForm` whose `SaveRecord` needs a name and a phone. *Rubric (5): base compiles with protected label (1), both derived forms override (3), status text right (1).*
- **Stretch:** Practice Q15 part (c) only: replace fifteen copied headers with one base form.

**Use.** Notes 5.12, Figure 5.10, Listings 5.19, 5.20 · Lab: Windows Forms · Exam: Q15.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.13 Custom and composite controls

*60 min · Sessions 8–9 · Medium*

::: keyidea
Combine controls with `UserControl`, change one control by inheriting from it, and draw your own from `Control` only when nothing else fits.
:::

**Open with.** Every order form needs a "−, number, +" box. Copy three controls and their code to each form, or build it once and drag it from the Toolbox?

**Board example.** Figure 5.11 as a decision: one existing control almost does it → **extended** (`: TextBox`); several together → **composite** (`: UserControl`); neither → **custom-drawn** (`: Control`, `OnPaint`). `QuantityPicker`: both buttons go through the `Quantity` property, which keeps 1..20 (`Quantity = 50` gives 20), updates the label and raises `QuantityChanged`. Inner controls stay private: encapsulation. Build; it appears at the top of the Toolbox. Then `DigitBox` (`OnKeyPress`, `e.Handled = true`) and `MarkBar` (200 px wide, mark 65 → 200 × 65 / 100 = **130** px filled). Paste "abc" into `DigitBox`: it gets in.

**Ask the class.**

1. "Which kind for a round clock face, a ward-district-province block, a button that asks 'Are you sure?'" → **custom-drawn; composite; extended**.
2. "Why does `btnMore_Click` change `Quantity`, not `quantity`?" → **the property checks limits, updates the label and raises the event**; the field skips all three.
3. "`MarkBar` without `Invalidate()` in `Mark`: what after `Mark = 90`?" → **the old bar stays until Windows repaints for some other reason**.

::: misconception
"Make the inner controls public so the form can use them." It saves a minute, then every form depends on the inside of your control. Offer properties and events instead.
:::

**In-class activity (23 min, lab).** Build `QuantityPicker` and drag two onto a form; check it stops at 1 and 20 [verify].

**Check before moving on.** "Base class of a composite control? Kind of control is `DigitBox`?" (`UserControl`; extended)

**Assign.**

- **Easy:** 5.13 "Check yourself" Q1–Q3.
- **Core:** Practice Q11: compare the three kinds; write the digits-only text box. *Rubric (5): comparison (3), `DigitBox` code (2).*
- **Stretch:** The "Your turn": `UpperBox` with `e.KeyChar = char.ToUpper(e.KeyChar)`, and find the ready-made `CharacterCasing`.

**Use.** Notes 5.13, Figure 5.11, Listings 5.21–5.23 · Lab: controls · Exam: Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.14 Field validation

*60 min · Sessions 9–10 · Hard*

::: keyidea
Check each field in `Validating`, show the result with `ErrorProvider`, and recheck all with `ValidateChildren()` before saving.
:::

**Open with.** The clerk saves age "1 8" and a nine-digit mobile; it gets corrected for months. ASP.NET has validator controls (Unit 7); WinForms has none, so `ErrorProvider` and `Validating` do the job.

**Board example.** Leaving a box: `Leave`, `Validating`, `Validated`; `e.Cancel = true` refuses. Figure 5.12: `CausesValidation` on the *new* control (false on Cancel, Help), then `AutoValidate` (`EnablePreventFocusChange` locks the user in; `EnableAllowFocusChange` lets them move, icon stays). `StudentRules` limit tests: `CheckAge("16")` accepted, `"15"` "from 16 to 60", `"1 8"` "whole number". `Refuse(box, message)` calls `SetError` ("" clears). Save calls `ValidateChildren()`; `FormClosing` sets `e.Cancel = false`.

**Ask the class.**

1. (ConcepTest 3) "Save skips `ValidateChildren()`; age box never entered. Save?" → **saved without an age**. "Icon appears" means they think `Validating` runs on every click.
2. "'abc' in age; Cancel does nothing; `AutoValidate` unchanged. Which property, which control?" → **`CausesValidation` of Cancel is still true**.
3. "`SetError` called only when bad?" → **the icon never goes away**.

::: misconception
"Every box has `Validating`, so Save is safe." An unvisited box was never checked. Remove `AutoValidate` and `FormClosing` once so they feel the trap.
:::

**In-class activity (20 min, pairs, "Attack the form").** Predict, then type: `017`, `+18` accepted; `-20`, `61` refused (range); `6.5`, `१८` refused (whole number); `98123 4567`, `8812345678` refused. Find a bad value accepted (name `123`). Better: `NumericUpDown` 16–60.

**Check before moving on.** "Why `ValidateChildren()` in Save?" (unvisited boxes were not checked)

**Assign.**

- **Easy:** 5.14 "Check yourself" Q1–Q3.
- **Core:** Practice Q14, with a login form. *Rubric (10): purpose (1), events and `e.Cancel` (2), `CausesValidation`/`AutoValidate` (2), `ErrorProvider`/`ValidateChildren` (2), login code (3).*
- **Stretch:** "Your turn": `CheckEmail` (`@` not first, a dot after it) and its handler.

**Use.** Notes 5.14, Figure 5.12, Listings 5.24, 5.25 · Lab: controls and validations · Exam: Q14, Q15.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.15 Delegates and events

*65 min · Sessions 10–11 · Hard*

::: keyidea
An event is a guarded list of methods (a delegate): the publisher raises it, and subscribers join with `+=` and leave with `-=`.
:::

**Open with.** "You have written `btnAdd.Click += …` many times. What does `+=` store, and how can one button tell three methods?" A delegate is a list of phone numbers; raising the event calls each in turn.

**Board example.** `DelegateDemo`: `Print("Student", StudentPrice)` → **Student: Rs. 180**, Staff → **Rs. 200**; the method passed without `()`. `EventDemo` (Listing 5.27), students predict first: `Sell(6)` with no subscriber prints only "Sold 6, left 4" (`?.` skips a `null` event); after two `+=`, `Sell(1)` prints the owner and "Order: 7 packets"; after `-= TellOwner`, only "Order: 8 packets". Subscribers run in the order added. Then `EventHandler(object sender, EventArgs e)`, the event-types table, and orders: form opens constructor, `Load`, `Activated`, `Shown`; a typed key `KeyDown`, `KeyPress`, `KeyUp`; a click `MouseDown`, `Click`, `MouseClick`, `MouseUp`. `PinForm`: one `digit_Click` for all buttons via `(Button)sender`; `KeyPreview` for Esc. Show the VB.NET box: `WithEvents` and `Handles`.

**Ask the class.**

1. (ConcepTest 4) "`E += A; E += B; E += A; E -= A;` then raise. Printed?" → **A B**. "B" means they think `-=` removes all copies; "B A" means the first copy.
2. "`btnSave.Click += btnSave_Click();` fails. Why?" → **the brackets call the method; write the name alone**.
3. "React to F1 in every box: property, event, why not `KeyPress`?" → **`KeyPreview = true`, form `KeyDown`; F1 types no character**.

::: misconception
"My handler runs twice, so Windows sends the click twice." It was connected twice: designer plus your `+=`. Connect each handler in one place.
:::

**Check before moving on.** "What is `sender`?" (the object that raised the event)

**Assign.**

- **Easy:** 5.15 "Check yourself" Q1–Q3.
- **Core:** Practice Q10: calculator, one handler for four buttons, wrong input and division by zero. *Rubric (5): shared handler with `sender` (2), `TryParse` (1), zero handled (1), layout (1).*
- **Stretch:** The "Your turn": shared `box_Enter`/`box_Leave` turning boxes light yellow and back.

**Use.** Notes 5.15, Figure 5.13, Listings 5.26–5.29 · Interactive: Events: who is told, and in what order? · Lab: events and event handling · Exam: Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.16 Exception handling

*75 min · Sessions 11–12 · Medium*

::: keyidea
Catch the expected in the handler and help the user go on; log the unexpected in one global handler.
:::

**Open with.** The pen drive is gone; the program vanishes with two hours of typing. No code of yours sits above a handler: where to catch?

**Board example.** Level 1: `MarksForm`, good, wrong and locked files. `MarksFile.Average` of 80, 65, 90 = 235 / 3 = **78.33**; `"absent"` → `FormatException`; `"99999999999"` → `OverflowException`. The form catches with a filter (`when (ex is FormatException || ex is OverflowException)`), then `IOException`, `UnauthorizedAccessException`; the class throws, the form words the message. Level 2 (Listing 5.32): `ThreadException` (UI handlers, program goes on), `AppDomain.UnhandledException` (any thread, program ends), both *before* `Application.Run`; test with Ctrl+F5. Canteen: `BillTest` first (Tea 3 × 20 = 60, Momo 2 × 120 = 240; staff **300**, student **270**), then build `CanteenForm`.

**Ask the class.**

1. "Why connect global handlers before `Application.Run`?" → **`Run` does not return until the form closes**.
2. "Unit 6's database is sometimes offline: catch where?" → **Save handler**: expected, and only it knows what was saved.
3. "'Coffee' in `cboItem` but not `prices`?" → **`IndexOutOfRangeException`**; keep name and price in one object.

::: misconception
"With `Application.ThreadException` I need no `try`." It cannot know what the user was doing; it only apologises and logs. Recover locally.
:::

**In-class activity (30 min, lab).** Build `CanteenForm`: item, quantity, Add, list; radio buttons; menus. Expect Rs. 270, Staff 300 [verify]. Slow typists get placed controls.

**Check before moving on.** "Event for uncaught UI-thread exceptions? Why a separate `Bill`?" (`Application.ThreadException`; testable without a window)

**Assign.**

- **Easy:** "Your turn": grey out Remove line in `cmsBill_Opening`.
- **Core:** Practice Q15 (clinic case). *Rubric (10): (a) 2, (b) 2, (c) 2, (d) 2, (e) 1, conclusion 1.*
- **Stretch:** Bus ticket counter: Itahari 3 adult seats = Rs. 1200; Dharan 2 student seats = Rs. 630.

**Use.** Notes 5.16, Figure 5.14, Listings 5.30–5.35 · Lab: error handling · Exam: Q15.
