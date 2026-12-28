# Unit 5: WinForms

## Learning objectives
By the end of this unit you will be able to:

1. Explain how a form, its designer file and the message loop work together. *(Understand)*
2. Build forms with basic controls, containers, lists, menus and toolbars in Visual Studio. *(Apply)*
3. Draw on a form with GDI+ and run repeated work with a timer. *(Apply)*
4. Compare SDI with MDI applications and modal with modeless dialog boxes. *(Analyse)*
5. Reuse interface code through form inheritance and custom controls. *(Create)*
6. Validate user input with `ErrorProvider` and the validation events. *(Apply)*
7. Explain delegates and events, and write handlers for mouse, keyboard and form events. *(Apply)*
8. Judge where exceptions should be handled in a WinForms program. *(Evaluate)*

## Before you start
- The `Main` method and building projects in Visual Studio (Unit 3, Sections 3.1 and 3.3).
- Validating text with `TryParse` (Section 3.2); `try`, `catch`, `finally` and `throw` (Section 2.8).
- Classes, properties, inheritance, `virtual` and `override` (Unit 4).

::: check
1. What does `int.TryParse("abc", out n)` return, and does it throw an exception?
2. Class `B` derives from class `A`. What must `A` and `B` write so that `B` can replace the method `Show`?
3. What happens when an exception is thrown and no method on the call path catches it?
:::

## The big picture
At the admission desk of your college, a clerk types a name, picks a programme from a list, ticks "Hostel" and presses Save. She may do these in any order, change her mind, or press Save too early. A console program cannot serve her well: it asks one question after another in its own fixed order.

A window lets the *user* decide what happens next. The program puts boxes, buttons and menus on the screen, then waits and reacts. In this unit you learn to build such programs with Windows Forms. Figure 5.1 shows how the sixteen topics fit together. The last section joins them in one complete program, a canteen billing window.

```mermaid
%% caption: Figure 5.1 — Concept map of Unit 5
mindmap
  root((WinForms))
    Foundation
      5.1 Form and message loop
      5.15 Events
      5.16 Exceptions
    Controls
      5.2 Basic controls
      5.5 Containers
      5.6 ListBox
      5.7 Radio and CheckBox
      5.9 Timer
    Commands
      5.3 Context menus
      5.4 MenuStrip, ToolStrip
    Windows
      5.10 SDI and MDI
      5.11 Dialog boxes
      5.12 Form inheritance
    Going further
      5.8 Graphics
      5.13 Custom controls
      5.14 Validation
```

**About the listings.** Every window listing in this unit was compiled for .NET Framework 4.8, but the windows were not run, because WinForms needs Windows. The sketches show what you should see; compare them with your lab PC. [verify] Classes without a window were run, and their results are real.

## 5.1 Introduction
Open Calculator on your PC. It does nothing until you press a key or click. Who is it waiting for, and how does a click reach the right piece of code?

::: definition
**Windows Forms (WinForms)** is the part of the .NET Framework for building Windows desktop programs with a graphical user interface (GUI). Its classes are in the namespace `System.Windows.Forms`.

A **form** is a window. In code it is a class that inherits from `Form`. A **control** is an object placed on a form that shows something or accepts input, such as a button or a text box.

An **event** is a notification that something has happened, such as a click. An **event handler** is a method that runs when the event happens. A program that waits for events and reacts to them is **event-driven**.
:::

### Your first form, step by step
1. In Visual Studio choose **File > New > Project** (Ctrl+Shift+N). Search for **Windows Forms App (.NET Framework)** and pick the C# version. The template without the words ".NET Framework" is for modern .NET; do not choose it.
2. Name the project `GreetApp`, choose .NET Framework 4.8 (or the newest 4.x version listed) and click **Create**. The **designer**, a drawing board that shows `Form1`, opens.
3. In Solution Explorer right-click `Form1.cs`, choose **Rename**, type `GreetForm.cs` and answer **Yes** to rename the class too.
4. Open the **Toolbox** (Ctrl+Alt+X) and drag two labels, a text box and a button to the form.
5. Click each control and set its properties in the **Properties window** (F4) as in the table below. `(Name)` is the name of the variable in your code.
6. Double-click the button. Visual Studio writes an empty handler, connects it to the event `Click`, and opens the code. Fill it in as in Listing 5.1.
7. Press **Ctrl+F5**. F7 switches from the designer to the code, and Shift+F7 goes back.

| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: Greeting`; `AcceptButton: btnGreet` | |
| Label | lblPrompt | `Text: Your name:` | |
| TextBox | txtName | | |
| Button | btnGreet | `Text: Greet` | Click |
| Label | lblResult | `Text:` (empty) | |

```text
+-- Greeting ------------------- _ [] X +
|  Your name: [ Sita            ]       |
|             [ Greet ]                 |
|  Namaste, Sita!                       |
+---------------------------------------+
```

```csharp
// Listing 5.1 - GreetForm.cs (the half that you write)
using System;
using System.Windows.Forms;

namespace GreetApp
{
    public partial class GreetForm : Form
    {
        public GreetForm()
        {
            InitializeComponent();      // creates the controls
        }

        private void btnGreet_Click(object sender, EventArgs e)
        {
            string name = txtName.Text.Trim();
            if (name == "")
                lblResult.Text = "Please type your name.";
            else
                lblResult.Text = "Namaste, " + name + "!";
        }
    }
}
```

What you should see: type a name and click **Greet**, or press Enter (because of `AcceptButton`), and the greeting appears. Every handler here has two parameters: `sender` is the object that raised the event, and `e` carries details. Section 5.15 uses both.

### What the designer writes
You never wrote `new Button()`. The designer did, in a second file.

::: definition
A **partial class** is one class whose code is split over several files, each marked `partial`. The compiler joins them into one class.

**`InitializeComponent`** is the method, written by the designer, that creates the controls, sets their properties and connects their events.
:::

Expand `GreetForm.cs` in Solution Explorer and open `GreetForm.Designer.cs`. Shortened, it looks like this:

```csharp
// Listing 5.2 - GreetForm.Designer.cs (the half that the designer writes)
namespace GreetApp
{
    partial class GreetForm
    {
        private System.Windows.Forms.Label lblPrompt;
        private System.Windows.Forms.TextBox txtName;
        private System.Windows.Forms.Button btnGreet;
        private System.Windows.Forms.Label lblResult;

        private void InitializeComponent()
        {
            this.lblPrompt = new System.Windows.Forms.Label();
            this.txtName = new System.Windows.Forms.TextBox();
            this.btnGreet = new System.Windows.Forms.Button();
            this.lblResult = new System.Windows.Forms.Label();
            this.lblPrompt.Location = new System.Drawing.Point(12, 15);
            this.lblPrompt.Text = "Your name:";
            this.txtName.Location = new System.Drawing.Point(120, 12);
            this.btnGreet.Location = new System.Drawing.Point(120, 40);
            this.btnGreet.Text = "Greet";
            this.btnGreet.Click += new System.EventHandler(this.btnGreet_Click);
            this.lblResult.Location = new System.Drawing.Point(12, 75);
            this.lblResult.Size = new System.Drawing.Size(250, 23);
            this.AcceptButton = this.btnGreet;
            this.Controls.Add(this.lblPrompt);
            this.Controls.Add(this.txtName);
            this.Controls.Add(this.btnGreet);
            this.Controls.Add(this.lblResult);
            this.Text = "Greeting";
        }
    }
}
```

The line with `+=` connects the event to your method. `Controls.Add` puts each control on the form; without it the control exists but stays invisible. `Location` is measured in **pixels** (screen dots) from the top-left corner. Figure 5.2 shows the two halves becoming one class.

```mermaid
%% caption: Figure 5.2 — Two files, one form class
flowchart LR
  D["Designer window"] -- "generates" --> G["GreetForm.Designer.cs<br/>InitializeComponent"]
  Y["You"] -- "write" --> F["GreetForm.cs<br/>constructor, handlers"]
  G --> C["One class GreetForm"]
  F --> C
```

### Application.Run and the message loop
`Main` is in `Program.cs`, and Visual Studio writes it for you:

```csharp
// Listing 5.3 - Program.cs
using System;
using System.Windows.Forms;

namespace GreetApp
{
    static class Program
    {
        [STAThread]                                 // needed by the clipboard and file dialogs
        static void Main()
        {
            Application.EnableVisualStyles();       // current Windows look
            Application.SetCompatibleTextRenderingDefault(false);
            Application.Run(new GreetForm());       // show the form, then wait
        }
    }
}
```

In a console program `Main` ends after its last statement. Here, `Application.Run` does not return until the form closes. What does it do all that time?

::: definition
Windows reports each key press, mouse action or paint request to a program as a small record, a **message**. Messages wait in a **message queue**. The **message loop**, started by `Application.Run`, takes one message after another and passes it to the right window, which raises the matching event. The thread (line of execution) that runs this loop is the **user interface (UI) thread**.
:::

```mermaid
%% caption: Figure 5.3 — The message loop
flowchart LR
  U["User clicks"] --> W["Windows"]
  W --> Q["Message queue"]
  Q --> L["Message loop<br/>(Application.Run)"]
  L --> H["Event handler runs"]
  H -- "returns" --> L
  L -- "form closed" --> E["Run returns,<br/>Main ends"]
```

Follow Figure 5.3: the loop can take the next message only after your handler *returns*. A handler that works for ten seconds freezes the window for ten seconds. It does not repaint, clicks wait in the queue, and Windows may write "Not Responding" in the title bar. So keep handlers short.

| Criterion | Console application | WinForms application |
|---|---|---|
| Who decides the order | The program | The user |
| Structure | Statements from top to bottom | Many handlers, called by events |
| `Main` | Contains the work | Starts the message loop |
| Program ends | When `Main` ends | When the main form closes |

### How to use the later listings
To save space, later listings leave out the `using` lines and the `namespace` that Visual Studio writes. There are two kinds:

- **Form code**: a table above it lists the controls. Plain caption labels, such as "Fee:", appear only in the sketch. Place them, name them, and create each handler from the **Events** page (lightning icon) of the Properties window. "Click" in the table means the normal name, such as `btnSave_Click`; another name is written after a colon. For the form's own events, the name starts with the form's class name.
- **Class file**: choose **Project > Add Class**, paste the code, and add `using System.Drawing;` and `using System.Windows.Forms;` if it draws or uses forms. No designer is needed.

To start another form, change the name in `Application.Run(new …())`.

::: misconception
**"`Designer.cs` is ordinary code, so I may tidy it by hand."** The designer reads and rewrites this file, so your change can be lost or the form can fail to open. Use the Properties window, and write your own code in the constructor *after* `InitializeComponent()`.
:::

::: keyidea
`Application.Run` starts a message loop; the loop turns user actions into events; your code lives in short event handlers.
:::

::: try
Add a second button, `btnClear` with the text "Clear", to `GreetForm`. It must empty the text box and the result, and put the cursor back in the text box. Start by double-clicking the new button. The method `txtName.Focus()` moves the cursor.
:::

::: check
1. A student deletes the line `InitializeComponent();`. The project still compiles. What appears when it runs, and why?
2. You delete the method `btnGreet_Click` in the code window. Why does the compiler report an error in `GreetForm.Designer.cs`?
3. A handler contains a loop that runs for 20 seconds. The user clicks **Exit** after 5 seconds. When does the program react, and why?
:::

## 5.2 Basic controls
A mess manager needs a number of days, a meal plan and a total. Which control suits each one? The right choice can prevent errors: nobody can type "abc" into a drop-down list.

::: definition
All controls inherit from the class **`Control`**. It gives them common **properties** (such as `Text`), methods (such as `Focus`) and events (such as `Click`). A control **has the focus** when it receives what the user types.
:::

```mermaid
%% caption: Figure 5.4 — Part of the control class hierarchy
flowchart LR
  C["Control"] --> L["Label"]
  C --> BB["ButtonBase"]
  BB --> B["Button"]
  BB --> CB["CheckBox"]
  BB --> RB["RadioButton"]
  C --> TB["TextBoxBase"] --> T["TextBox"]
  C --> LC["ListControl"]
  LC --> LB["ListBox"]
  LC --> CO["ComboBox"]
  C --> SC["ScrollableControl"]
  SC --> P["Panel"]
  SC --> CC["ContainerControl"] --> F["Form"]
```

Figure 5.4 shows inheritance (Unit 4) at work. A `Form` is a control too. Because every control *is a* `Control`, one method can handle any of them.

| Common property | Meaning |
|---|---|
| `Name` | Variable name in code |
| `Text` | Caption or content |
| `Enabled`, `Visible` | Can it be used? Is it shown? |
| `TabIndex` | Order in which the Tab key moves the focus |
| `Location`, `Size` | Position and size in pixels |
| `Font`, `ForeColor`, `BackColor` | Appearance |
| `Anchor`, `Dock` | How it follows when its container is resized |

The table below lists the controls that you will use most. The names begin with a short prefix by custom, so that `txtAge` is clearly a text box.

| Control (prefix) | Use | Key properties | Main event |
|---|---|---|---|
| `Label` (lbl) | Show text | `Text`, `AutoSize` | (rarely used) |
| `TextBox` (txt) | Type text | `Text`, `Multiline`, `MaxLength`, `ReadOnly`, `PasswordChar` | `TextChanged` |
| `Button` (btn) | Start an action | `Text`, `DialogResult` | `Click` |
| `CheckBox` (chk) | Yes or no | `Checked` | `CheckedChanged` |
| `RadioButton` (rad) | One choice of few | `Checked` | `CheckedChanged` |
| `ListBox` (lst) | Choose from a visible list | `Items`, `SelectedIndex`, `SelectedItem` | `SelectedIndexChanged` |
| `ComboBox` (cbo) | Choose from a drop-down list | `Items`, `SelectedIndex`, `DropDownStyle` | `SelectedIndexChanged` |
| `NumericUpDown` (nud) | Whole or decimal number in a range | `Value`, `Minimum`, `Maximum` | `ValueChanged` |
| `DateTimePicker` (dtp) | Date or time | `Value`, `Format` | `ValueChanged` |
| `PictureBox` (pic) | Image | `Image`, `SizeMode` | `Click` |
| `ProgressBar` (prg) | Progress of work | `Value`, `Maximum` | (none needed) |

### Anchor and Dock
**`Anchor`** keeps a control at a fixed distance from the chosen edges of its container. The default is `Top, Left`. A text box anchored `Top, Left, Right` grows wider with the form. **`Dock`** glues a control to a whole edge, or with `Fill` to all the space that is left.

::: {.example title="Mess bill with the right controls"}
Vegetarian meals cost Rs. 220 a day and non-vegetarian meals Rs. 280. The calculation goes in its own class file, away from the form, so that it can be tested and reused:

```csharp
// Listing 5.4 - MessBill.cs (class file)
public static class MessBill
{
    public static int Total(int days, string plan)
    {
        int rate = plan == "Veg" ? 220 : 280;
        return days * rate;
    }
}
```

The calls below were run. By hand, the first is 26 × 280 = 7280.

| Call | Result |
|---|---|
| `MessBill.Total(26, "Non-veg")` | `7280` |
| `MessBill.Total(30, "Veg")` | `6600` |

The form needs four controls that matter in code:

| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: Mess bill` | |
| NumericUpDown | nudDays | `Minimum: 1`; `Maximum: 31` | |
| ComboBox | cboPlan | `DropDownStyle: DropDownList`; `Items: Veg, Non-veg` | |
| Button | btnTotal | `Text: Show total` | Click |
| Label | lblTotal | `Text: Rs. 0` | |

```csharp
// Listing 5.5 - MessForm.cs (form code)
public partial class MessForm : Form
{
    public MessForm()
    {
        InitializeComponent();
        cboPlan.SelectedIndex = 0;              // start with a valid choice
    }

    private void btnTotal_Click(object sender, EventArgs e)
    {
        int days = (int)nudDays.Value;          // Value is a decimal
        lblTotal.Text = "Rs. " + MessBill.Total(days, cboPlan.Text);
    }
}
```

```text
+-- Mess bill ------------ _ [] X +
|  Days: [ 26 |^v]                |
|  Plan: [ Non-veg        |v]     |
|  [ Show total ]   Rs. 7280      |
+---------------------------------+
```

1. `NumericUpDown` accepts only numbers from 1 to 31, so there is no `TryParse`.
2. `DropDownList` lets the user pick but not type, so the plan is always known.
3. The handler only reads controls, calls the method and shows the answer.
:::

::: misconception
**"I should set `Text` to change a control's name."** Both appear at the top of your mind because a new button shows `button1` in each. `Text` is what the user reads; `(Name)` is what your code uses. Set the name *before* you create handlers, or the handler keeps the old name.
:::

::: keyidea
Choose the control that makes wrong input impossible, and keep calculations out of the form.
:::

::: check
1. Which control would you use for (a) a date of birth, (b) one of 77 districts, (c) a password? Name one property you would set for each of (b) and (c).
2. A text box must fill the whole form below a toolbar at every window size. Would you use `Anchor` or `Dock`?
3. What is wrong when `cboPlan.SelectedIndex` is `-1`?
:::

## 5.3 Menu and Context Menus
Your program grows to twenty commands. Twenty buttons would fill the window. Where do the commands go?

::: definition
A **menu** is a list of commands that opens on request. The **menu bar** at the top of a window holds the main menus, such as File and Edit. A **context menu** (or shortcut menu) opens at the mouse pointer when the user right-clicks, and offers commands for the thing under the pointer.

An **access key** is the underlined letter that works with Alt. In `Text` you write `&` before it: `&File` gives Alt+F. A **shortcut key**, such as Ctrl+S, runs a command without opening the menu.
:::

### Old and new menu classes
The first version of the .NET Framework had one set of classes. Version 2.0 (2005) brought a new set, whose names end in *Strip*. Older books, and some exam questions, still use the old names.

| .NET 1.x class | Replacement since 2.0 | Purpose |
|---|---|---|
| `MainMenu` | `MenuStrip` | Menu bar |
| `MenuItem` | `ToolStripMenuItem` | One command |
| `ContextMenu` | `ContextMenuStrip` | Right-click menu |
| `ToolBar` | `ToolStrip` | Row of small buttons |
| `StatusBar` | `StatusStrip` | Line at the bottom |

The old classes still exist in .NET Framework 4.8 so that old programs keep working, but a new project does not normally show them in the Toolbox. The new ones add images, better drawing, and text boxes or drop-down lists inside the bar. Use the new ones.

### Making a context menu
In the designer:

1. Drag a **ContextMenuStrip** from the Toolbox. It appears in the **component tray**, the grey area below the form, because it has no fixed place on the form.
2. Click it and type the items where you see "Type Here".
3. Double-click each item to create its `Click` handler.
4. Select the control that should own the menu and set its property **`ContextMenuStrip`**. Without this step nothing happens on a right-click.

::: {.example title="A notice with a right-click menu"}
This class file does the same in code, so that you can see every object. In `DropDownItems.Add` and `Items.Add`, the three values are the text, an image (`null` for none) and the handler.

```csharp
// Listing 5.6 - NoticeForm.cs (class file)
public class NoticeForm : Form
{
    private Label lblNotice = new Label();
    private ContextMenuStrip menu = new ContextMenuStrip();
    private ToolStripItem copyItem;

    public NoticeForm()
    {
        Text = "Notice";
        lblNotice.Text = "Exam form: last date Friday";
        lblNotice.Dock = DockStyle.Fill;

        copyItem = menu.Items.Add("&Copy", null, Copy_Click);
        menu.Items.Add(new ToolStripSeparator());       // thin line
        menu.Items.Add("&Larger text", null, Larger_Click);
        menu.Items.Add("C&lear", null, Clear_Click);
        menu.Opening += Menu_Opening;

        lblNotice.ContextMenuStrip = menu;              // connect menu and label
        Controls.Add(lblNotice);
    }

    private void Menu_Opening(object sender, System.ComponentModel.CancelEventArgs e)
    {
        copyItem.Enabled = lblNotice.Text != "";        // nothing to copy: grey
    }

    private void Copy_Click(object sender, EventArgs e)
    {
        Clipboard.SetText(lblNotice.Text);
    }

    private void Larger_Click(object sender, EventArgs e)
    {
        lblNotice.Font = new Font(lblNotice.Font.FontFamily, lblNotice.Font.Size + 2);
    }

    private void Clear_Click(object sender, EventArgs e)
    {
        lblNotice.Text = "";
    }
}
```

```text
+-- Notice ---------------- _ [] X +
| Exam form: last date Friday      |
|        +-------------+           |
|        | Copy        |           |
|        |-------------|           |
|        | Larger text |           |
|        | Clear       |           |
|        +-------------+           |
+----------------------------------+
```

1. The event **`Opening`** comes just before the menu appears. It is the place to enable or disable items.
2. After **Clear**, `Clipboard.SetText("")` would throw an exception. The grey item prevents it.
:::

::: misconception
**"Adding a `ContextMenuStrip` to the form is enough."** It looks finished in the designer. But the menu belongs to nothing until some control's `ContextMenuStrip` property points to it. One menu may serve several controls; its property `SourceControl` then tells which one was right-clicked.
:::

::: keyidea
A context menu offers the few commands that fit the thing under the pointer, and it must be attached through the `ContextMenuStrip` property.
:::

::: check
1. A book says: "Set the form's `Menu` property to a `MainMenu` object." Which class would you use today?
2. A command exists only in a context menu. Why is this bad for some users?
3. Why does Listing 5.6 check the text in `Opening` and not in the constructor?
:::

## 5.4 Menu Strip, Toolbar Strip
In Notepad you can save in two ways: File > Save or Ctrl+S. Many programs add a third, a toolbar button. Must you write the save code three times?

::: definition
A **`MenuStrip`** is the menu bar of a form. Its items are `ToolStripMenuItem` objects, and each may hold further items in `DropDownItems`.

A **`ToolStrip`** (toolbar) is a row of small buttons and other items for the most frequent commands. A **`StatusStrip`** is the information line at the bottom edge.
:::

Figure 5.5 shows how the objects of a menu contain one another.

```mermaid
%% caption: Figure 5.5 — Objects inside a MenuStrip
flowchart TB
  M["MenuStrip"] --> F["ToolStripMenuItem: File"]
  M --> V["ToolStripMenuItem: View"]
  F --> N["New (Ctrl+N)"]
  F --> S["ToolStripSeparator"]
  F --> X["Exit"]
  V --> W["Word wrap (checked)"]
```

### Building them in the designer
1. Drag a **MenuStrip** to the form. It docks at the top. Type `&File` in "Type Here", then `&New` below it. Type a single `-` to get a separator line.
2. Select an item and set **ShortcutKeys**, for example Ctrl+N. The key then works, and it is shown beside the text.
3. Drag a **ToolStrip**. Its small drop-down arrow adds a button, label, combo box, text box or separator. Set `Image`, and set `ToolTipText` to explain the picture.
4. For the usual set of commands, click the small arrow at the corner of the strip and choose **Insert Standard Items**. You get the items, but you must still write the handlers.

| Property of an item | Effect |
|---|---|
| `ShortcutKeys` | Runs the command from the keyboard |
| `Enabled` | Grey and unusable when `false` |
| `Checked`, `CheckOnClick` | Tick mark for an on/off setting |
| `DisplayStyle` | Button shows its image, its text or both |

::: {.example title="A small editor with menu, toolbar and status line"}
```csharp
// Listing 5.7 - EditorForm.cs (class file)
public class EditorForm : Form
{
    private TextBox txtNote = new TextBox();
    private ToolStripMenuItem wrapItem = new ToolStripMenuItem("&Word wrap");
    private ToolStripStatusLabel lblCount = new ToolStripStatusLabel("0 characters");

    public EditorForm()
    {
        Text = "Editor";
        txtNote.Multiline = true;
        txtNote.Dock = DockStyle.Fill;
        txtNote.TextChanged += Note_TextChanged;

        ToolStripMenuItem newItem = new ToolStripMenuItem("&New", null, New_Click);
        newItem.ShortcutKeys = Keys.Control | Keys.N;
        ToolStripMenuItem fileMenu = new ToolStripMenuItem("&File");
        fileMenu.DropDownItems.Add(newItem);
        fileMenu.DropDownItems.Add(new ToolStripSeparator());
        fileMenu.DropDownItems.Add("E&xit", null, Exit_Click);

        wrapItem.CheckOnClick = true;
        wrapItem.Checked = true;
        wrapItem.CheckedChanged += Wrap_CheckedChanged;
        ToolStripMenuItem viewMenu = new ToolStripMenuItem("&View");
        viewMenu.DropDownItems.Add(wrapItem);

        MenuStrip menu = new MenuStrip();
        menu.Items.Add(fileMenu);
        menu.Items.Add(viewMenu);

        ToolStrip tools = new ToolStrip();
        tools.Items.Add("New", null, New_Click);        // same handler as the menu

        StatusStrip status = new StatusStrip();
        status.Items.Add(lblCount);

        Controls.Add(txtNote);                          // Fill first, edges after it
        Controls.Add(tools);
        Controls.Add(menu);
        Controls.Add(status);
        MainMenuStrip = menu;
    }

    private void New_Click(object sender, EventArgs e) { txtNote.Clear(); }
    private void Exit_Click(object sender, EventArgs e) { Close(); }

    private void Wrap_CheckedChanged(object sender, EventArgs e)
    {
        txtNote.WordWrap = wrapItem.Checked;
    }

    private void Note_TextChanged(object sender, EventArgs e)
    {
        lblCount.Text = txtNote.TextLength + " characters";
    }
}
```

```text
+-- Editor ------------------ _ [] X +
| File  View                         |
| [New]                              |
|------------------------------------|
| Buy two notebooks                  |
|                                    |
|------------------------------------|
| 17 characters                      |
+------------------------------------+
```

1. `New_Click` serves the menu item, Ctrl+N and the toolbar button. The code exists once.
2. `Keys.Control | Keys.N` joins two keys with the operator `|`.
3. Docked controls are placed from the last one added to the first. So the text box, with `Fill`, is added first and gets the space that is left.
:::

| Criterion | MenuStrip | ToolStrip | ContextMenuStrip |
|---|---|---|---|
| Place | Top of the form | Below the menu, or another edge | At the mouse pointer |
| Holds | All commands | The most frequent commands | Commands for one object |
| Opens by | Click or Alt+letter | Always visible | Right-click |

::: misconception
**"`&` in `&File` is only decoration."** It looks like a typing error, so students delete it. It creates the access key Alt+F, which people who cannot use a mouse depend on. To show a real `&`, write `&&`.
:::

::: keyidea
Put every command in the menu, the frequent ones also on the toolbar, and connect them all to one handler.
:::

::: check
1. What is the difference between writing `&New` and setting `ShortcutKeys` to Ctrl+N?
2. The New button should be grey while the text box is empty. Which event would you handle, and which property would you set?
3. In your editor the first line of text is hidden under the toolbar. What is the likely cause?
:::

## 5.5 Group box and Panel
An admission form has forty boxes. Without structure, the clerk cannot see which address is permanent and which is temporary. Paper forms solve this with borders and headings. So do windows.

::: definition
A **container** is a control that holds other controls, its **child controls**, in its `Controls` collection. A **`GroupBox`** is a container with a thin frame and a caption. A **`Panel`** is a container without a caption; it can scroll and can be shown with or without a border.
:::

| Criterion | GroupBox | Panel |
|---|---|---|
| Caption (`Text` shown) | Yes | No |
| Border | Always a thin frame | `BorderStyle`: `None` (default), `FixedSingle`, `Fixed3D` |
| Scroll bars | No | Yes, with `AutoScroll = true` |
| Typical use | Named group of related fields or radio buttons | Dockable area, long scrolling form, area to show or hide |

Why use a container, apart from looks?

- **They act together.** Hide, move or disable the container, and all its children follow.
- **Positions are relative.** The `Location` of a child counts from the corner of its container, not of the form.
- **They separate radio buttons** into independent groups (Section 5.7).

In the designer, put the container on the form first and then drag controls *into* it. To test, move the container: its children must move with it.

::: {.example title="Permanent and temporary address"}
If both addresses are the same, the second group is not needed.

| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: Addresses` | |
| GroupBox | grpPermanent | `Text: Permanent address` | |
| CheckBox | chkSame | `Text: Temporary address is the same` | CheckedChanged |
| GroupBox | grpTemporary | `Text: Temporary address` | |

Each group box also holds text boxes for district and ward; the code does not need their names.

```csharp
// Listing 5.8 - AddressForm.cs (form code)
public partial class AddressForm : Form
{
    public AddressForm()
    {
        InitializeComponent();
    }

    private void chkSame_CheckedChanged(object sender, EventArgs e)
    {
        grpTemporary.Enabled = !chkSame.Checked;    // all children follow
        if (chkSame.Checked)
            ClearBoxes(grpTemporary);
    }

    private static void ClearBoxes(Control container)
    {
        foreach (Control c in container.Controls)
        {
            if (c is TextBox)
                c.Text = "";
        }
    }
}
```

```text
+-- Addresses ------------------------- _ [] X +
| +- Permanent address ----------------------+ |
| | District: [ Morang    ]  Ward: [ 5     ] | |
| +------------------------------------------+ |
| [x] Temporary address is the same            |
| +- Temporary address ----------- (grey) ---+ |
| | District: [           ]  Ward: [       ] | |
| +------------------------------------------+ |
+----------------------------------------------+
```

1. One line disables the whole group.
2. `ClearBoxes` takes a `Control`, so it works for a group box, a panel or the form. Labels are skipped by the test `c is TextBox`.
:::

Other containers arrange their children for you: `FlowLayoutPanel` (one after another, like text), `TableLayoutPanel` (rows and columns), `TabControl` (pages) and `SplitContainer` (two areas with a movable bar).

::: misconception
**"A control that lies on top of a group box is inside it."** On the screen it looks the same. But if you drew the control on the form and moved it over the frame with the arrow keys, its parent is still the form. Then it does not follow the group. Drag it with the mouse into the group box; the group box then becomes its parent.
:::

::: keyidea
A container makes many controls behave as one: they move, hide and become disabled together.
:::

::: check
1. A form with 60 questions is taller than the screen. Which container and property solve this?
2. `ClearBoxes` is called for a group box that holds a panel with text boxes. Are those text boxes cleared? Explain.
:::

## 5.6 ListBox
Students of the eighth semester choose electives. They must see all subjects, move some to "chosen" and change their minds. What holds such lists?

::: definition
A **`ListBox`** is a control that shows a list of items, several at a time, from which the user selects one or more. The items are objects in its collection **`Items`**; for each one the list shows the result of `ToString()`.
:::

| Member | Meaning |
|---|---|
| `Items.Add(x)`, `Items.Insert(i, x)` | Add at the end, or at position `i` |
| `Items.Remove(x)`, `Items.RemoveAt(i)`, `Items.Clear()` | Remove one item or all |
| `Items.Count`, `Items.Contains(x)` | Number of items; is it there? |
| `SelectedIndex` | Position of the selected item, from 0; **-1** if none |
| `SelectedItem`, `SelectedItems` | The selected object; all selected objects |
| `SelectionMode` | `One` (default), `MultiSimple`, `MultiExtended` (with Ctrl and Shift), `None` |
| `Sorted` | Keeps the items in alphabetical order |
| `SelectedIndexChanged`, `DoubleClick` | Useful events |

In the designer, type fixed items in the property `Items`, one per line. Items that change come from code.

::: {.example title="Choosing electives with two lists"}
| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: Electives` | |
| ListBox | lstAll | `Items: AI, Cloud, GIS, Mobile`; `SelectionMode: MultiExtended` | |
| ListBox | lstChosen | | DoubleClick |
| Button | btnAdd | `Text: Add >` | Click |
| Label | lblInfo | `Text: Choose up to 3` | |

```csharp
// Listing 5.9 - ElectiveForm.cs (form code)
public partial class ElectiveForm : Form
{
    public ElectiveForm()
    {
        InitializeComponent();
    }

    private void btnAdd_Click(object sender, EventArgs e)
    {
        if (lstAll.SelectedItems.Count == 0)
        {
            lblInfo.Text = "Select a subject first.";
            return;
        }
        if (lstChosen.Items.Count + lstAll.SelectedItems.Count > 3)
        {
            lblInfo.Text = "Only 3 electives are allowed.";
            return;
        }
        // from the last to the first: removing does not shift what is still to come
        for (int i = lstAll.SelectedIndices.Count - 1; i >= 0; i--)
        {
            int index = lstAll.SelectedIndices[i];
            lstChosen.Items.Add(lstAll.Items[index]);
            lstAll.Items.RemoveAt(index);
        }
        lblInfo.Text = lstChosen.Items.Count + " of 3 chosen";
    }

    private void lstChosen_DoubleClick(object sender, EventArgs e)
    {
        if (lstChosen.SelectedItem == null) return;     // clicked on empty space
        lstAll.Items.Add(lstChosen.SelectedItem);
        lstChosen.Items.RemoveAt(lstChosen.SelectedIndex);
        lblInfo.Text = lstChosen.Items.Count + " of 3 chosen";
    }
}
```

```text
+-- Electives --------------------- _ [] X +
| +---------+              +---------+     |
| | AI      |              | Mobile  |     |
| | GIS     |   [ Add > ]  | Cloud   |     |
| |         |              |         |     |
| +---------+              +---------+     |
| 2 of 3 chosen                            |
+------------------------------------------+
```

Trace the loop when *Cloud* (index 1) and *Mobile* (index 3) are selected:

1. `i = 1`: index 3, Mobile, is copied and removed. Cloud is still at index 1.
2. `i = 0`: index 1, Cloud, is copied and removed. *AI* and *GIS* stay.

The window above shows exactly this state: Mobile was added first.
:::

| Criterion | ListBox | ComboBox | CheckedListBox |
|---|---|---|---|
| Space | Several lines | One line until opened | Several lines |
| Several choices | Yes, with `SelectionMode` | No | Yes, by ticking |
| User can type | No | Yes, unless `DropDownList` | No |

::: misconception
**"`foreach (object o in lstAll.SelectedItems) lstAll.Items.Remove(o);` removes all selected items."** It reads like English. But the loop walks through a collection that the body is changing, and .NET throws an `InvalidOperationException`. Use a `for` loop from the last index to the first.
:::

::: keyidea
A list box holds *objects* and shows their `ToString()`; always test `SelectedIndex` for -1, and remove from the end to the start.
:::

::: try
Add a button `btnUp` that moves the selected item of `lstChosen` one line up. It must do nothing when no item, or the first item, is selected. Start like this:

```text
int i = lstChosen.SelectedIndex;
if (i <= 0) return;
...
```
:::

::: check
1. `MessageBox.Show(lstAll.SelectedItem.ToString())` works on your PC and crashes for a user. Why?
2. You add objects of your class `Student` to a list box, and every line shows `College.Student`. What did you forget (Unit 4)?
3. A form must let the user choose one of 77 districts in little space. Which control from the last table fits?
:::

## 5.7 RadioButton and CheckBox
"Morning or day shift?" has one answer. "Bus? Hostel?" has two independent answers. The shape of the control tells the user which kind of question it is.

::: definition
A **`RadioButton`** (round) is one option of a group in which only one can be selected. A **`CheckBox`** (square) is an independent yes/no choice. Both have the property **`Checked`** and the event **`CheckedChanged`**.
:::

| Criterion | RadioButton | CheckBox |
|---|---|---|
| Choices at one time | One of the group | Any number, even none |
| Click on a checked one | Stays checked | Becomes unchecked |
| Grouping | By container | None |
| Third state | No | Yes: `ThreeState = true`, read `CheckState` |

### How radio buttons form groups
When you check a radio button, WinForms unchecks the other radio buttons **in the same container**. So two questions on one form need two containers, as in Figure 5.6.

```mermaid
%% caption: Figure 5.6 — Two independent groups of radio buttons
flowchart TB
  F["AdmissionForm"] --> G1["GroupBox: Shift"]
  F --> G2["GroupBox: Payment"]
  G1 --> A["Morning"]
  G1 --> B["Day"]
  G2 --> C["Cash"]
  G2 --> D["Bank"]
```

Without the group boxes, all four would be one group, and choosing *Cash* would uncheck *Morning*.

::: {.example title="Admission fee that updates itself"}
```csharp
// Listing 5.10 - AdmissionFee.cs (class file)
public static class AdmissionFee
{
    public static int Total(bool day, bool bus, bool hostel)
    {
        int total = day ? 28000 : 25000;
        if (bus) total += 4000;
        if (hostel) total += 18000;
        return total;
    }
}
```

| Call | Result |
|---|---|
| `AdmissionFee.Total(false, false, false)` | `25000` |
| `AdmissionFee.Total(true, true, false)` | `32000` |
| `AdmissionFee.Total(true, true, true)` | `50000` |

By hand, the second is 28000 + 4000 = 32000.

| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: Admission` | |
| RadioButton in group Shift | radMorning | `Text: Morning`; `Checked: True` | |
| RadioButton in group Shift | radDay | `Text: Day` | CheckedChanged: choice_Changed |
| CheckBox | chkBus | `Text: College bus` | CheckedChanged: choice_Changed |
| CheckBox | chkHostel | `Text: Hostel` | CheckedChanged: choice_Changed |
| Label | lblFee | `Text: Rs. 25000` | |

```csharp
// Listing 5.11 - AdmissionForm.cs (form code)
public partial class AdmissionForm : Form
{
    public AdmissionForm()
    {
        InitializeComponent();
    }

    private void choice_Changed(object sender, EventArgs e)
    {
        int fee = AdmissionFee.Total(radDay.Checked, chkBus.Checked, chkHostel.Checked);
        lblFee.Text = "Rs. " + fee;
    }
}
```

```text
+-- Admission ------------ _ [] X +
| +- Shift ---------------------+ |
| | ( ) Morning    (o) Day      | |
| +-----------------------------+ |
| [x] College bus   [ ] Hostel    |
| Fee: Rs. 32000                  |
+---------------------------------+
```

1. One handler serves three controls, so there is no Calculate button to forget.
2. `radMorning` needs no handler. When the user clicks it, `radDay` becomes unchecked, and that also raises `CheckedChanged`.
:::

::: misconception
**"`CheckedChanged` means that the button was selected."** The name suggests it. In fact it is raised for every change. One click in a group raises it twice: once for the button that loses the mark and once for the one that gets it. In a shared handler, test `((RadioButton)sender).Checked` before acting.
:::

::: keyidea
Radio buttons answer "which one?", and their container defines the group; check boxes answer "yes or no?", each by itself.
:::

::: check
1. A form has three questions, each with four radio buttons, all placed directly on the form. What will the user notice?
2. Would you use radio buttons, check boxes or a combo box for (a) gender with three options, (b) favourite sports, (c) one of 40 colleges?
3. Why should one radio button of each group be checked at the start?
:::

## 5.8 Graphics and GDI
No ready-made control shows a bar chart of five marks in your college colours. You must draw it. But if you draw once and another window covers yours, will the drawing still be there?

::: definition
**GDI** (Graphics Device Interface) is the older part of Windows that draws lines, shapes and text on screens and printers. **GDI+** is its successor, with smooth edges, transparency, gradients and image formats. The namespace **`System.Drawing`** gives .NET programs access to GDI+.

A **`Graphics`** object is the drawing surface together with its drawing methods. A **`Pen`** draws lines and outlines; a **`Brush`** fills areas.
:::

| Criterion | GDI | GDI+ |
|---|---|---|
| Use in WinForms | `TextRenderer`, and inside many standard controls | `Graphics`, `Pen`, `Brush`, `Font`, `Image` |
| Style of work | Select a pen into a device context (Windows' record of the drawing surface), then draw | Pass the pen to each drawing method |
| Smooth edges, transparency | Very limited | Built in |
| Written in C# as | Calls to Windows functions | Ordinary .NET classes |

### Coordinates and methods
The origin (0, 0) is the **top-left** corner of the drawing area. *x* grows to the right and *y* grows **downwards**, unlike in mathematics.

| Method of `Graphics` | Draws |
|---|---|
| `DrawLine(pen, x1, y1, x2, y2)` | Line |
| `DrawRectangle(pen, x, y, width, height)` | Outline of a rectangle |
| `FillRectangle(brush, x, y, width, height)` | Filled rectangle |
| `DrawEllipse(pen, x, y, width, height)` | Ellipse inside that rectangle; a circle if width = height |
| `FillPie(brush, x, y, w, h, start, sweep)` | Slice; angles in degrees, clockwise from the x-axis |
| `DrawString(text, font, brush, x, y)` | Text |

### OnPaint: draw when Windows asks
A window does not normally remember its picture. When it is shown, uncovered or enlarged, Windows may ask it to paint again. WinForms then calls the method **`OnPaint`** of the form, which raises the event `Paint`. So put the drawing code there, and it runs each time it is needed. To ask for a repaint because your *data* changed, call **`Invalidate()`**. Figure 5.7 shows the cycle.

```mermaid
%% caption: Figure 5.7 — The painting cycle
flowchart LR
  A["Window shown<br/>or uncovered"] --> M["Paint message"]
  B["Your code calls<br/>Invalidate()"] --> M
  M --> P["OnPaint(e)"]
  P --> D["Draw with<br/>e.Graphics"]
  D --> W["Wait for the<br/>next request"]
  W --> M
```

### Disposing
Pens, brushes and fonts use Windows resources that the garbage collector does not watch well. A program that makes a new pen at every repaint and never frees it can run out of them.

::: definition
To **dispose** an object means to call its `Dispose` method, which frees its system resources at once. The C# **`using` statement** does this for you: the object is disposed at the end of the block, even after an exception.
:::

- Dispose each `Pen`, `Brush` and `Font` that *you* create with `new`.
- Do not dispose the ready-made ones, such as `Pens.Black` and `Brushes.Green`.
- Do not dispose `e.Graphics`; WinForms owns it. (A `Graphics` object that you get from `CreateGraphics()` is yours, and you must dispose it.)

::: {.example title="Bar chart of marks"}
Each mark is 2 pixels high. The base line is at y = 230. For the first mark, 80:

1. Height: 80 × 2 = 160 pixels.
2. Top edge: y grows downwards, so *subtract*: 230 - 160 = 70.

The class below does this for all bars. Keep such arithmetic apart from the drawing, so that it can be tested.

```csharp
// Listing 5.12 - BarLayout.cs (class file)
public static class BarLayout
{
    public static Rectangle[] GetBars(int[] marks, int left, int baseY)
    {
        Rectangle[] bars = new Rectangle[marks.Length];
        for (int i = 0; i < marks.Length; i++)
        {
            int height = marks[i] * 2;
            bars[i] = new Rectangle(left + i * 60, baseY - height, 40, height);
        }
        return bars;
    }
}
```

| Call | Result |
|---|---|
| `BarLayout.GetBars(new[] { 80, 45, 62 }, 30, 230)[0]` | `{X=30,Y=70,Width=40,Height=160}` |
| `BarLayout.GetBars(new[] { 80, 45, 62 }, 30, 230)[1]` | `{X=90,Y=140,Width=40,Height=90}` |
| `BarLayout.GetBars(new[] { 80, 45, 62 }, 30, 230)[2]` | `{X=150,Y=106,Width=40,Height=124}` |

```csharp
// Listing 5.13 - ChartForm.cs (class file)
public class ChartForm : Form
{
    private int[] marks = { 80, 45, 62 };

    public ChartForm()
    {
        Text = "Marks";
        ClientSize = new Size(260, 260);       // inner area, without title bar
    }

    protected override void OnPaint(PaintEventArgs e)
    {
        base.OnPaint(e);                       // keeps the Paint event working
        Graphics g = e.Graphics;
        Rectangle[] bars = BarLayout.GetBars(marks, 30, 230);
        using (Pen axis = new Pen(Color.Black, 2))
        using (Brush fill = new SolidBrush(Color.SteelBlue))
        {
            g.DrawLine(axis, 20, 230, 240, 230);
            for (int i = 0; i < bars.Length; i++)
            {
                g.FillRectangle(fill, bars[i]);
                g.DrawString(marks[i].ToString(), Font, Brushes.Black,
                             bars[i].X + 8, bars[i].Y - 18);
            }
        }                                      // axis and fill are disposed here
    }
}
```

```text
+-- Marks ------------ _ [] X +
|    80                       |
|   ####                62    |
|   ####               ####   |
|   ####       45      ####   |
|   ####      ####     ####   |
|   ####      ####     ####   |
|  -------------------------  |
+-----------------------------+
```
:::

::: {.interactive file="gdi-paint.html"}
Type the marks `80, 70, 62` and press "Change the field". Predict: is the second bar taller now? Then press `Invalidate()`. After that, draw something with `CreateGraphics()`, minimise the window and look again.
:::

::: misconception
**"I can draw once in a button handler with `CreateGraphics()`."** The drawing appears, so the code seems right. Minimise and restore the window, and it is gone, because `OnPaint` knows nothing about it. Store the data in a field, call `Invalidate()`, and draw in `OnPaint`.
:::

::: keyidea
Keep the data in fields, draw it in `OnPaint` with `e.Graphics`, call `Invalidate()` when it changes, and dispose what you create.
:::

::: try
Add a red pass line to the chart at 40 marks, from x = 20 to x = 240. First find its y: the height is 40 × 2 = … pixels, so y = 230 - … . Then write the `DrawLine` call. Which red pen needs no `using`?
:::

::: check
1. A mark changes from 45 to 70. Which two statements make the chart show it?
2. Where does `FillPie(brush, 0, 0, 100, 100, 0, 90)` place its slice: top right or bottom right? Why?
3. What goes wrong over time if `new Pen(...)` in `OnPaint` is never disposed?
:::

## 5.9 Timer
An online quiz must close after two minutes, and the screen must show the seconds. A loop with `Thread.Sleep(1000)` (stop this thread for 1000 ms) would freeze the window (Section 5.1). You need someone to knock on the door every second.

::: definition
The **`Timer`** component (`System.Windows.Forms.Timer`) raises its event **`Tick`** again and again after a set time. A **component** is an object like a control, but with nothing to show at run time; it sits in the component tray.
:::

| Member | Meaning |
|---|---|
| `Interval` | Time between ticks in **milliseconds**; default 100; 1000 = 1 second |
| `Start()` / `Enabled = true` | Starts it; a new timer is off |
| `Stop()` / `Enabled = false` | Stops it |
| `Tick` | Event raised after each interval |

`Tick` arrives through the message loop, so its handler runs on the UI thread and may change controls freely. It is also the weakness: while another handler runs, ticks wait. The timer is not exact (Microsoft states a precision of about 55 ms), so do not measure time by counting ticks.

::: {.example title="Quiz countdown"}
```csharp
// Listing 5.14 - Clock.cs (class file)
public static class Clock
{
    public static string Format(int seconds)       // 65 becomes 1:05
    {
        return seconds / 60 + ":" + (seconds % 60).ToString("00");
    }
}
```

| Call | Result |
|---|---|
| `Clock.Format(120)` | `2:00` |
| `Clock.Format(65)` | `1:05` |
| `Clock.Format(9)` | `0:09` |

| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: Quiz` | |
| Label | lblTime | `Text: 2:00` | |
| Button | btnStart | `Text: Start` | Click |
| Timer | tmrQuiz | `Interval: 200` | Tick |

```csharp
// Listing 5.15 - QuizForm.cs (form code)
public partial class QuizForm : Form
{
    private DateTime endTime;

    public QuizForm()
    {
        InitializeComponent();
    }

    private void btnStart_Click(object sender, EventArgs e)
    {
        endTime = DateTime.Now.AddMinutes(2);
        btnStart.Enabled = false;
        tmrQuiz.Start();
    }

    private void tmrQuiz_Tick(object sender, EventArgs e)
    {
        int left = (int)Math.Ceiling((endTime - DateTime.Now).TotalSeconds);
        if (left <= 0)
        {
            tmrQuiz.Stop();
            lblTime.Text = "Time is up";
            btnStart.Enabled = true;
            return;
        }
        lblTime.Text = Clock.Format(left);
    }
}
```

```text
+-- Quiz -------- _ [] X +
|         1:05           |
|       [ Start ] (grey) |
+------------------------+
```

1. Pressing Start stores the *end time*. Each tick calculates what is left, so a late tick causes no error.
2. Five ticks a second (1000 ÷ 200 = 5) keep the display smooth. `Math.Ceiling` rounds up.
3. Always write the line that stops the timer.
:::

The .NET Framework has other timers. `System.Timers.Timer` and `System.Threading.Timer` can run their code on another thread and suit services without a window. A control may be changed only from the UI thread, so in a form use the WinForms timer.

A timer also helps with long work. Do not load 5,000 records in one handler; load 50 in each `Tick` and stop the timer at the end. Between two ticks the message loop can handle clicks and repaint the window. If one single step is slow, use `async`/`await` (Section 3.1) or the component `BackgroundWorker`; they do the waiting or the work without blocking the UI thread.

::: misconception
**"`Interval = 60` means one minute."** People think in seconds. The unit is the millisecond: 60 gives many ticks each second. One minute is 60 × 1000 = 60000.
:::

::: keyidea
A WinForms timer raises `Tick` on the UI thread at about every `Interval` milliseconds; use the clock, not the number of ticks, to measure time.
:::

::: check
1. A label must blink every half second. Give the `Interval` and the one statement in `Tick`.
2. `tmrQuiz.Interval = 1000`, and the handler of another button takes 4 seconds. What does the user see on the clock? Is the end of the quiz still right?
3. You set `Interval` and wrote the `Tick` handler, but nothing happens. Name two likely causes.
:::

## 5.10 SDI and MDI Applications
Notepad shows one document in one window. A bank program may show five customer accounts inside one big window. Which design should you choose?

::: definition
In an **SDI** (Single Document Interface) application each window holds one document, and windows are independent on the desktop. In an **MDI** (Multiple Document Interface) application one **parent** window contains several **child** windows, which stay inside it.
:::

```text
+-- College Notes (parent) ------------- _ [] X +
| File  Window                                  |
| +- Note 1 ------- _ [] X +                    |
| |                        |                    |
| |   +- Note 2 ------- _ [] X +                |
| |   |                        |                |
| +---|                        |                |
|     +------------------------+                |
+-----------------------------------------------+
```

| Criterion | SDI | MDI |
|---|---|---|
| Documents per main window | One | Many children in one parent |
| Child windows | None | Cannot leave the parent |
| Menu | Each window has its own | Shared menu of the parent |
| Closing | Closes one document | Closing the parent closes all children |
| Two screens | Easy: move each window | Hard: children stay in the parent |
| Examples | Notepad in Windows 10, Paint | Older versions of Excel, many accounting programs |

Many newer programs use a third way, *tabs*, in place of child windows.

Four members do the main work, as Figure 5.8 shows: `IsMdiContainer` makes a form a parent, `MdiParent` links a child to it, `ActiveMdiChild` gives the child in use, and `LayoutMdi` arranges them.

```mermaid
%% caption: Figure 5.8 — Parent and children in MDI
flowchart TB
  P["MdiMainForm<br/>IsMdiContainer = true"]
  P --> C1["NoteChild 1<br/>MdiParent = main form"]
  P --> C2["NoteChild 2<br/>MdiParent = main form"]
  P -- "ActiveMdiChild" --> C2
```

::: {.example title="An MDI note program"}
1. Create the main form and set `IsMdiContainer` to `True`. Its inner area becomes dark grey.
2. Add a `MenuStrip` with File and Window.
3. Add a second form for the child.
4. In **New**, create a child, set `MdiParent`, and call `Show()`.

```csharp
// Listing 5.16 - MdiMainForm.cs (class file)
public class MdiMainForm : Form
{
    private int count = 0;

    public MdiMainForm()
    {
        Text = "College Notes";
        IsMdiContainer = true;

        ToolStripMenuItem fileMenu = new ToolStripMenuItem("&File");
        fileMenu.DropDownItems.Add("&New", null, New_Click);
        fileMenu.DropDownItems.Add("&Close note", null, CloseNote_Click);

        ToolStripMenuItem windowMenu = new ToolStripMenuItem("&Window");
        windowMenu.DropDownItems.Add("&Cascade", null, Cascade_Click);
        windowMenu.DropDownItems.Add("&Tile", null, Tile_Click);

        MenuStrip menu = new MenuStrip();
        menu.Items.Add(fileMenu);
        menu.Items.Add(windowMenu);
        menu.MdiWindowListItem = windowMenu;      // lists the open children
        MainMenuStrip = menu;
        Controls.Add(menu);
    }

    private void New_Click(object sender, EventArgs e)
    {
        count++;
        NoteChild child = new NoteChild();
        child.Text = "Note " + count;
        child.MdiParent = this;                   // before Show
        child.Show();
    }

    private void CloseNote_Click(object sender, EventArgs e)
    {
        if (ActiveMdiChild != null)               // null when no child is open
            ActiveMdiChild.Close();
    }

    private void Cascade_Click(object sender, EventArgs e)
    {
        LayoutMdi(MdiLayout.Cascade);             // one behind another
    }

    private void Tile_Click(object sender, EventArgs e)
    {
        LayoutMdi(MdiLayout.TileVertical);        // side by side
    }
}

public class NoteChild : Form
{
    public NoteChild()
    {
        TextBox box = new TextBox();
        box.Multiline = true;
        box.Dock = DockStyle.Fill;
        Controls.Add(box);
    }
}
```

What you should see: each **New** opens a child with the next number, and the Window menu lists the open notes with a tick beside the active one.
:::

::: misconception
**"Calling `child.Show()` from the main form makes it an MDI child."** The window opens, so it seems to work, but it floats freely on the desktop. Only `child.MdiParent = this`, with a parent whose `IsMdiContainer` is `true`, puts it inside. Use `Show()` for a child; `ShowDialog()` (Section 5.11) does not work with one.
:::

::: keyidea
One parent with `IsMdiContainer`, many children with `MdiParent`: choose MDI when users compare many documents of one program.
:::

::: check
1. Why does `CloseNote_Click` test `ActiveMdiChild` for `null`?
2. A hospital wants doctors to see a patient's report on one screen and the X-ray on a second screen. SDI or MDI? Why?
3. The user opened three notes, and then closes the parent. How many windows stay open?
:::

## 5.11 Dialog box (Modal and Modeless)
You close Word without saving, and it asks "Do you want to save?" You cannot type until you answer. But its Find window lets you go on typing. Both are dialog boxes. What is the difference in code?

::: definition
A **dialog box** is a small form that asks for information or shows a message. A **modal** dialog blocks the other windows of the program until it is closed; it is shown with **`ShowDialog()`**. A **modeless** dialog lets the user work in the other windows while it is open; it is shown with **`Show()`**.
:::

| Criterion | Modal: `ShowDialog()` | Modeless: `Show()` |
|---|---|---|
| Other windows of the program | Blocked | Usable |
| Next statement of the caller | Runs after the dialog closes | Runs at once |
| Result | Returns a `DialogResult` | None; use properties or events |
| After closing | Hidden, not disposed: dispose it yourself | Disposed automatically |
| Use | Save?, Login, Add student | Find, Help, tool palettes |

### DialogResult
**`DialogResult`** is an enumeration (a type with a fixed list of named values) that says how a dialog was closed: `OK`, `Cancel`, `Yes`, `No`, `Retry` and others. There are two ways to set it:

- Set the property `DialogResult` of a *button*, for example to `Cancel`. A click on it then closes a modal dialog with that result, without code.
- Assign `DialogResult = DialogResult.OK;` in the *form's* code, after checking the data.

The form's properties `AcceptButton` and `CancelButton` connect the keys Enter and Esc to two buttons. Closing a modal dialog with the X gives `Cancel`.

The shortest modal dialog is ready-made: `MessageBox.Show(text, title, buttons, icon)`.

::: {.example title="A dialog that adds a student"}
Table for the dialog:

| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: New student`; `FormBorderStyle: FixedDialog`; `AcceptButton: btnOk`; `CancelButton: btnCancel` | |
| TextBox | txtName | | |
| Button | btnOk | `Text: OK` | Click |
| Button | btnCancel | `Text: Cancel`; `DialogResult: Cancel` | |

```csharp
// Listing 5.17 - StudentDialog.cs (form code)
public partial class StudentDialog : Form
{
    public StudentDialog()
    {
        InitializeComponent();
    }

    public string StudentName                  // how the caller gets the data
    {
        get { return txtName.Text.Trim(); }
    }

    private void btnOk_Click(object sender, EventArgs e)
    {
        if (StudentName == "")
        {
            MessageBox.Show("Type a name.", "New student",
                            MessageBoxButtons.OK, MessageBoxIcon.Warning);
            return;                            // the dialog stays open
        }
        DialogResult = DialogResult.OK;        // closes the dialog
    }
}
```

Table for the main form:

| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: Students` | FormClosing |
| ListBox | lstStudents | | |
| Button | btnAdd | `Text: Add...` | Click |
| Button | btnHelp | `Text: Help` | Click |

```csharp
// Listing 5.18 - StudentsForm.cs (form code)
public partial class StudentsForm : Form
{
    private HelpForm help;

    public StudentsForm()
    {
        InitializeComponent();
    }

    private void btnAdd_Click(object sender, EventArgs e)
    {
        using (StudentDialog dialog = new StudentDialog())       // modal
        {
            if (dialog.ShowDialog(this) == DialogResult.OK)
                lstStudents.Items.Add(dialog.StudentName);
        }
    }

    private void btnHelp_Click(object sender, EventArgs e)
    {
        if (help == null || help.IsDisposed)                     // modeless
        {
            help = new HelpForm();
            help.Show(this);
        }
        help.Activate();                                         // bring to front
    }

    private void StudentsForm_FormClosing(object sender, FormClosingEventArgs e)
    {
        DialogResult answer = MessageBox.Show("Close the program?", "Students",
            MessageBoxButtons.YesNo, MessageBoxIcon.Question);
        if (answer == DialogResult.No)
            e.Cancel = true;                                     // stay open
    }
}

public class HelpForm : Form
{
    public HelpForm()
    {
        Text = "Help";
        Label text = new Label();
        text.Text = "Click Add to enter a student.";
        text.Dock = DockStyle.Fill;
        Controls.Add(text);
    }
}
```

```text
+-- Students ---------- _ [] X +
| +----------+                 |
| | Asha     |  [ Add... ]     |
| | Bikash   |  [ Help   ]     |
| |      +-- New student --- X +
| +------|  Name: [ Chandra  ] |
|        |  [ OK ]  [ Cancel ] |
+--------+---------------------+
```

1. The value `this` in `ShowDialog(this)` and `Show(this)` names the **owner**. The new window stays in front of its owner.
2. `using` disposes the dialog. Its data is read *before* the block ends.
3. The field `help` remembers the modeless window. Without the test, each click would open one more.
:::

Figure 5.9 follows the modal dialog from the call to the result.

```mermaid
%% caption: Figure 5.9 — A modal dialog from call to result
sequenceDiagram
  participant M as StudentsForm
  participant D as StudentDialog
  M->>D: ShowDialog(this)
  Note over M: blocked
  D->>D: user types, clicks OK
  D-->>M: returns DialogResult.OK
  M->>D: read StudentName
  M->>D: Dispose (end of using)
```

::: {.interactive file="modal-modeless.html"}
Click **Add...** and go to the end, so that the dialog is open. Predict what happens if you now click **Help** in the Students window. Try it. Then cancel the dialog and open Help again: can you still use Students?
:::

### Common dialogs
WinForms also wraps the standard Windows dialogs: `OpenFileDialog`, `SaveFileDialog`, `FolderBrowserDialog`, `ColorDialog`, `FontDialog` and `PrintDialog`. All are modal. `OpenFileDialog` does not open the file; it only returns its path in `FileName`.

::: misconception
**"After `Show()` I can read what the user typed on the next line."** It works with `ShowDialog()`, so people copy the pattern. But `Show()` returns at once, before the user has typed anything. A modeless dialog must report through an event.
:::

::: keyidea
`ShowDialog` waits and returns a `DialogResult`; `Show` returns at once. Dispose modal dialogs with `using`.
:::

::: try
Closing `StudentsForm` should ask only if the list holds names, and should offer Save, Don't save and Cancel. Write a method `bool MayClose()` for it; the handler then needs only `e.Cancel = !MayClose();`. Use `MessageBoxButtons.YesNoCancel`. For Yes, show the message "Saved." in place of real saving. Start like this:

```text
if (lstStudents.Items.Count == 0) return true;
DialogResult answer = ...
```
:::

::: check
1. Would you use a modal or a modeless window for (a) "Delete this record?", (b) a calculator beside a billing form? Why?
2. The OK button has its property `DialogResult` set to `OK` in the designer *and* the handler of Listing 5.17. The name is empty. What goes wrong?
3. Why does `btnHelp_Click` test `IsDisposed` as well as `null`?
:::

## 5.12 Form Inheritance
A college program has twelve entry forms. Each has a logo, a Save button, a Close button and a status line. The principal wants a new logo. Must you edit twelve forms?

::: definition
**Form inheritance**, also called **visual inheritance**, means deriving a form from another form of your own, not directly from `Form`. The derived form receives the controls, the look and the code of the **base form**.
:::

A form is a class, so this is Unit 4 applied to windows. Figure 5.10 shows the plan: the base form owns what is common, and each derived form overrides one method.

```mermaid
%% caption: Figure 5.10 — Inherited entry forms
classDiagram
  Form <|-- EntryForm
  EntryForm <|-- SubjectForm
  EntryForm <|-- TeacherForm
  class EntryForm {
    #lblStatus
    -btnSave_Click()
    #SaveRecord() bool
  }
  class SubjectForm {
    #SaveRecord() bool
  }
  class TeacherForm {
    #SaveRecord() bool
  }
```

In Figure 5.10, `#` means `protected` and `-` means `private`.

### Steps in Visual Studio
1. Design the base form, `EntryForm`.
2. Select each control that derived forms may change, and set its property **`Modifiers`** to `Protected`. The default in C# is `Private`: the derived form then *shows* the control, locked, but cannot change it.
3. **Build** the project (Ctrl+Shift+B). The designer needs the compiled base form.
4. Choose **Project > Add New Item > Inherited Form**, name it `SubjectForm.cs` and pick `EntryForm` in the Inheritance Picker. (Or add a normal form and change `: Form` to `: EntryForm` in its code.)
5. Add the new controls. Inherited ones carry a small arrow mark.

::: {.example title="One base form, many entry forms"}
Base form:

| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: Entry` | |
| Button | btnSave | `Text: Save` | Click |
| Label | lblStatus | `Text: Ready`; `Modifiers: Protected` | |

```csharp
// Listing 5.19 - EntryForm.cs (form code)
public partial class EntryForm : Form
{
    public EntryForm()
    {
        InitializeComponent();
    }

    protected virtual bool SaveRecord()         // derived forms replace this step
    {
        return true;
    }

    private void btnSave_Click(object sender, EventArgs e)
    {
        lblStatus.Text = SaveRecord() ? "Saved." : "Not saved. Check the data.";
    }
}
```

Derived form:

| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: Subject entry` | |
| TextBox | txtSubject | | |

```csharp
// Listing 5.20 - SubjectForm.cs (form code)
public partial class SubjectForm : EntryForm
{
    public SubjectForm()                        // EntryForm() runs first
    {
        InitializeComponent();
    }

    protected override bool SaveRecord()
    {
        return txtSubject.Text.Trim() != "";    // Unit 6 will save to a database
    }
}
```

```text
+-- Subject entry ------------ _ [] X +
|  Subject: [                  ]      |   <- added in SubjectForm
|  [ Save ]                           |   <- from EntryForm
|  Not saved. Check the data.         |   <- from EntryForm
+-------------------------------------+
```

1. The constructor of `EntryForm` runs first and creates its controls. Then `SubjectForm` adds its own.
2. The user clicks Save. The handler in the *base* form runs, and its call `SaveRecord()` reaches the *derived* version. This is run-time polymorphism (Section 4.4).
:::

::: misconception
**"The base form should be `abstract`."** In good class design that sounds right. But the Visual Studio designer normally has to create an object of the base form to show a derived one, and it cannot create an abstract class. Use a `virtual` method with a simple default, as above.
:::

::: keyidea
Put common controls and code in a base form, let derived forms override the steps that differ, and rebuild after every change to the base.
:::

::: check
1. You enlarge the logo in the base form, but the derived forms still show the old size in the designer. What did you forget?
2. In `SubjectForm` you want the Save button to say "Save subject". What must you change in `EntryForm` first?
3. Why is `SaveRecord` `protected` and not `private`?
:::

## 5.13 Developing Custom, composite controls
Every order form in your program needs a box with "-", a number and "+". You could copy three controls and their code to each form. Or you could build the box once and drag it from the Toolbox like any other control.

::: definition
A **custom control** is a control that you write yourself. There are three kinds:

- A **composite control** (user control) combines existing controls in one unit. It inherits from **`UserControl`**.
- An **extended control** inherits from one existing control, such as `TextBox`, and changes or adds behaviour.
- A **custom-drawn control** inherits from `Control` and draws itself in `OnPaint`.
:::

```mermaid
%% caption: Figure 5.11 — Which kind of control to write
flowchart TB
  A{"Does one existing control<br/>do almost the job?"} -- Yes --> B["Extended control<br/>class X : TextBox"]
  A -- No --> C{"Can several existing<br/>controls do it together?"}
  C -- Yes --> D["Composite control<br/>class X : UserControl"]
  C -- No --> E["Custom-drawn control<br/>class X : Control"]
```

Answer the questions of Figure 5.11 from the top: the first "Yes" is usually the least work.

| Criterion | Composite | Extended | Custom-drawn |
|---|---|---|---|
| Base class | `UserControl` | An existing control | `Control` |
| Design surface | Yes, like a form | None needed | None; all in code |
| Drawing | Done by its parts | Done by the base control | You write `OnPaint` |
| Work | Medium | Little | Most |
| Example | Quantity picker | Digits-only text box | Mark bar |

### Composite control, step by step
1. **Project > Add New Item > User Control**, named `QuantityPicker.cs`. You get a small form-like surface without a title bar.
2. Place the parts and write the handlers.
3. Give it public properties and events. The inner controls are private, so users of the control see only what you offer. This is encapsulation.
4. Build. The control appears at the top of the Toolbox, in a group named after the project. Drag it to a form.

::: {.example title="Composite: a quantity picker"}
| Control | Name | Properties | Event |
|---|---|---|---|
| Button | btnLess | `Text: -` | Click |
| Label | lblNumber | `Text: 1` | |
| Button | btnMore | `Text: +` | Click |

```csharp
// Listing 5.21 - QuantityPicker.cs (form code)
public partial class QuantityPicker : UserControl
{
    private int quantity = 1;

    public event EventHandler QuantityChanged;          // our own event

    public QuantityPicker()
    {
        InitializeComponent();
    }

    [Category("Data"), DefaultValue(1)]                 // for the Properties window
    public int Quantity
    {
        get { return quantity; }
        set
        {
            int allowed = Math.Max(1, Math.Min(20, value));    // keep within 1..20
            if (allowed == quantity) return;
            quantity = allowed;
            lblNumber.Text = quantity.ToString();
            if (QuantityChanged != null)                // is anyone listening?
                QuantityChanged(this, EventArgs.Empty);
        }
    }

    private void btnLess_Click(object sender, EventArgs e) { Quantity--; }
    private void btnMore_Click(object sender, EventArgs e) { Quantity++; }
}
```

```text
+-----+------+-----+
|  -  |  3   |  +  |
+-----+------+-----+
```

1. Both buttons go through the property, so one place guards the limits. `Quantity = 50` gives 20.
2. The keyword `event` declares an event of your own; Section 5.15 explains it fully. A form can now handle `QuantityChanged` like any other event.
3. The words in square brackets are **attributes**: extra information that tools, here the designer, can read.
:::

::: {.example title="Extended and custom-drawn"}
```csharp
// Listing 5.22 - DigitBox.cs (class file): extended control
public class DigitBox : TextBox
{
    protected override void OnKeyPress(KeyPressEventArgs e)
    {
        bool digit = e.KeyChar >= '0' && e.KeyChar <= '9';
        if (!digit && !char.IsControl(e.KeyChar))     // allow Backspace
            e.Handled = true;                         // swallow the key
        base.OnKeyPress(e);
    }
}
```

```csharp
// Listing 5.23 - MarkBar.cs (class file): custom-drawn control
public class MarkBar : Control
{
    private int mark;

    public MarkBar()
    {
        ResizeRedraw = true;                // repaint when the size changes
        DoubleBuffered = true;              // no flicker
    }

    public int Mark
    {
        get { return mark; }
        set
        {
            mark = Math.Max(0, Math.Min(100, value));
            Invalidate();                   // data changed: repaint
        }
    }

    protected override void OnPaint(PaintEventArgs e)
    {
        base.OnPaint(e);
        int filled = ClientSize.Width * mark / 100;
        e.Graphics.FillRectangle(Brushes.SteelBlue, 0, 0, filled, ClientSize.Height);
        e.Graphics.DrawRectangle(Pens.Black, 0, 0,
                                 ClientSize.Width - 1, ClientSize.Height - 1);
        e.Graphics.DrawString(mark + "%", Font, Brushes.Black, 4, 4);
    }
}
```

For a bar 200 pixels wide and a mark of 65, the filled part is 200 × 65 / 100 = 130 pixels.

```text
+--------------------+
|65%##########       |
+--------------------+
```

`DigitBox` refuses letters while typing, but a user can still *paste* "abc". So the form must also validate (Section 5.14).
:::

::: misconception
**"Make the inner controls public, so that the form can use them."** It saves a minute today. But then each form depends on the inside of your control, and you can never replace the label by a text box. Offer properties and events instead.
:::

::: keyidea
Combine controls with `UserControl`, change one control by inheriting from it, and draw your own from `Control` only when nothing else fits.
:::

::: try
Write an extended control `UpperBox` that inherits from `TextBox` and turns each typed letter into a capital, for example for a vehicle number. Start by overriding `OnKeyPress`. `e.KeyChar` can be assigned, and `char.ToUpper` converts one character.
:::

::: check
1. Which kind of control would you write for (a) a round clock face, (b) a ward-district-province address block, (c) a button that asks "Are you sure?" before its click?
2. In Listing 5.21, why does `btnMore_Click` change `Quantity` and not the field `quantity`?
3. `MarkBar` never calls `Invalidate()` in `Mark`. What does the user see after `Mark = 90`?
:::

## 5.14 Field Validator Control
The admission clerk types "1 8" as the age and a nine-digit mobile number. If the program saves this, someone will correct it for months. How do you stop bad data at the door, and tell the clerk *where* the mistake is?

::: definition
**Input validation** is checking data before it is used. **Field validation** checks one control, at the moment the user leaves it or presses Save.

**`ErrorProvider`** is a component that shows a small red icon beside a control. The user sees the message when the mouse rests on the icon.
:::

A note on the name: ASP.NET has ready-made *validator controls*, such as `RequiredFieldValidator`; Unit 7 covers them. WinForms has none. Here the same job is done by `ErrorProvider` and the events `Validating` and `Validated`.

### The validation events
When the user moves from a text box to another control, the text box raises events in this order: `Leave`, then **`Validating`**, then **`Validated`**. `Validating` is your chance to check. Its parameter has the type `CancelEventArgs`; if you set `e.Cancel = true`, the value is refused and `Validated` does not come. Figure 5.12 shows the path.

```mermaid
%% caption: Figure 5.12 — What happens when the user leaves a text box
flowchart TB
  L["User leaves txtAge"] --> C{"New control has<br/>CausesValidation = true?"}
  C -- No --> S["No validation now"]
  C -- Yes --> V["Validating event:<br/>your check runs"]
  V --> K{"e.Cancel?"}
  K -- "false" --> OK["Validated event"]
  K -- "true" --> A{"AutoValidate?"}
  A -- "EnablePreventFocusChange" --> B["Focus stays in txtAge"]
  A -- "EnableAllowFocusChange" --> G["Focus moves,<br/>icon stays"]
```

Two properties control it:

- **`CausesValidation`** (each control, default `true`) says whether *moving to this control* starts validation. Set it to `false` on Cancel and Help buttons; otherwise the user cannot reach them with a wrong value in the box.
- **`AutoValidate`** (the form) says what happens after a refusal:

| `AutoValidate` | Effect |
|---|---|
| `EnablePreventFocusChange` | Validates; the user cannot leave a wrong control. A form works like this unless you change it |
| `EnableAllowFocusChange` | Validates; the user may go on and correct it later |
| `Disable` | No check on leaving; only when your code asks |
| `Inherit` | Takes the setting of the container |

Locking a user in one box is annoying, so `EnableAllowFocusChange` is usually kinder. But then wrong values can still be on the form when Save is pressed. The method **`ValidateChildren()`** raises `Validating` for the controls of the form again and returns `false` if any refused.

::: {.example title="Admission form with three checks"}
First the rules, without any window. Each method returns an empty string if the value is good, and otherwise the message for the user.

```csharp
// Listing 5.24 - StudentRules.cs (class file)
public static class StudentRules
{
    public static string CheckName(string text)
    {
        return text.Trim() == "" ? "Name is required." : "";
    }

    public static string CheckAge(string text)
    {
        int age;
        if (!int.TryParse(text, out age)) return "Age must be a whole number.";
        if (age < 16 || age > 60) return "Age must be from 16 to 60.";
        return "";
    }

    public static string CheckMobile(string text)
    {
        bool good = text.Length == 10 && text[0] == '9';
        foreach (char c in text)
        {
            if (c < '0' || c > '9') good = false;
        }
        return good ? "" : "Mobile must be 10 digits and start with 9.";
    }
}
```

Good tests include the values at the limits:

| Call | Result |
|---|---|
| `StudentRules.CheckName("  ")` | `Name is required.` |
| `StudentRules.CheckAge("16")` | (empty: accepted) |
| `StudentRules.CheckAge("15")` | `Age must be from 16 to 60.` |
| `StudentRules.CheckAge("1 8")` | `Age must be a whole number.` |
| `StudentRules.CheckMobile("9812345678")` | (empty: accepted) |
| `StudentRules.CheckMobile("981234567")` | `Mobile must be 10 digits and start with 9.` |

Now the form:

| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: Register`; `AutoValidate: EnableAllowFocusChange` | FormClosing |
| TextBox | txtName | | Validating |
| TextBox | txtAge | `MaxLength: 3` | Validating |
| TextBox | txtMobile | `MaxLength: 10` | Validating |
| Button | btnSave | `Text: Save` | Click |
| Button | btnCancel | `Text: Cancel`; `CausesValidation: False` | Click |
| ErrorProvider | errors | | |

```csharp
// Listing 5.25 - RegisterForm.cs (form code)
public partial class RegisterForm : Form
{
    public RegisterForm()
    {
        InitializeComponent();
    }

    // Shows or clears the icon, and says whether the value must be refused.
    private bool Refuse(Control box, string message)
    {
        errors.SetError(box, message);              // "" removes the icon
        return message != "";
    }

    private void txtName_Validating(object sender, CancelEventArgs e)
    {
        e.Cancel = Refuse(txtName, StudentRules.CheckName(txtName.Text));
    }

    private void txtAge_Validating(object sender, CancelEventArgs e)
    {
        e.Cancel = Refuse(txtAge, StudentRules.CheckAge(txtAge.Text));
    }

    private void txtMobile_Validating(object sender, CancelEventArgs e)
    {
        e.Cancel = Refuse(txtMobile, StudentRules.CheckMobile(txtMobile.Text));
    }

    private void btnSave_Click(object sender, EventArgs e)
    {
        if (!ValidateChildren()) return;            // check every box again
        MessageBox.Show("Saved: " + txtName.Text.Trim());
    }

    private void btnCancel_Click(object sender, EventArgs e) { Close(); }

    private void RegisterForm_FormClosing(object sender, FormClosingEventArgs e)
    {
        e.Cancel = false;                           // a wrong box must not stop closing
    }
}
```

```text
+-- Register --------------------- _ [] X +
|  Name:   [ Asha Rai    ]                |
|  Age:    [ 15          ] (!)            |
|          +----------------------------+ |
|          | Age must be from 16 to 60. | |
|          +----------------------------+ |
|  Mobile: [ 9812345678  ]                |
|  [ Save ]  [ Cancel ]                   |
+-----------------------------------------+
```

1. `SetError` with an empty string removes the icon, so one call serves both cases.
2. `ValidateChildren` catches a box that the user never entered, for which `Validating` never came.
3. Closing a form also validates the active control, and a refused value could keep the window open. The `FormClosing` handler allows closing. A modal dialog (`ShowDialog`) does not validate when it is closed, so it does not need this handler. If you also ask "Close the program?" there, set `e.Cancel` from the answer.
:::

Prevention is better than a message. `NumericUpDown`, `DateTimePicker`, a `DropDownList` and `MaxLength` make many mistakes impossible, and `MaskedTextBox` shows a pattern, such as `0000-00-00`, to fill in.

::: misconception
**"Each box has a `Validating` handler, so Save is safe."** It seems complete. But `Validating` comes only when a control *loses* the focus. A box that was never visited was never checked. Call `ValidateChildren()` in Save.
:::

::: keyidea
Check each field in `Validating`, show the result with `ErrorProvider`, and check all fields again with `ValidateChildren()` before saving.
:::

::: try
The form gets a text box `txtEmail`. Write `StudentRules.CheckEmail`: the address needs an `@` that is not the first character, and a dot somewhere after it. Start with `int at = text.IndexOf('@');` (`IndexOf` gives -1 if the character is missing, and a second argument sets where the search begins). Then write the handler.
:::

::: check
1. A user has typed "abc" as the age and wants to press Cancel, but nothing happens. `AutoValidate` was not changed. Which property is wrong, and on which control?
2. Why are the rules in a class of their own and not in the handlers?
3. What would go wrong if the handler called `SetError` only when the value is bad?
:::

## 5.15 Events - Types and Handling
You have written `btnAdd.Click += …` many times. What exactly is stored by that `+=`, and how can one button tell three methods at once?

::: definition
A **delegate** is a type whose objects refer to methods with one particular parameter list and return type. Calling the delegate calls the method. It is C#'s type-safe form of a function pointer in C.

An **event** is a member of a class, based on a delegate type, through which an object tells others that something happened. The object that raises it is the **publisher**; the methods connected to it are its **subscribers**.
:::

::: {.example title="A method as a value"}
```csharp
// Listing 5.26
using System;

namespace DelegateDemo
{
    delegate int PriceRule(int price);              // a type for methods

    class Program
    {
        static int StudentPrice(int p) { return p * 90 / 100; }
        static int StaffPrice(int p) { return p; }

        static void Print(string who, PriceRule rule)
        {
            Console.WriteLine(who + ": Rs. " + rule(200));   // calls the method
        }

        static void Main()
        {
            Print("Student", StudentPrice);         // no ( ): the method itself
            Print("Staff", StaffPrice);
        }
    }
}
```

```text
Student: Rs. 180
Staff: Rs. 200
```

`Print` does not know which rule it gets. In the same way, a `Button` does not know your form; it only calls the methods that were given to it.
:::

### The standard pattern: EventHandler
Most WinForms events use ready-made delegate types:

```text
delegate void EventHandler(object sender, EventArgs e);
delegate void EventHandler<T>(object sender, T e);     // T carries extra data
```

- `sender` is the object that raised the event. Cast it to use it: `(Button)sender`.
- `e` carries details. Plain `EventArgs` is empty; `MouseEventArgs` has `X`, `Y` and `Button`; `KeyEventArgs` has `KeyCode`.
- `+=` adds a subscriber and `-=` removes one. Outside the class, nothing else is allowed, so no other class can raise the event or delete all subscribers.

::: {.example title="Your own event, with two subscribers"}
```csharp
// Listing 5.27
using System;

namespace EventDemo
{
    class StockEventArgs : EventArgs                // data sent with the event
    {
        public int Left { get; }
        public StockEventArgs(int left) { Left = left; }
    }

    class StockItem                                 // publisher
    {
        private int left = 10;
        public event EventHandler<StockEventArgs> LowStock;

        public void Sell(int n)
        {
            left -= n;
            Console.WriteLine("Sold " + n + ", left " + left);
            if (left < 5)
                LowStock?.Invoke(this, new StockEventArgs(left));
        }
    }

    class Program
    {
        static void TellOwner(object sender, StockEventArgs e)
        {
            Console.WriteLine("  Owner: only " + e.Left + " left");
        }

        static void OrderMore(object sender, StockEventArgs e)
        {
            Console.WriteLine("  Order: " + (10 - e.Left) + " packets");
        }

        static void Main()
        {
            StockItem noodles = new StockItem();
            noodles.Sell(6);                        // nobody listens yet
            noodles.LowStock += TellOwner;
            noodles.LowStock += OrderMore;
            noodles.Sell(1);
            noodles.LowStock -= TellOwner;
            noodles.Sell(1);
        }
    }
}
```

```text
Sold 6, left 4
Sold 1, left 3
  Owner: only 3 left
  Order: 7 packets
Sold 1, left 2
  Order: 8 packets
```

1. An event without subscribers is `null`. The operator `?.` calls `Invoke` only if it is not `null`; it is a short form of the `if` in Listing 5.21.
2. The subscribers run one after another, in the order in which they were added.
3. `StockItem` knows nothing about owners or orders. You can add a third subscriber without changing it. Figure 5.13 shows this.
:::

```mermaid
%% caption: Figure 5.13 — Publisher, delegate and subscribers
flowchart LR
  P["StockItem<br/>raises LowStock"] --> D["Delegate:<br/>list of methods"]
  D --> S1["TellOwner(sender, e)"]
  D --> S2["OrderMore(sender, e)"]
```

::: {.interactive file="event-subscribers.html"}
Write four lines: add `OrderMore`, add `TellOwner`, add `TellOwner` again, then `noodles.Sell(7);`. Predict how many lines are printed, and in what order. Then use your lines and step through the list of methods.
:::

### Types of events in WinForms
| Type | Examples | Details in `e` |
|---|---|---|
| Mouse | `Click`, `MouseClick`, `MouseMove`, `MouseDown`, `MouseUp`, `DoubleClick` | `X`, `Y`, `Button` (in the events named *Mouse…*) |
| Keyboard | `KeyDown`, `KeyPress`, `KeyUp` | `KeyCode`, `Control`; `KeyChar` in `KeyPress` |
| Focus and validation | `Enter`, `Leave`, `Validating`, `Validated` | `Cancel` in `Validating` |
| Change of value | `TextChanged`, `CheckedChanged`, `SelectedIndexChanged` | none |
| Form life | `Load`, `Shown`, `FormClosing`, `FormClosed` | `CloseReason`, `Cancel` in `FormClosing` |
| System | `Paint`, `Resize`, `Tick` of a timer | `Graphics` in `Paint` |

The order is often asked in exams:

- A form opens: constructor, `Load` (fill lists here), `Activated`, `Shown`. It closes: `FormClosing` (can be cancelled), then `FormClosed`.
- One key that types a character: `KeyDown`, `KeyPress`, `KeyUp`. Keys such as F1 and the arrows give no `KeyPress`.
- One click: `MouseDown`, `Click`, `MouseClick`, `MouseUp`.

### One handler for many controls, and KeyPreview
Keyboard events go to the control that has the focus. Set the form's property **`KeyPreview`** to `true`, and the form sees most keys first. Keys that move the focus or press the `AcceptButton` or `CancelButton` are used up earlier and do not arrive. This suits shortcuts that work everywhere in the form.

::: {.example title="A number pad"}
| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: PIN`; `KeyPreview: True` | KeyDown |
| TextBox | txtPin | `ReadOnly: True` | |
| Button | btn1 | `Text: 1` | Click: digit_Click |
| Button | btn2 | `Text: 2` | Click: digit_Click |
| Button | btn3 | `Text: 3` | Click: digit_Click |

Add the other digits in the same way. Select all the digit buttons together, and type `digit_Click` once beside `Click` on the Events page.

```csharp
// Listing 5.28 - PinForm.cs (form code)
public partial class PinForm : Form
{
    public PinForm()
    {
        InitializeComponent();
    }

    private void digit_Click(object sender, EventArgs e)
    {
        Button pressed = (Button)sender;            // which one was clicked?
        if (txtPin.TextLength < 4)
            txtPin.Text += pressed.Text;
    }

    private void PinForm_KeyDown(object sender, KeyEventArgs e)
    {
        if (e.KeyCode == Keys.Escape)
        {
            txtPin.Clear();
            e.Handled = true;                       // the focused control does not get it
        }
    }
}
```

```text
+-- PIN -------- _ [] X +
|  [ 312         ]      |
|  [1] [2] [3]          |
|  Esc = clear          |
+-----------------------+
```
:::

::: {.example title="Same thing in VB.NET"}
VB.NET connects events with the words `WithEvents` (on the variable) and **`Handles`** (on the method). This is the greeting form of Section 5.1 as one class.

```vb
' Listing 5.29 - GreetFormVb.vb
Imports System
Imports System.Drawing
Imports System.Windows.Forms

Public Class GreetFormVb
    Inherits Form

    Private txtName As New TextBox()
    Private lblResult As New Label()
    Private WithEvents btnGreet As New Button()

    Public Sub New()
        Text = "Greeting"
        btnGreet.Text = "Greet"
        btnGreet.Location = New Point(0, 30)
        lblResult.Location = New Point(0, 60)
        Controls.AddRange(New Control() {txtName, btnGreet, lblResult})
    End Sub

    Private Sub btnGreet_Click(sender As Object, e As EventArgs) Handles btnGreet.Click
        lblResult.Text = "Namaste, " & txtName.Text & "!"
    End Sub
End Class
```

One method may list several events: `Handles btn1.Click, btn2.Click`. At run time, `AddHandler` and `RemoveHandler` do the work of `+=` and `-=`.
:::

::: misconception
**"My handler runs twice, so Windows sends the click twice."** It looks like that. Usually the handler was *connected* twice: once by the designer and once by your own `+=`, or by a `+=` in a method that runs several times. Connect each handler in one place.
:::

::: keyidea
An event is a guarded list of methods (a delegate): the publisher raises it, and subscribers join with `+=` and leave with `-=`.
:::

::: try
Write a handler `box_Enter` that three text boxes share for their event `Enter`. It must turn the box that receives the focus light yellow (`Color.LightYellow`). Start by finding the box: `TextBox box = (TextBox)…`. Then write `box_Leave`, which makes it white again.
:::

::: check
1. `btnSave.Click += btnSave_Click();` does not compile. What is wrong?
2. A form must react to F1 in every text box. Which property and which event do you need, and why does `KeyPress` not work?
3. Why does `Sell(6)` in Listing 5.27 not throw a `NullReferenceException`, although nobody subscribed?
:::

## 5.16 Exception Handling
The clerk opens a marks file. The pen drive has been removed, and the program disappears with two hours of typing. In a console program an exception may end one short run. In a window that is open all day, it destroys the user's work. Where do you catch it?

::: definition
**Exception handling in WinForms** works with the same `try`, `catch`, `finally` and `throw` as in Section 2.8, on two levels: **locally**, in the handler where you know what to do, and **globally**, for exceptions that nobody caught. A **global handler** is a method connected to the event `Application.ThreadException` or `AppDomain.UnhandledException`.
:::

### Level 1: in the event handler
Each handler is called by the message loop, so no code of *yours* stands above it to catch an exception. Put `try` in handlers that work with the outside world: files, databases, networks and printers.

::: {.example title="Average from a marks file"}
```csharp
// Listing 5.30 - MarksFile.cs (class file)
public static class MarksFile
{
    public static decimal Average(string[] lines)
    {
        if (lines.Length == 0) throw new FormatException("The file is empty.");
        decimal sum = 0;
        foreach (string line in lines)
            sum += int.Parse(line);             // text: FormatException; too big: OverflowException
        return Math.Round(sum / lines.Length, 2);
    }
}
```

| Call | Result |
|---|---|
| `MarksFile.Average(new[] { "80", "65", "90" })` | `78.33` |
| `MarksFile.Average(new[] { "80", "absent" })` | `FormatException` |
| `MarksFile.Average(new[] { "99999999999" })` | `OverflowException` |
| `MarksFile.Average(new string[0])` | `FormatException` |

The first result by hand: (80 + 65 + 90) / 3 = 235 / 3 = 78.33.

| Control | Name | Properties | Event |
|---|---|---|---|
| Button | btnOpen | `Text: Open marks...` | Click |
| Label | lblAverage | `Text: No file` | |

```csharp
// Listing 5.31 - MarksForm.cs (form code)
using System.IO;

public partial class MarksForm : Form
{
    public MarksForm()
    {
        InitializeComponent();
    }

    private void btnOpen_Click(object sender, EventArgs e)
    {
        using (OpenFileDialog dialog = new OpenFileDialog())
        {
            dialog.Filter = "Text files|*.txt";
            if (dialog.ShowDialog(this) != DialogResult.OK) return;
            try
            {
                string[] lines = File.ReadAllLines(dialog.FileName);
                lblAverage.Text = "Average: " + MarksFile.Average(lines);
            }
            catch (Exception ex) when (ex is FormatException || ex is OverflowException)
            {
                ShowProblem("Each line must hold one whole number of normal size.");
            }
            catch (IOException ex)                  // drive removed, file locked
            {
                ShowProblem("The file cannot be read. " + ex.Message);
            }
            catch (UnauthorizedAccessException)     // not an IOException
            {
                ShowProblem("You have no permission to read this file.");
            }
        }
    }

    private void ShowProblem(string text)
    {
        MessageBox.Show(text, "Open marks", MessageBoxButtons.OK, MessageBoxIcon.Warning);
    }
}
```

1. `MarksFile` throws and does not show a message box, because it does not know who called it. The form decides what the user sees.
2. Each message says what to do, without technical words. The form stays open, and the user can try another file.
3. `catch … when (condition)` is an **exception filter**: the block runs only if the condition is true. Here one block serves two exception types.
:::

### Level 2: the global safety net
If no handler catches an exception on the UI thread, WinForms normally shows its own box with the buttons **Continue** and **Quit**. It frightens users. Two events let you replace it:

| | `Application.ThreadException` | `AppDomain.CurrentDomain.UnhandledException` |
|---|---|---|
| Covers | Exceptions in event handlers on the UI thread | Exceptions that no one caught, on any thread; also before the message loop starts |
| Can the program go on? | Yes | No; normally it ends |
| Use | Message, log, offer to save | Last log entry |

(`AppDomain` is the area of the process in which your .NET code runs.)

```csharp
// Listing 5.32 - Program.cs with a safety net
using System;
using System.IO;
using System.Threading;
using System.Windows.Forms;

static class ProgramWithNet
{
    [STAThread]
    static void Main()
    {
        Application.SetUnhandledExceptionMode(UnhandledExceptionMode.CatchException);
        Application.ThreadException += OnUiException;
        AppDomain.CurrentDomain.UnhandledException += OnFatalException;

        Application.EnableVisualStyles();
        Application.SetCompatibleTextRenderingDefault(false);
        Application.Run(new MarksForm());               // after the handlers are set
    }

    static void OnUiException(object sender, ThreadExceptionEventArgs e)
    {
        Log(e.Exception.ToString());
        MessageBox.Show("Something went wrong. Please save your work and restart.");
    }

    static void OnFatalException(object sender, UnhandledExceptionEventArgs e)
    {
        Log(e.ExceptionObject.ToString());              // the program will end
    }

    static void Log(string text)
    {
        string path = Path.Combine(Path.GetTempPath(), "marks-errors.log");
        File.AppendAllText(path, DateTime.Now + " " + text + Environment.NewLine);
    }
}
```

Test it with Ctrl+F5. With F5 the debugger may stop at the faulty line before your handler runs. Figure 5.14 shows the route of an exception.

```mermaid
%% caption: Figure 5.14 — Route of an exception in a WinForms program
flowchart TB
  X["Exception thrown"] --> A{"Matching catch<br/>in your code?"}
  A -- Yes --> L["Handled locally,<br/>form goes on"]
  A -- No --> B{"In an event handler<br/>on the UI thread?"}
  B -- Yes --> T["Application.<br/>ThreadException"]
  T --> R["Log, message,<br/>loop goes on"]
  B -- No --> U["AppDomain.<br/>UnhandledException"]
  U --> E["Log, program ends"]
```

::: misconception
**"With `Application.ThreadException` I need no `try` anywhere."** One handler for everything sounds efficient. But it does not know what the user was doing, and the work may be half done. It can only apologise and log. Recover in the local `catch`; keep the global one for surprises.
:::

### Mini-application: Canteen Billing
Now join the pieces: menu, context menu, list box, radio buttons, timer, dialog, validation, events and exceptions. Follow the order that this unit recommends: first the logic, then its test, then the window.

```csharp
// Listing 5.33 - Bill.cs (class file)
public class BillLine
{
    public string Item { get; }
    public int Price { get; }
    public int Quantity { get; }
    public int Amount => Price * Quantity;

    public BillLine(string item, int price, int quantity)
    {
        Item = item; Price = price; Quantity = quantity;
    }

    public override string ToString()           // shown by the ListBox
    {
        return Item + " x " + Quantity + " = Rs. " + Amount;
    }
}

public static class Bill
{
    public static decimal Total(IEnumerable<BillLine> lines, bool student)
    {
        decimal sum = 0;
        foreach (BillLine line in lines) sum += line.Amount;
        return student ? sum * 90 / 100 : sum;  // students pay 10% less
    }
}
```

(`IEnumerable<BillLine>` means "anything that `foreach` can walk through and that gives `BillLine` objects".) A console test needs no window. Make a separate **Console App (.NET Framework)** project, add `Bill.cs` with **Project > Add Existing Item**, and write a `using` line for its namespace if it has one.

```csharp
// Listing 5.34
using System;

namespace BillTest
{
    class Program
    {
        static void Main()
        {
            BillLine[] lines = { new BillLine("Tea", 20, 3), new BillLine("Momo", 120, 2) };
            foreach (BillLine line in lines) Console.WriteLine(line);
            Console.WriteLine("Staff: " + Bill.Total(lines, false));
            Console.WriteLine("Student: " + Bill.Total(lines, true));
        }
    }
}
```

```text
Tea x 3 = Rs. 60
Momo x 2 = Rs. 240
Staff: 300
Student: 270
```

By hand: 60 + 240 = 300, and 300 × 90 / 100 = 270. The logic is right, so build the window.

| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: Canteen billing`; `AcceptButton: btnAdd` | |
| ToolStripMenuItem in File | mnuNew | `Text: &New bill` | Click |
| ToolStripMenuItem in File | mnuSave | `Text: &Save bill...` | Click |
| ToolStripMenuItem in File | mnuExit | `Text: E&xit` | Click |
| RadioButton in group Customer | radStudent | `Text: Student`; `Checked: True` | CheckedChanged |
| RadioButton in group Customer | radStaff | `Text: Staff` | |
| ComboBox | cboItem | `DropDownStyle: DropDownList`; `Items: Tea, Samosa, Momo` | |
| NumericUpDown | nudQuantity | `Minimum: 1`; `Maximum: 50` | |
| Button | btnAdd | `Text: Add` | Click |
| ListBox | lstBill | | |
| ContextMenuStrip of lstBill | cmsBill | | |
| ToolStripMenuItem in cmsBill | mnuRemove | `Text: &Remove line` | Click |
| Label | lblTotal | `Text: Total: Rs. 0` | |
| ToolStripStatusLabel | lblClock | | |
| Timer | tmrClock | `Interval: 1000`; `Enabled: True` | Tick |
| ErrorProvider | errors | | |

```csharp
// Listing 5.35 - CanteenForm.cs (form code)
using System.IO;
using System.Linq;

public partial class CanteenForm : Form
{
    private int[] prices = { 20, 30, 120 };             // same order as cboItem

    public CanteenForm()
    {
        InitializeComponent();
    }

    private void btnAdd_Click(object sender, EventArgs e)
    {
        int i = cboItem.SelectedIndex;
        errors.SetError(cboItem, i < 0 ? "Choose an item." : "");
        if (i < 0) return;
        lstBill.Items.Add(new BillLine(cboItem.Text, prices[i], (int)nudQuantity.Value));
        ShowTotal();
    }

    private void mnuRemove_Click(object sender, EventArgs e)
    {
        if (lstBill.SelectedIndex < 0) return;          // select a line first
        lstBill.Items.RemoveAt(lstBill.SelectedIndex);
        ShowTotal();
    }

    private void mnuNew_Click(object sender, EventArgs e)
    {
        lstBill.Items.Clear();
        ShowTotal();
    }

    private void radStudent_CheckedChanged(object sender, EventArgs e) { ShowTotal(); }

    private void ShowTotal()
    {
        // Cast turns the objects of the list into BillLine objects
        decimal total = Bill.Total(lstBill.Items.Cast<BillLine>(), radStudent.Checked);
        lblTotal.Text = "Total: Rs. " + total;
    }

    private void mnuSave_Click(object sender, EventArgs e)
    {
        using (SaveFileDialog dialog = new SaveFileDialog())
        {
            dialog.Filter = "Text files|*.txt";
            if (dialog.ShowDialog(this) != DialogResult.OK) return;
            string text = string.Join(Environment.NewLine, lstBill.Items.Cast<BillLine>());
            try
            {
                File.WriteAllText(dialog.FileName, text + Environment.NewLine + lblTotal.Text);
            }
            catch (Exception ex) when (ex is IOException || ex is UnauthorizedAccessException)
            {
                MessageBox.Show("The bill was not saved. " + ex.Message);
            }
        }
    }

    private void tmrClock_Tick(object sender, EventArgs e)
    {
        lblClock.Text = DateTime.Now.ToLongTimeString();
    }

    private void mnuExit_Click(object sender, EventArgs e) { Close(); }
}
```

```text
+-- Canteen billing ---------------- _ [] X +
| File                                      |
| +- Customer -----------------+            |
| | (o) Student    ( ) Staff   |            |
| +----------------------------+            |
| Item: [ Momo   |v]  Qty: [ 2 |^v] [ Add ] |
| +---------------------------------------+ |
| | Tea x 3 = Rs. 60                      | |
| | Momo x 2 = Rs. 240                    | |
| +---------------------------------------+ |
| Total: Rs. 270                            |
|-------------------------------------------|
| 10:42:15 AM                               |
+-------------------------------------------+
```

1. Choose Tea, quantity 3, **Add**; then Momo, quantity 2, **Add**. The total must be Rs. 270, as in the console test. Choose **Staff**: it becomes Rs. 300.
2. The list box stores `BillLine` objects, so the form needs no second list.
3. The exception filter in `mnuSave_Click` again serves two exception types with one block.

::: keyidea
Catch what you expect in the handler and help the user go on; log the unexpected in one global handler.
:::

::: try
In the canteen program the right-click menu should show **Remove line** in grey when no line is selected, so that the user sees that it cannot be used. Handle the event `Opening` of `cmsBill`, as in Listing 5.6. Start with `private void cmsBill_Opening(object sender, CancelEventArgs e)`.
:::

::: check
1. Why must the global handlers be connected *before* `Application.Run`?
2. The database of Unit 6 will sometimes be offline. Would you handle this in the Save handler or in `ThreadException`? Why?
3. In the canteen program, the owner adds "Coffee" to `cboItem` but not to `prices`. What happens when the clerk adds a coffee, and how would you design it better?
:::

## Connections
This unit rests on Unit 4: every form inherits from `Form`, `OnPaint` is an override, and user controls use encapsulation. `Main` from Unit 3 now starts a message loop, and `TryParse` and `try`/`catch` from Units 2 and 3 guard the input.

In Unit 6 the data moves from list boxes to a database. `DataGridView`, a control that shows a table, joins your toolbox, and the method `SaveRecord` will run an SQL command. In Unit 7 you meet events and validation again in web pages, where `Button_Click` runs on a server. In practice, WinForms programs are still common at billing counters, in clinics and in factories, and the ideas of events and data kept apart from the window return in almost every other GUI library.

## Summary
- A form is a class derived from `Form`; `partial` splits it into your file and the designer's file with `InitializeComponent`.
- `Application.Run` starts the message loop on the UI thread; a long handler freezes the window.
- Choose controls that prevent mistakes, and keep calculations in separate, testable classes.
- `MenuStrip`, `ToolStrip` and `ContextMenuStrip` replace the .NET 1.x classes `MainMenu`, `ToolBar` and `ContextMenu`; one handler can serve them all.
- Containers group controls, and each container is one radio-button group.
- Draw in `OnPaint` with `e.Graphics`, call `Invalidate()` when data changes, and dispose the pens and brushes that you create.
- A WinForms `Timer` raises `Tick` about every `Interval` milliseconds on the UI thread.
- In MDI, children with `MdiParent` live inside a parent with `IsMdiContainer`; `ShowDialog` is modal and returns a `DialogResult`, `Show` is modeless.
- Reuse windows by form inheritance, and parts of windows by composite, extended or custom-drawn controls.
- Validate in `Validating` with `ErrorProvider`, and again with `ValidateChildren()`; catch expected exceptions locally and log the rest globally.

## Key terms
| Term | Meaning |
|---|---|
| Form | A window; a class derived from `Form` |
| Control | Object on a form that shows something or takes input |
| Event-driven | Waiting for events and reacting to them |
| Partial class | One class whose code is split over several files |
| Message loop | Loop that takes messages from the queue and passes them to windows |
| UI thread | Thread that runs the message loop and owns the controls |
| Container | Control that holds child controls, such as `GroupBox` |
| Context menu | Menu opened by a right-click |
| GDI+ | Windows drawing library used through `System.Drawing` |
| Dispose | Free an object's system resources at once |
| MDI | One parent window that contains several child windows |
| Modal / modeless dialog | Blocks the other windows / lets the user work in them |
| Visual inheritance | Deriving a form from another form of your own |
| Composite control | `UserControl` made of existing controls |
| `ErrorProvider` | Component that shows an error icon beside a control |
| Delegate | Type whose objects refer to methods of one signature |
| Event | Guarded delegate member through which an object informs others |
| Global exception handler | Method that receives exceptions nobody caught |

## Practice questions

### Short answer
**Q1.** What is event-driven programming? How does it differ from a console program? *[2 marks · Understand]*

**Q2.** What is a partial class? Why does Visual Studio use one for each form? *[2 marks · Understand]*

**Q3.** Differentiate between an access key and a shortcut key with an example. *[2 marks · Understand]*

**Q4.** Why are radio buttons placed in a `GroupBox`? *[2 marks · Understand]*

**Q5.** A timer has `Interval = 250`. About how many `Tick` events come in 10 seconds? Why should a stopwatch not simply count them? *[2 marks · Apply]*

**Q6.** Which objects must you dispose in `OnPaint`, and which must you not? *[2 marks · Remember]*

**Q7.** `OnPaint` is called by WinForms, yet your own code runs. Explain this with the term *overriding*. *[2 marks · Analyse]* *(links Unit 4)*

### Medium answer
**Q8.** Explain the message loop of a WinForms application with a diagram. Why does a long calculation in a `Click` handler freeze the window? *[5 marks · Understand]*

**Q9.** Differentiate between modal and modeless dialog boxes with C# code. *[5 marks · Analyse]*

**Q10.** Design a form with two text boxes, buttons for +, -, × and ÷, and a result label. Write one event handler for all four buttons. Handle wrong input and division by zero. *[5 marks · Apply]* *(links Unit 2)*

**Q11.** Compare composite, extended and custom-drawn controls. Which one would you choose for a text box that accepts only digits? Write its code. *[5 marks · Apply]*

**Q12.** The following form should show a circle that moves to the right by 5 pixels every 100 ms. It compiles, but has four faults. Find them and write the correct code. *[5 marks · Analyse]*

```csharp
public class MovingForm : Form
{
    private int x = 0;
    private Timer timer = new Timer();

    public MovingForm()
    {
        timer.Interval = 100;
        timer.Tick += Move_Tick;
    }

    private void Move_Tick(object sender, EventArgs e)
    {
        x += 5;
    }

    protected override void OnPaint(PaintEventArgs e)
    {
        base.OnPaint(e);
        Graphics g = CreateGraphics();
        Pen pen = new Pen(Color.Red, 3);
        g.DrawEllipse(pen, x, 20, 40, 40);
    }
}
```

### Long answer
**Q13.** What is an MDI application? Compare it with SDI. Write a C# program with a parent form, a menu to open and arrange child forms, and a command to close the active child. *[10 marks · Create]*

**Q14.** Explain input validation in Windows Forms: the `Validating` and `Validated` events, `CausesValidation`, `AutoValidate`, `ErrorProvider` and `ValidateChildren`. Illustrate with a login form. *[10 marks · Apply]*

**Q15.** *Case study.* A clinic in Dharan uses a WinForms program written in a hurry. (a) The window freezes for a minute each morning while one handler reads 5,000 patient files. (b) If the network folder is offline, the program closes with a .NET error box, and the typed data is lost. (c) All fifteen forms contain the same copied header, Save button and status line. (d) The age box accepts "abc". (e) A reminder form, opened with `Show()`, is often opened ten times. Evaluate each problem and recommend a solution, with short C# code for (b), (d) and (e). *[10 marks · Evaluate]*

## Answers

### Before you start
1. It returns `false` and sets `n` to 0. It throws no exception.
2. `A` marks the method `virtual`, and `B` writes `override` with the same signature.
3. The exception is unhandled, and the program ends with an error.

### 5.1 Introduction
1. An empty window appears. `InitializeComponent` creates the controls and sets the title. Without the call, none of this happens. The method itself still exists, so the compiler has nothing to complain about.
2. The designer file still contains the line that connects the event to `btnGreet_Click`. That method no longer exists. Remove the connection on the Events page of the Properties window, not by hand.
3. After about 20 seconds. The click waits in the message queue, because the message loop can take it only when the first handler has returned.

**Your turn:** the new handler, inside the class `GreetForm`:

```csharp
// add to GreetForm
private void btnClear_Click(object sender, EventArgs e)
{
    txtName.Clear();            // the same as txtName.Text = "";
    lblResult.Text = "";
    txtName.Focus();
}
```

### 5.2 Basic controls
1. (a) `DateTimePicker`. (b) `ComboBox` with `DropDownStyle` set to `DropDownList`. (c) `TextBox` with `PasswordChar` set to `*`.
2. `Dock`, with the value `Fill`. It takes all the space that the toolbar leaves.
3. No item is selected. Code that uses the selection, for example as an array index, will fail. Select a first item in the constructor or test for -1.

### 5.3 Menu and Context Menus
1. `MenuStrip`. `MainMenu` is the older .NET 1.x class.
2. A context menu is invisible until the right-click, so a new user may never find the command, and it is harder to reach without a mouse. Put each command in the main menu as well.
3. The text changes while the program runs. The constructor runs only once, at the start. `Opening` comes each time just before the menu appears, so the test uses the current text.

### 5.4 Menu Strip, Toolbar Strip
1. `&New` makes an access key: the user opens the File menu with Alt+F and then presses N. `ShortcutKeys` runs the command at once, with the menu closed.
2. Handle `TextChanged` of the text box and set `Enabled` of the button: `newButton.Enabled = txtNote.TextLength > 0;`.
3. The controls were added in the wrong order. The text box with `Dock = Fill` must be added first, or in the designer moved to the front (right-click > **Bring to Front**), so that the docked bars get their space before it.

### 5.5 Group box and Panel
1. A `Panel` with `AutoScroll = true`. A `GroupBox` cannot scroll.
2. No. `container.Controls` holds only the direct children. The panel is a child, but its text boxes are children of the panel. The method would have to call itself for each child that has children.

### 5.6 ListBox
1. The user clicked without selecting an item. Then `SelectedItem` is `null`, and calling `ToString()` on it throws a `NullReferenceException`.
2. To override `ToString()` in `Student`. Without it, the list shows the name of the type.
3. A `ComboBox` with the style `DropDownList`. It uses one line until it is opened.

**Your turn:**

```csharp
// add to ElectiveForm
private void btnUp_Click(object sender, EventArgs e)
{
    int i = lstChosen.SelectedIndex;
    if (i <= 0) return;                     // -1: nothing selected, 0: already first
    object item = lstChosen.Items[i];
    lstChosen.Items.RemoveAt(i);
    lstChosen.Items.Insert(i - 1, item);
    lstChosen.SelectedIndex = i - 1;        // keep it selected
}
```

### 5.7 RadioButton and CheckBox
1. All twelve buttons form one group, so only one answer in the whole form can be selected. Each question needs its own container.
2. (a) Radio buttons: one of few. (b) Check boxes: several may be true. (c) A combo box: one of many, in little space.
3. Then the group always has an answer, and the code needs no case for "nothing selected".

### 5.8 Graphics and GDI
1. `marks[1] = 70;` and `Invalidate();`. The second asks for a repaint, and `OnPaint` draws the new data.
2. Bottom right. Angles start at the x-axis, which points to the right, and run clockwise, and so downwards on the screen.
3. Each repaint makes a pen and holds a Windows resource for it until the garbage collector happens to free it. After many repaints the program can run out of these resources and fail while drawing.

**Your turn:** the height is 40 × 2 = 80 pixels, so y = 230 - 80 = 150. The ready-made `Pens.Red` needs no `using`:

```csharp
// inside OnPaint of ChartForm
g.DrawLine(Pens.Red, 20, 150, 240, 150);
```

### 5.9 Timer
1. `Interval = 500`, and in `Tick`: `lblWarning.Visible = !lblWarning.Visible;`.
2. The clock stands still for about 4 seconds and then jumps. The end is still right, because `QuizForm` compares the stored end time with the current time.
3. The timer was never started (`Start()` or `Enabled = true`), or the handler is not connected to `Tick`.

### 5.10 SDI and MDI Applications
1. If no child is open, the property is `null`, and `.Close()` on it would throw a `NullReferenceException`.
2. SDI. MDI children cannot leave the parent window, so they cannot easily be placed on two screens.
3. None. The children close together with the parent, and since it is the main form, the program ends.

### 5.11 Dialog box (Modal and Modeless)
1. (a) Modal: the program must not continue without an answer. (b) Modeless: the clerk needs both windows at the same time.
2. The button has already set the form's result to `OK` before the handler runs. `return` does not change this, so after the message the dialog closes with an empty name. Leave the button's property at `None`, and set the result in code.
3. When the user closes a modeless form, it is disposed, but the field still refers to it. Showing a disposed form throws an exception, so a new one is needed.

**Your turn:**

```csharp
// add to StudentsForm
private bool MayClose()
{
    if (lstStudents.Items.Count == 0) return true;      // nothing to lose
    DialogResult answer = MessageBox.Show("Save the list first?", "Students",
        MessageBoxButtons.YesNoCancel, MessageBoxIcon.Question);
    if (answer == DialogResult.Yes) MessageBox.Show("Saved.");
    return answer != DialogResult.Cancel;               // Cancel: stay open
}
```

### 5.12 Form Inheritance
1. To build the project. The designer shows derived forms from the compiled base form.
2. Set the property `Modifiers` of `btnSave` to `Protected` and build. Then `btnSave.Text` can be changed in the derived form.
3. A `private` method is invisible in derived classes, so it could not be overridden (C# does not allow a private virtual method). `protected` lets derived forms override it and still hides it from other classes.

### 5.13 Developing Custom, composite controls
1. (a) Custom-drawn: no control looks like it. (b) Composite: three combo boxes together. (c) Extended: a `Button` with a small change.
2. The property checks the limits, updates the label and raises the event. With the field, all three would be skipped.
3. The value changes, but the old bar stays on the screen until Windows asks for a repaint for some other reason.

**Your turn:**

```csharp
public class UpperBox : TextBox
{
    protected override void OnKeyPress(KeyPressEventArgs e)
    {
        e.KeyChar = char.ToUpper(e.KeyChar);
        base.OnKeyPress(e);
    }
}
```

(A `TextBox` also has the ready-made property `CharacterCasing`. Look for such a property before you write a control.)

### 5.14 Field Validator Control
1. `CausesValidation` of the *Cancel button* is still `true`. So moving to it starts the validation of the age box, which refuses, and the focus cannot leave.
2. They can be tested without a window and reused, for example on another form or a web page. The handlers stay short.
3. The icon would never go away. After a correction, `SetError` with an empty string must remove it.

**Your turn:**

```csharp
// add to StudentRules
public static string CheckEmail(string text)
{
    int at = text.IndexOf('@');
    bool good = at > 0 && text.IndexOf('.', at) > at;
    return good ? "" : "E-mail must look like name@example.com.";
}
```

```csharp
// add to RegisterForm
private void txtEmail_Validating(object sender, CancelEventArgs e)
{
    e.Cancel = Refuse(txtEmail, StudentRules.CheckEmail(txtEmail.Text));
}
```

| Call | Result |
|---|---|
| `StudentRules.CheckEmail("asha@mail.com")` | (empty: accepted) |
| `StudentRules.CheckEmail("@mail.com")` | `E-mail must look like name@example.com.` |
| `StudentRules.CheckEmail("asha.rai@mail")` | `E-mail must look like name@example.com.` |

This is a simple check. Only sending a mail can show that the address exists.

### 5.15 Events - Types and Handling
1. The brackets *call* the method, and its result, `void`, cannot be added to an event. Write the name alone: `btnSave.Click += btnSave_Click;`.
2. `KeyPreview = true` and the form's event `KeyDown`. F1 types no character, so there is no `KeyPress` for it.
3. The operator `?.` tests the event first. It is `null`, so `Invoke` is not called.

**Your turn:** both handlers are connected to the events `Enter` and `Leave` of all three boxes.

```csharp
public class HighlightForm : Form
{
    private void box_Enter(object sender, EventArgs e)
    {
        TextBox box = (TextBox)sender;
        box.BackColor = Color.LightYellow;
    }

    private void box_Leave(object sender, EventArgs e)
    {
        ((TextBox)sender).BackColor = Color.White;
    }
}
```

### 5.16 Exception Handling
1. `Run` does not return until the main form closes. Handlers that are connected after it would be connected too late to be of any use.
2. In the Save handler. The failure is expected, and only this handler knows what was being saved: it can keep the data on the form and offer another try. `ThreadException` is for surprises.
3. `prices[3]` does not exist, so the handler throws an `IndexOutOfRangeException`. Keep each name and its price together in one object, fill the combo box with these objects, and override `ToString()` to show the name.

**Your turn:** one statement is enough:

```csharp
// add to CanteenForm
private void cmsBill_Opening(object sender, CancelEventArgs e)
{
    mnuRemove.Enabled = lstBill.SelectedIndex >= 0;
}
```

The test in `mnuRemove_Click` may stay as a second lock.

### Practice questions
**Q1.** In event-driven programming the flow of the program is decided by events, such as clicks and key presses. The program waits in a message loop and runs an event handler when an event happens. In a console program the statements of `Main` run in a fixed order, and the program itself decides when it asks for input. In WinForms the user decides the order.

**Q2.** A partial class is one class whose code is split over several files with the keyword `partial`. The compiler joins the parts. For each form, Visual Studio keeps the generated code (`InitializeComponent`) in `Form1.Designer.cs` and your code in `Form1.cs`. So the designer can rewrite its part without touching your event handlers, and your file stays short.

**Q3.** An access key is the underlined letter of a menu or button. It works together with Alt and is made with `&` in the text: `&File` opens the menu with Alt+F. A shortcut key runs a command directly, without opening a menu. It is set in the property `ShortcutKeys`, for example Ctrl+S for Save. An access key moves through visible items; a shortcut works with the menu closed.

**Q4.** Radio buttons in the same container form one group, and only one button of a group can be checked. If a form asks two questions and all the buttons lie directly on it, they are one group, and the second answer would remove the first. A `GroupBox` for each question separates the groups. Its caption also tells the user what the choice is about, and the group can be disabled as a whole.

**Q5.** Ten seconds are 10 × 1000 = 10000 ms, so about 10000 / 250 = 40 ticks come. The number is not exact. `Tick` arrives through the message loop, so it waits while another handler runs, and the timer itself has a precision of only about 55 ms. The errors add up. A stopwatch should store its start time and subtract it from `DateTime.Now` at each tick.

**Q6.** Dispose the objects that you create with `new`: pens, brushes and fonts. The easiest way is a `using` statement, which disposes them even after an exception. Do not dispose ready-made objects such as `Pens.Black` and `Brushes.Red`, because other code shares them. Do not dispose `e.Graphics` either: WinForms created it and still needs it after your method.

**Q7.** `Control` declares `OnPaint` as a virtual method, and your form replaces it with `override`. WinForms calls `OnPaint` through a reference of a base type. At run time the CLR looks at the real object, which is your form, and runs your version. This is run-time polymorphism. Inside it, `base.OnPaint(e)` runs the original version, which raises the event `Paint`.

**Q8.** Marking points:

- Messages and the message queue (1 mark)
- `Application.Run` and the loop (1 mark)
- From message to event to handler, with diagram (2 marks)
- Reason for freezing, and a remedy (1 mark)

Model answer: Windows tells a program about each key press, mouse action and paint request with a small record, a **message**. The messages for a program wait in a **message queue**. In `Main`, the statement `Application.Run(new GreetForm())` shows the form and starts the **message loop**. The loop takes one message from the queue, passes it to the right window, and waits for the next one. It ends when the main form closes. Then `Run` returns and `Main` ends.

```text
User -> Windows -> Message queue -> Message loop -> Event handler
                                        ^                |
                                        +--- returns ----+
```

Example: the user clicks a button. Windows puts mouse messages in the queue. The loop passes them to the button, and the button raises its event `Click`. The connected handler, for example `btnGreet_Click`, runs. When it returns, the loop continues.

All this happens on one thread, the **UI thread**. The loop and the handlers share it, so while a handler runs, the loop stands still. If a `Click` handler calculates for ten seconds, no message is taken for ten seconds. Paint messages wait, so the window does not redraw. Clicks and keys wait too, and Windows may show "Not Responding". The program is not broken; it is busy. When the handler returns, all waiting messages are handled quickly.

Handlers should therefore be short. A long job can be cut into small parts, for example one part for each `Tick` of a timer, so that the loop can work between them. `Thread.Sleep` in a handler is wrong for the same reason.

**Q9.** Marking points:

- Definitions (1 mark)
- Four differences (2 marks)
- Code for modal, with `DialogResult` and disposing (1 mark)
- Code for modeless (1 mark)

Model answer: A dialog box is a small form that asks for information or shows a message. A **modal** dialog blocks the other windows of the program until it is closed. A **modeless** dialog lets the user go on working in them.

| Criterion | Modal | Modeless |
|---|---|---|
| Shown with | `ShowDialog()` | `Show()` |
| Other windows | Blocked | Usable |
| Next statement | Runs after closing | Runs at once |
| Result | `DialogResult` | None; properties or events |
| Disposing | By the caller, with `using` | Automatic when closed |
| Examples | Save?, Login | Find, Help |

Modal:

```csharp
// inside a method of StudentsForm
using (StudentDialog dialog = new StudentDialog())
{
    if (dialog.ShowDialog(this) == DialogResult.OK)
        lstStudents.Items.Add(dialog.StudentName);
}
```

The program waits in the line with `ShowDialog`. If the user pressed OK, the caller reads the property `StudentName` of the dialog. Cancel, Esc or the X give `DialogResult.Cancel`, and nothing is added. After closing, a modal form is only hidden. It still exists, which is why its properties can be read, and `using` then frees it.

Modeless:

```csharp
// inside a method of StudentsForm
if (help == null || help.IsDisposed)
{
    help = new HelpForm();
    help.Show(this);
}
help.Activate();
```

`Show` returns at once, so nothing can be read on the next line. A field keeps the reference, so that a second click brings the open window to the front and does not open another one.

Use a modal dialog when the program cannot continue without an answer, such as "Delete this record?". Use a modeless one when the user needs both windows at the same time.

**Q10.** Marking points:

- Form with named controls; all four buttons connected to one handler (1 mark)
- Use of `sender` to find the operator (1 mark)
- Validation with `TryParse` (1 mark)
- Correct calculation with `switch` (1 mark)
- Division by zero (1 mark)

Model answer: The form has the text boxes `txtA` and `txtB`, the label `lblResult`, and four buttons whose `Text` is the operator. On the Events page, the same method, `op_Click`, is chosen for the `Click` event of all four.

| Control | Name | Properties | Event |
|---|---|---|---|
| TextBox | txtA | | |
| TextBox | txtB | | |
| Button | btnPlus | `Text: +` | Click: op_Click |
| Button | btnMinus | `Text: -` | Click: op_Click |
| Button | btnTimes | `Text: ×` | Click: op_Click |
| Button | btnDivide | `Text: ÷` | Click: op_Click |
| Label | lblResult | | |

```csharp
public partial class CalcForm : Form
{
    public CalcForm() { InitializeComponent(); }

    private void op_Click(object sender, EventArgs e)
    {
        decimal a, b;
        if (!decimal.TryParse(txtA.Text, out a) || !decimal.TryParse(txtB.Text, out b))
        {
            lblResult.Text = "Enter two numbers.";
            return;
        }
        try
        {
            string op = ((Button)sender).Text;
            lblResult.Text = Calculator.Compute(a, b, op).ToString();
        }
        catch (DivideByZeroException) { lblResult.Text = "Cannot divide by zero."; }
        catch (OverflowException) { lblResult.Text = "The result is too big."; }
    }
}
```

```csharp
public static class Calculator
{
    public static decimal Compute(decimal a, decimal b, string op)
    {
        switch (op)
        {
            case "+": return a + b;
            case "-": return a - b;
            case "×": return a * b;
            default:  return a / b;        // decimal: dividing by 0 throws
        }
    }
}
```

| Call | Result |
|---|---|
| `Calculator.Compute(12, 5, "×")` | `60` |
| `Calculator.Compute(12, 5, "÷")` | `2.4` |
| `Calculator.Compute(12, 0, "÷")` | `DivideByZeroException` |

`sender` is the button that was clicked. The cast `(Button)sender` gives access to its `Text`, so one handler is enough. Wrong typing is normal, so `TryParse` tests it without an exception. Division by zero in `decimal` throws a `DivideByZeroException`, which the handler catches and turns into a clear message. (With `double` there would be no exception but the value infinity.) The calculation is in its own class, so it can be tested without a window.

**Q11.** Marking points:

- The three kinds with base classes (3 marks)
- Choice with reason (½ mark)
- Correct code (1½ marks)

Model answer: A custom control is a control that the programmer writes when no ready-made one fits.

1. A **composite control** combines several existing controls in one unit. It inherits from `UserControl` and has a design surface like a form. Its inner controls are private, and it offers its own properties and events. Example: a quantity picker made of two buttons and a label.
2. An **extended control** inherits from one existing control and changes or adds a little. Everything else, including the drawing, comes from the base control. Example: a text box with a filter for keys.
3. A **custom-drawn control** inherits from `Control` and draws itself in an override of `OnPaint`. It gives full freedom, but the programmer must write all the drawing and call `Invalidate()` when the data changes. Example: a bar that shows a mark.

In short, the extended control is the least work, the composite control is in the middle, and the custom-drawn control is the most work.

For a text box that accepts only digits, the **extended control** is right. One existing control, `TextBox`, already does almost the whole job: it shows text, has a cursor and supports copying. Only its reaction to keys must change.

```csharp
public class NumberBox : TextBox
{
    protected override void OnKeyPress(KeyPressEventArgs e)
    {
        bool digit = e.KeyChar >= '0' && e.KeyChar <= '9';
        if (!digit && !char.IsControl(e.KeyChar))
            e.Handled = true;                  // the key is ignored
        base.OnKeyPress(e);                    // the event KeyPress still works
    }
}
```

`OnKeyPress` is called for each typed character. Control characters, such as Backspace, must be allowed, or the user could not correct a mistake. For other characters `e.Handled = true` tells the text box to ignore the key. After a build, the control appears in the Toolbox and can be dragged to any form. A user can still paste letters, so the form must also validate the text with `TryParse` before using it.

**Q12.** Marking points:

- Each fault found and explained (4 × 1 mark)
- Correct code (1 mark)

Model answer:

1. **The timer never starts.** A new timer is switched off. The constructor must call `timer.Start()`.
2. **No repaint.** `Move_Tick` changes `x`, but nothing tells Windows that the picture is old. It must call `Invalidate()`.
3. **Wrong drawing surface.** In `OnPaint` the surface is `e.Graphics`. A new object from `CreateGraphics()` is unnecessary, and here it is never disposed.
4. **The pen is never disposed.** A new pen is made at each repaint, ten times a second. The program can run out of Windows resources. A `using` statement solves this.

```csharp
public class MovingFormFixed : Form
{
    private int x = 0;
    private Timer timer = new Timer();

    public MovingFormFixed()
    {
        DoubleBuffered = true;              // optional: less flicker
        timer.Interval = 100;
        timer.Tick += Move_Tick;
        timer.Start();                      // fault 1
    }

    private void Move_Tick(object sender, EventArgs e)
    {
        x += 5;
        Invalidate();                       // fault 2
    }

    protected override void OnPaint(PaintEventArgs e)
    {
        base.OnPaint(e);
        using (Pen pen = new Pen(Color.Red, 3))        // fault 4
            e.Graphics.DrawEllipse(pen, x, 20, 40, 40);   // fault 3
    }
}
```

Now the painting cycle is complete. Every 100 ms the event `Tick` comes, and the handler changes the data and calls `Invalidate()`. Windows then asks for a repaint, and WinForms calls `OnPaint`, which draws the circle at its new place. `OnPaint` itself never changes `x`: it also runs when the window is uncovered, and then the circle must not jump. In one second the circle moves 10 × 5 = 50 pixels.

**Q13.** Marking points:

- Definitions of MDI and SDI (2 marks)
- Comparison, at least four points (2 marks)
- Program: parent with `IsMdiContainer` and menu (2 marks); children with `MdiParent` (1 mark); arranging and closing (2 marks)
- Explanation (1 mark)

Model answer: An **MDI** (Multiple Document Interface) application has one parent window that contains several child windows. Each child shows one document, and it stays inside the parent. In an **SDI** (Single Document Interface) application each window holds one document, and the windows are independent on the desktop.

| Criterion | SDI | MDI |
|---|---|---|
| Documents per main window | One | Many, as children |
| Place of the windows | Anywhere on the desktop | Only inside the parent |
| Menu | Each window has its own | Shared menu of the parent |
| Closing the main window | Closes one document | Closes all children |
| Two screens | Easy | Hard |
| Examples | Notepad in Windows 10, Paint | Older Excel, accounting programs |

**Important members**

- `IsMdiContainer = true` turns a form into a parent. Its inner area becomes dark grey.
- `MdiParent` of the child is set to the parent *before* `Show()`.
- `ActiveMdiChild` gives the child in use, or `null`.
- `LayoutMdi(...)` arranges the children: `MdiLayout.Cascade` puts them one behind another, `TileVertical` side by side.
- `MdiWindowListItem` of the `MenuStrip` names the menu that lists the open children.

**Program.** An account viewer opens one child window for each customer.

```csharp
public class BankMainForm : Form
{
    private int opened = 0;

    public BankMainForm()
    {
        Text = "Bank";
        IsMdiContainer = true;

        ToolStripMenuItem account = new ToolStripMenuItem("&Account");
        account.DropDownItems.Add("&Open", null, Open_Click);
        account.DropDownItems.Add("&Close", null, Close_Click);

        ToolStripMenuItem window = new ToolStripMenuItem("&Window");
        window.DropDownItems.Add("&Cascade", null, Cascade_Click);
        window.DropDownItems.Add("&Tile", null, Tile_Click);

        MenuStrip menu = new MenuStrip();
        menu.Items.Add(account);
        menu.Items.Add(window);
        menu.MdiWindowListItem = window;
        MainMenuStrip = menu;
        Controls.Add(menu);
    }

    private void Open_Click(object sender, EventArgs e)
    {
        opened++;
        AccountForm child = new AccountForm();
        child.Text = "Account " + opened;
        child.MdiParent = this;
        child.Show();
    }

    private void Close_Click(object sender, EventArgs e)
    {
        if (ActiveMdiChild != null) ActiveMdiChild.Close();
    }

    private void Cascade_Click(object sender, EventArgs e) { LayoutMdi(MdiLayout.Cascade); }
    private void Tile_Click(object sender, EventArgs e) { LayoutMdi(MdiLayout.TileVertical); }
}

public class AccountForm : Form
{
    public AccountForm()
    {
        TextBox details = new TextBox();
        details.Multiline = true;
        details.Dock = DockStyle.Fill;
        Controls.Add(details);
    }
}
```

`Main` starts it with `Application.Run(new BankMainForm());`.

**How it works.** Each click on **Open** creates a new `AccountForm`. The line `child.MdiParent = this` places it inside the main form; without this line it would be an ordinary window on the desktop. A child is shown with `Show`, because `ShowDialog` is for modal dialogs and cannot show an MDI child. **Close** first tests `ActiveMdiChild`, since it is `null` when no child is open. **Cascade** and **Tile** only call `LayoutMdi`. When the user closes the parent, all children close too.

**When to choose MDI.** MDI suits programs in which one user compares several documents of the same kind, such as accounts in a bank. All windows stay together, and one menu serves them all. It is a poor choice when the user has two screens or needs only one document at a time. Then SDI, or a window with tabs, is clearer.

**Q14.** Marking points:

- What validation is and why (1 mark)
- `Validating`/`Validated` and `e.Cancel` (2 marks)
- `CausesValidation` and `AutoValidate` (2 marks)
- `ErrorProvider` and `ValidateChildren` (2 marks)
- Login form with correct code (3 marks)

Model answer: **Input validation** is checking data before it is used. Wrong data in a program leads to wrong results or exceptions, and it is much cheaper to stop it at the form than to correct it later. WinForms has no validator controls like those of ASP.NET. It uses events and a component.

**The events.** When the focus leaves a control, its events come in this order: `Leave`, `Validating`, `Validated`.

- `Validating` is for the check. Its parameter is a `CancelEventArgs`. If the value is wrong, the handler sets `e.Cancel = true`.
- `Validated` comes only if the value was accepted. It can be used for work with the good value.

**`CausesValidation`** belongs to the control that *receives* the focus. With `true`, the default, moving to it starts the validation of the control that was left. On a Cancel or Help button it must be `false`, or a user with a wrong value could not reach the button.

**`AutoValidate`** belongs to the form and decides what happens after a refusal:

- `EnablePreventFocusChange`: the user cannot leave the wrong control. A form behaves like this unless it is changed.
- `EnableAllowFocusChange`: the user may move on and correct the value later.
- `Disable`: nothing is checked on leaving; the code must ask.

**`ErrorProvider`** shows a small red icon beside a control. `SetError(control, message)` shows the icon, and an empty message removes it. The user reads the message by pointing at the icon. Unlike a message box, it does not interrupt the work, and several fields can show their errors together.

**`ValidateChildren()`** raises `Validating` again for the controls on the form. It returns `false` if one of them refused. It must be called before saving, because a box that the user never entered has not been checked.

**Example: login form.** `AutoValidate` is `EnableAllowFocusChange`.

| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: Login`; `AutoValidate: EnableAllowFocusChange` | FormClosing |
| TextBox | txtUser | | Validating |
| TextBox | txtPassword | `PasswordChar: *` | Validating |
| Button | btnLogin | `Text: Login` | Click |
| Button | btnCancel | `Text: Cancel`; `CausesValidation: False` | Click |
| ErrorProvider | errors | | |

```csharp
public partial class LoginForm : Form
{
    public LoginForm() { InitializeComponent(); }

    private void txtUser_Validating(object sender, CancelEventArgs e)
    {
        string message = txtUser.Text.Trim() == "" ? "User name is required." : "";
        errors.SetError(txtUser, message);
        e.Cancel = message != "";
    }

    private void txtPassword_Validating(object sender, CancelEventArgs e)
    {
        string message = txtPassword.TextLength < 8 ? "At least 8 characters." : "";
        errors.SetError(txtPassword, message);
        e.Cancel = message != "";
    }

    private void btnLogin_Click(object sender, EventArgs e)
    {
        if (!ValidateChildren()) return;
        MessageBox.Show("The input is complete. Now check the password.");
    }

    private void btnCancel_Click(object sender, EventArgs e) { Close(); }

    private void LoginForm_FormClosing(object sender, FormClosingEventArgs e)
    {
        e.Cancel = false;          // a wrong value must not block closing
    }
}
```

If the user presses **Login** at once, `ValidateChildren` raises both `Validating` events, two icons appear, and the method returns. After the corrections the icons disappear, and the login continues. **Cancel** works at any time, because it does not cause validation and the `FormClosing` handler allows the form to close.

Validation says only that the input has the right *form*. Whether the password is correct must be checked against stored data. Where possible, choose controls that make errors impossible, such as a drop-down list or a `NumericUpDown`.

**Q15.** Marking points:

- (a) Cause and remedy for freezing (2 marks)
- (b) Local `try`/`catch`, global handler, code (2 marks)
- (c) Form inheritance with a virtual step (2 marks)
- (d) Validation or a better control, code (2 marks)
- (e) One modeless instance or modal, code (1 mark)
- Order of work or conclusion (1 mark)

Model answer:

**(a) The frozen window.** All handlers run on the UI thread, which also runs the message loop. While one handler reads 5,000 files, no click and no paint message is handled, so the window looks dead. The reading must be cut into small parts. A timer can read, for example, 50 files at each `Tick` and then return, so that the loop works in between. The job then needs 5000 / 50 = 100 ticks, and a `ProgressBar` can show how far it is. If one single file is slow, `async`/`await` is the better tool. It is better still to read a patient's file only when that patient is opened. Then there is no long job at all.

**(b) The offline folder.** A missing network folder is an *expected* problem, so it must be caught where the file is used. The form stays open, the typed data stays in the boxes, and the user can try again:

| Control | Name | Properties | Event |
|---|---|---|---|
| Form | (form) | `Text: Patient`; `AutoValidate: EnableAllowFocusChange` | FormClosing |
| TextBox | txtPatient | `Multiline: True` | |
| TextBox | txtAge | | Validating |
| Button | btnSave | `Text: Save` | Click |
| Button | btnReminder | `Text: Reminder` | Click |
| Label | lblStatus | | |
| ErrorProvider | errors | | |

```csharp
public partial class PatientForm : Form
{
    private string path = @"\\server\patients\next.txt";

    public PatientForm() { InitializeComponent(); }

    private void btnSave_Click(object sender, EventArgs e)
    {
        if (!ValidateChildren()) return;        // needed for part (d)
        try
        {
            System.IO.File.WriteAllText(path, txtPatient.Text);
            lblStatus.Text = "Saved.";
        }
        catch (System.IO.IOException)
        {
            lblStatus.Text = "The folder is offline. Your data is still here. Try again.";
        }
        catch (UnauthorizedAccessException)
        {
            lblStatus.Text = "You have no permission to save here.";
        }
    }

    private void PatientForm_FormClosing(object sender, FormClosingEventArgs e)
    {
        e.Cancel = false;                       // a wrong age must not block closing
    }
}
```

For surprises, `Main` should also connect `Application.ThreadException` before `Application.Run`. This handler writes the exception to a log and shows a polite message. It does not replace the local `catch`, because it does not know what the user was doing.

**(c) Fifteen copies.** A new header means fifteen changes, and one will be forgotten. The common parts belong in one base form, `EntryForm`, with the header, the Save button and the status line. Each form inherits from it (visual inheritance) and overrides a virtual method `SaveRecord()` for its own data. The base form must not be abstract, since the designer could not show the derived forms. After a change to the base form, the project is built, and all fifteen forms have it.

**(d) The age box.** The best solution is a control that cannot hold "abc": a `NumericUpDown` with `Minimum` 0 and `Maximum` 120. If a text box must stay, its `Validating` event checks the value and an `ErrorProvider` shows the message:

```csharp
// add to PatientForm
private void txtAge_Validating(object sender, CancelEventArgs e)
{
    int age;
    bool good = int.TryParse(txtAge.Text, out age) && age >= 0 && age <= 120;
    errors.SetError(txtAge, good ? "" : "Age must be a number from 0 to 120.");
    e.Cancel = !good;
}
```

The Save handler in (b) calls `ValidateChildren()`, because a box that was never visited has not been checked. `AutoValidate` is `EnableAllowFocusChange`; otherwise a wrong age would lock the user in the box, away from Save and Reminder.

**(e) Ten reminder windows.** `Show()` is modeless, so the user can click the button again while the first window is open, and each click creates a new form. A field should remember the open window:

```csharp
// add to PatientForm
private ReminderForm reminder;

private void btnReminder_Click(object sender, EventArgs e)
{
    if (reminder == null || reminder.IsDisposed)
    {
        reminder = new ReminderForm();
        reminder.Show(this);
    }
    reminder.Activate();           // bring the only window to the front
}
```

`ShowDialog()` would also prevent copies, but it would block the patient form, and a reminder should not do that.

**Conclusion.** I would begin with (b), because it destroys data today, then (d), because wrong ages are dangerous in a clinic. After that come (a) and (e), which only waste time. (c) changes nothing for the user, but it makes all later work cheaper. All five problems have the same root: the program was written without thinking about the message loop, about failure and about reuse.

## Further reading
- Evangelos Petroutsos, *Mastering Visual Basic .NET* (BPB Publications): forms, controls, menus, graphics and custom controls from the VB.NET side (Sections 5.1 to 5.13).
- Jose Mojica, *C# & VB.NET Conversion Pocket Reference* (O'Reilly Media): events, delegates and `Handles` in both languages (Section 5.15).
