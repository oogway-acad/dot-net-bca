# Unit 5: WinForms

## Session 1: Forms and the message loop (5.1)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A {{form}} is a window: a class that inherits from `Form`. A {{control}} is an object on a form, such as a button. A program that waits for events and reacts to them is {{event-driven}}.

**2.** Visual Studio template: **Windows Forms App ({{.NET Framework}})**. Run without the debugger: {{Ctrl+F5}}. F7 shows the {{code}}; Shift+F7 shows the designer.

**3.** A {{partial}} class is one class split over several files. The designer writes the method {{InitializeComponent}} in `GreetForm.Designer.cs`. Do not {{edit}} that file by hand.

**4.** Complete the designer lines for the button.

```csharp
this.btnGreet = {{new System.Windows.Forms.Button()}};
this.btnGreet.Click {{+=}} new System.EventHandler(this.btnGreet_Click);
this.Controls.{{Add}}(this.btnGreet);     // without it: invisible
```

**5.** `Application.Run` starts the {{message loop}}. Windows puts each click or key press as a message in the {{message queue}}. The loop takes the next message only after the handler {{returns}}.

| Criterion | Console application | WinForms application |
|----------------------|------------------------------|------------------------------|
| Who decides the order | The program | {{The user}} |
| `Main` | Contains the work | {{Starts the message loop}} |
| Program ends | When `Main` ends | {{When the main form closes}} |

**6.** A click handler sleeps for 5 seconds. Why does the window freeze, and what should you do?

::: answer 3
The message loop can take the next message (clicks, repaints) only after the handler returns, so for 5 seconds nothing is handled and the window does not repaint. Keep handlers short.
:::

## Session 2: Basic controls and containers (5.2, 5.5)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** All controls inherit from the class {{Control}}. A control {{has the focus}} when it receives what the user types. `Text` is what the user reads; {{(Name)}} is what your code uses.

**2.** Choose the control that makes wrong input impossible.

| Need | Control | Property to set |
|----------------------|------------------------------|------------------------------|
| Number of days, 1 to 31 | {{NumericUpDown}} | `Minimum`, `Maximum` |
| Veg or Non-veg, no typing | {{ComboBox}} | {{DropDownStyle = DropDownList}} |
| A date of birth | {{DateTimePicker}} | `Value` |
| A password | `TextBox` | {{PasswordChar}} |

**3.** `MessBill.Total(26, "Non-veg")` = 26 × {{280}} = {{7280}}. `nudDays.Value` is a {{decimal}}, so cast it to `int`.

**4.** {{Anchor}} keeps a fixed distance to chosen edges; {{Dock}} glues a control to a whole edge. `Fill` takes all the space that is {{left}}.

**5.** A {{GroupBox}} has a caption; a {{Panel}} can scroll with {{AutoScroll}} = true. Disable a container and all its {{children}} follow.

```csharp
private void chkSame_CheckedChanged(object sender, EventArgs e)
{
    grpTemporary.{{Enabled}} = !chkSame.Checked;
}
```

**6.** Why should the calculation be in its own class `MessBill`, not in the click handler?

::: answer 2
It can be tested without a window and reused elsewhere; the handler only reads controls, calls the method and shows the answer.
:::

## Session 3: Menus and toolbars (5.3, 5.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A {{context menu}} opens at the mouse pointer on a right-click. An {{access key}} works with Alt: write {{&File}} for Alt+F. A {{shortcut key}}, such as Ctrl+S, runs a command without opening the menu.

**2.** Old and new classes.

| .NET 1.x class | Replacement since 2.0 |
|------------------------------|------------------------------|
| `MainMenu` | {{MenuStrip}} |
| `ContextMenu` | {{ContextMenuStrip}} |
| `ToolBar` | {{ToolStrip}} |
| `StatusBar` | {{StatusStrip}} |

**3.** A new `ContextMenuStrip` sits in the {{component tray}}. It does nothing until a control's {{ContextMenuStrip}} property points to it. The event {{Opening}} comes just before it appears: the place to grey out items.

**4.** Complete the shared handler code from `EditorForm`.

```csharp
newItem.ShortcutKeys = Keys.Control {{|}} Keys.N;
tools.Items.Add("New", null, {{New_Click}});   // same handler as the menu
```

**5.** Docked controls are placed from the {{last}} added to the first, so the `Fill` text box is added {{first}}.

**6.** Why is a command that exists only in a context menu bad for some users?

::: answer 3
The menu is invisible until the right-click, so a new user may never find the command, and it is hard to reach without a mouse. Put every command in the main menu as well.
:::

## Session 4: Lists, radio buttons, check boxes (5.6, 5.7)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A `ListBox` holds objects in `Items` and shows their {{ToString()}}. `SelectedIndex` is {{-1}} when nothing is selected. Removing items inside `foreach` throws {{InvalidOperationException}}.

**2.** Trace `btnAdd_Click` (loop from the last selected index to the first). Cloud (index 1) and Mobile (index 3) are selected.

| i | index | Moved | lstAll after | lstChosen after |
|------|--------|--------|------------------------|------------------|
| start | {1, 3} | | AI, Cloud, GIS, Mobile | (empty) |
| 1 | {{3}} | {{Mobile}} | {{AI, Cloud, GIS}} | {{Mobile}} |
| 0 | {{1}} | {{Cloud}} | {{AI, GIS}} | {{Mobile, Cloud}} |

**3.** ConcepTest 2: a *forwards* loop on A, B, C, D with B and C selected leaves {{A, C, D}}, because C moved to index 1 after B went.

**4.** A {{RadioButton}} is one choice of a group; a {{CheckBox}} is yes or no by itself. Radio buttons in the same {{container}} form one group.

**5.** `AdmissionFee.Total(day, bus, hostel)`: Morning Rs. 25000, Day Rs. 28000, bus + 4000, hostel + 18000. Day + bus = {{32000}}; then Morning = {{29000}}.

**6.** Why does one click on a radio button raise `CheckedChanged` twice?

::: answer 2
It is raised for every change: once for the button that loses the mark and once for the one that gets it. A shared handler should test `Checked` first.
:::

## Session 5: Graphics (5.8)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** GDI+ is used through the namespace {{System.Drawing}}. A {{Pen}} draws lines and outlines; a {{Brush}} fills areas.

**2.** The origin (0, 0) is the {{top-left}} corner, and *y* grows {{downwards}}.

**3.** Bar chart: 2 pixels per mark, base line y = 230, x = 30 + i × 60, width 40.

| Mark | Height | Top y | Rectangle |
|--------|----------|----------|------------------------------------|
| 80 | 160 | 70 | X=30, Y=70, W=40, H=160 |
| 45 | {{90}} | {{140}} | {{X=90, Y=140, W=40, H=90}} |
| 62 | {{124}} | {{106}} | {{X=150, Y=106, W=40, H=124}} |

**4.** Draw in {{OnPaint}} with `e.Graphics`. When the data changes, call {{Invalidate()}}. A drawing made once with `CreateGraphics()` is {{gone}} after a minimise.

**5.** Pass line at 40 marks: height 40 × 2 = {{80}}, so y = 230 − 80 = {{150}}.

```csharp
g.DrawLine({{Pens.Red}}, 20, 150, 240, 150);
```

**6.** Dispose each `Pen`, `Brush` and `Font` that you create with {{new}}, best with a {{using}} statement. Do not dispose `Pens.Black` or {{e.Graphics}}.

**7.** What goes wrong if `new Pen(...)` in `OnPaint` is never disposed?

::: answer 2
Each repaint holds a Windows resource until the garbage collector happens to free it; after many repaints the program can run out and fail while drawing.
:::

## Session 6: Timer, SDI and MDI (5.9, 5.10)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** The WinForms `Timer` raises the event {{Tick}} every `Interval` {{milliseconds}}. One second is {{1000}}; one minute is {{60000}}. A new timer is off until {{Start()}}.

**2.** `Clock.Format` results.

| Call | Result |
|------------------------------|------------|
| `Clock.Format(120)` | `2:00` |
| `Clock.Format(65)` | {{1:05}} |
| `Clock.Format(9)` | {{0:09}} |

**3.** `QuizForm` stores the {{end time}} and calculates what is left at each tick, so a late tick causes no error. With `Interval = 200` there are {{5}} ticks a second.

**4.** In {{SDI}} each window holds one document. In {{MDI}} one parent contains child windows.

**5.** Complete the MDI code.

```csharp
IsMdiContainer = {{true}};               // in the parent
NoteChild child = new NoteChild();
child.{{MdiParent}} = this;              // before Show
child.{{Show()}};
LayoutMdi(MdiLayout.{{Cascade}});         // one behind another
```

**6.** `ActiveMdiChild` is {{null}} when no child is open. Closing the parent closes {{all children}}.

**7.** SDI or MDI for a hospital that wants a report on one screen and the X-ray on another? Why?

::: answer 2
SDI: MDI children cannot leave the parent window, so they cannot easily be placed on two screens.
:::

## Session 7: Dialog boxes (5.11)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A {{modal}} dialog blocks the other windows: `ShowDialog()`. A {{modeless}} dialog lets the user go on: `Show()`.

| Criterion | Modal | Modeless |
|----------------------|------------------------------|------------------------------|
| Caller's next statement | {{Runs after the dialog closes}} | {{Runs at once}} |
| Result | {{Returns a DialogResult}} | None: properties or events |
| After closing | {{Hidden, not disposed}} | Disposed automatically |

**2.** The X of a modal dialog returns {{DialogResult.Cancel}}. `AcceptButton` connects {{Enter}}; `CancelButton` connects {{Esc}}.

**3.** Complete `btnAdd_Click`.

```csharp
{{using}} (StudentDialog dialog = new StudentDialog())
{
    if (dialog.{{ShowDialog(this)}} == DialogResult.OK)
        lstStudents.Items.Add(dialog.StudentName);
}
```

**4.** `btnHelp_Click` tests `help == null` and also {{IsDisposed}}, so a click opens only {{one}} Help window.

**5.** In `FormClosing`, setting `e.Cancel` to {{true}} keeps the form open.

**6.** The OK button's `DialogResult` is set to `OK` in the designer, and the handler shows "Type a name." and returns. The name is empty. What goes wrong?

::: answer 3
The button has already set the form's result to OK before the handler runs; `return` does not change it, so the dialog closes with an empty name. Leave the button at `None` and set the result in code.
:::

## Session 8: Form inheritance and composite controls (5.12, 5.13)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** {{Form inheritance}} (visual inheritance) derives a form from another form of your own. Controls that derived forms may change need `Modifiers` = {{Protected}}. After changing the base form you must {{build}}.

**2.** Complete the derived form.

```csharp
public partial class SubjectForm : {{EntryForm}}
{
    protected {{override}} bool SaveRecord()
    {
        return txtSubject.Text.Trim() != "";
    }
}
```

**3.** The base form must not be {{abstract}}, because the designer has to create an object of it. Use a {{virtual}} method with a simple default.

**4.** Three kinds of custom control.

| Kind | Base class | Example |
|----------------------|------------------------------|------------------------------|
| Composite | {{UserControl}} | Quantity picker |
| Extended | {{An existing control}} | {{Digits-only box}} |
| Custom-drawn | {{Control}} | Mark bar |

**5.** In `QuantityPicker`, `Quantity = 50` gives {{20}}. The buttons change the {{property}}, not the field, so one place guards the limits and raises {{QuantityChanged}}.

**6.** Why should the inner controls of a user control stay private?

::: answer 2
Otherwise every form depends on the inside of the control, and its parts can never be changed. Offer properties and events instead.
:::

## Session 9: Other custom controls; validation starts (5.13, 5.14)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** `DigitBox` overrides {{OnKeyPress}} and sets `e.Handled = true` to swallow a key. A user can still {{paste}} "abc", so the form must also validate.

**2.** `MarkBar`: a bar 200 pixels wide with mark 65 fills {{130}} pixels. The `Mark` setter calls {{Invalidate()}}.

**3.** {{ErrorProvider}} shows a red icon beside a control. When the user leaves a text box the events come in this order: `Leave`, {{Validating}}, {{Validated}}. Setting `e.Cancel = true` {{refuses}} the value.

**4.** Set {{CausesValidation}} to `false` on the Cancel and Help buttons. The form's property {{AutoValidate}} says what happens after a refusal; {{EnableAllowFocusChange}} lets the user move on.

**5.** Complete the results of `StudentRules`.

| Call | Result |
|------------------------------|------------------------------------|
| `CheckName("  ")` | `Name is required.` |
| `CheckAge("16")` | {{(empty: accepted)}} |
| `CheckAge("15")` | {{Age must be from 16 to 60.}} |
| `CheckAge("1 8")` | {{Age must be a whole number.}} |
| `CheckMobile("981234567")` | {{Mobile must be 10 digits and start with 9.}} |

**6.** Why are the rules in a class of their own and not in the handlers?

::: answer 2
They can be tested without a window and reused on another form or a web page; the handlers stay short.
:::

## Session 10: Validation in use; delegates (5.14, 5.15)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Attack the form: write *accepted* or *refused* first, then test.

| Box | Value | Your prediction | Result |
|--------|------------------|------------------|------------------------|
| Age | `017` | | {{Accepted as 17}} |
| Age | `+18` | | {{Accepted}} |
| Age | `-20` | | {{Refused: range}} |
| Age | `6.5` | | {{Refused: whole number}} |
| Age | `१८` (Devanagari) | | {{Refused: whole number}} |
| Mobile | `8812345678` | | {{Refused}} |

One more value the form should refuse but accepts: {{e.g. the name 123 or the mobile 9000000000}}.

**2.** `SetError(box, "")` {{removes}} the icon. Save must call {{ValidateChildren()}}, because a box that was never {{visited}} was never checked. The `FormClosing` handler sets `e.Cancel` to {{false}} so a wrong box cannot stop closing.

**3.** A {{delegate}} is a type whose objects refer to methods. An {{event}} is a delegate-based member: the {{publisher}} raises it, and subscribers join with `+=`.

**4.** Predict the output of `DelegateDemo` (`StudentPrice` is `p * 90 / 100`, `rule(200)`):

```text
Student: Rs. {{180}}
Staff: Rs. {{200}}
```

**5.** In ConcepTest 3, Save does not call `ValidateChildren()` and the age box was never entered. What happens, and why?

::: answer 2
The record is saved without an age: `Validating` comes only when a control loses the focus, so the age box was never checked.
:::

## Session 11: Events and local exception handling (5.15, 5.16)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** In `StockItem`, `LowStock?.Invoke(...)` calls the subscribers only if the event is not {{null}}. Subscribers run in the {{order}} they were added. `E += A; E += B; E += A; E -= A;` prints {{A B}}.

**2.** Complete the output of `EventDemo`.

```text
Sold 6, left 4
Sold 1, left 3
  Owner: only {{3}} left
  Order: {{7}} packets
Sold 1, left 2
  Order: {{8}} packets
```

**3.** Order of events: a form opens with constructor, {{Load}}, `Activated`, {{Shown}}. One typed key: `KeyDown`, {{KeyPress}}, `KeyUp`. F1 gives no {{KeyPress}}.

**4.** In a shared handler, `(Button)sender` tells {{which button}} was clicked. With `KeyPreview = true` the {{form}} sees most keys first. In VB.NET the keyword {{Handles}} connects a method to an event.

**5.** `MarksFile.Average(new[] { "80", "65", "90" })` = 235 / 3 = {{78.33}}. A line `absent` throws {{FormatException}}; `99999999999` throws {{OverflowException}}. A locked file gives an {{IOException}}.

**6.** Why does `MarksFile` throw instead of showing a message box?

::: answer 2
It does not know who called it or what the user sees; the form catches the exception and decides the message.
:::

## Session 12: Safety net and the Canteen program (5.16)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Two global handlers.

| | `Application.ThreadException` | `AppDomain…UnhandledException` |
|--------------------|------------------------------|------------------------------|
| Covers | {{Exceptions in UI-thread handlers}} | Uncaught, any thread |
| Program goes on? | {{Yes}} | {{No; normally it ends}} |

**2.** Connect the global handlers {{before}} `Application.Run`, because `Run` does not {{return}} until the main form closes. Test with {{Ctrl+F5}}, not F5.

**3.** Recover from expected errors in the {{local}} catch; keep the {{global}} handler for surprises.

**4.** `BillTest`: Tea 20 × 3 and Momo 120 × 2.

| Line | Value |
|------------------------------|------------|
| `Tea x 3 = Rs. 60` | 60 |
| `Momo x 2 = Rs. 240` | {{240}} |
| `Staff:` | {{300}} |
| `Student:` (10% less) | {{270}} |

**5.** Complete `btnAdd_Click`.

```csharp
int i = cboItem.SelectedIndex;
errors.{{SetError}}(cboItem, i < 0 ? "Choose an item." : "");
if (i < 0) return;
lstBill.Items.Add(new {{BillLine}}(cboItem.Text, prices[i], (int)nudQuantity.Value));
```

**6.** Why is `Bill` a separate class from `CanteenForm`?

::: answer 2
It can be tested without a window, as `BillTest` does, and the form only reads controls and shows the result.
:::
