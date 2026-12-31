# Unit 5: WinForms — Summary

## Big ideas

- A form is a class derived from `Form`, split into two **partial** files: yours and `Designer.cs` with `InitializeComponent`. `Application.Run` starts the **message loop**; a long handler freezes the window.
- Choose controls that make wrong input impossible, and keep calculations in separate, testable classes (`MessBill`, `BarLayout`, `StudentRules`, `Bill`).
- Draw in `OnPaint` with `e.Graphics`, call `Invalidate()` when data changes, and dispose what you create. A WinForms `Timer` raises `Tick` every `Interval` milliseconds on the UI thread.
- `ShowDialog` is modal and returns a `DialogResult`; `Show` is modeless. MDI children (`MdiParent`) live inside a parent (`IsMdiContainer`).
- Validate in `Validating` with `ErrorProvider` and again with `ValidateChildren()`. An event is a guarded delegate. Catch expected exceptions in the handler; log the rest globally.

## Key terms

| Term | Meaning |
|----------------------|------------------------------------------------------------|
| Event-driven | Waiting for events and reacting to them |
| Partial class | One class whose code is split over several files |
| Message loop | Takes messages from the queue and passes them to windows; runs on the UI thread |
| Access / shortcut key | `&File` gives Alt+F / `ShortcutKeys` such as Ctrl+N runs a command at once |
| GDI+ | Windows drawing library used through `System.Drawing` |
| Dispose | Free an object's system resources at once (`using`) |
| SDI / MDI | One document per window / one parent with child windows |
| Modal / modeless | Blocks the other windows (`ShowDialog`) / does not (`Show`) |
| Visual inheritance | Deriving a form from another form of your own |
| Composite control | `UserControl` made of existing controls (extended: one control; custom-drawn: `Control`) |
| Delegate / event | Type that refers to methods / guarded delegate member: publisher raises, subscribers `+=` |

## Algorithms and code at a glance

| Task | Key code |
|----------------------|------------------------------------------------------------|
| Remove selected list items | `for (i = SelectedIndices.Count - 1; i >= 0; i--)`, never `foreach` |
| Context menu | `label.ContextMenuStrip = menu;` enable items in `Opening` |
| Repaint | Change the field, then `Invalidate()`; draw in `OnPaint(e)` |
| Bar top edge | `y = baseY - mark * 2` (80 → 230 − 160 = 70) |
| Countdown | Store `endTime`; each `Tick`: `Math.Ceiling((endTime - DateTime.Now).TotalSeconds)` |
| MDI child | `child.MdiParent = this; child.Show();` |
| Modal dialog | `using (d) { if (d.ShowDialog(this) == DialogResult.OK) … }` |
| Validation | `e.Cancel = Refuse(box, rule(text));` Save: `if (!ValidateChildren()) return;` |
| Global handlers | `Application.ThreadException +=` … before `Application.Run` |

## Mistakes to avoid

- Editing `Designer.cs` by hand, or setting `Text` when you meant `(Name)`.
- Adding a `ContextMenuStrip` without setting a control's `ContextMenuStrip` property.
- Drawing once with `CreateGraphics()` (gone after a minimise); not disposing your own pens; disposing `Pens.Black` or `e.Graphics`.
- `Interval = 60` for one minute (it is 60000 ms); `child.Show()` without `MdiParent`; reading a modeless dialog's data right after `Show()`.
- Trusting `Validating` alone: a box never visited was never checked. Forgetting `CausesValidation = false` on Cancel.
- Relying on `Application.ThreadException` instead of a local `try`.

## Exam checklist

- I can define event-driven programming, partial class, access and shortcut keys; say what to dispose in `OnPaint`; count ticks (`Interval = 250` → about 40 in 10 s). *(2 marks)*
- I can explain the message loop with a diagram, and why a long handler freezes the window. *(5 marks)*
- I can compare modal and modeless dialogs, and composite, extended and custom-drawn controls, with C# code. *(5 marks)*
- I can write an MDI program with menus to open, arrange and close children, and compare MDI with SDI. *(10 marks)*
- I can explain validation (`Validating`, `Validated`, `CausesValidation`, `AutoValidate`, `ErrorProvider`, `ValidateChildren`) with a form, and judge where exceptions belong. *(10 marks)*
