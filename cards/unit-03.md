# Unit 3: Developing Console Application — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 3.1 Main and exit codes | 60 min | Easy | expecting `return 1;` to print 1 | Report failure with an exit code |
| 3.2 Command line arguments | 60 min | Medium | treating `args[0]` as the program name | `Fee.exe` with checks and exit codes |
| 3.3 Compiling and building | 60 min | Medium | old `bin\Release` after a Debug build | Library + program, by `csc` and in VS |
| 3.4 Menu-driven programs | 60 min | Medium | `break` in a `switch` ending the loop | Bank menu with full validation |

**Needs from before:** Unit 1 (`csc`, assemblies, references), Unit 2 (loops, `switch`, arrays, methods, `try`/`catch`). **Sets up:** Unit 4 (data and methods move into classes); Unit 5 (WinForms also starts at `Main`; same builds and references).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.1 Main and exit codes

*60 min · Session 1 · Easy*

::: keyidea
Every C# program starts at one static method named `Main`. It can return an `int`, the exit code, which goes to the operating system: 0 means success.
:::

**Open with.** The library's two programs: one runs at 11 p.m. with nobody at the keyboard, one shows a librarian a menu at 10 a.m. How does Windows start the first, and learn whether it worked?

**Board example.** Draw the 2 × 4 table of forms (`void`/`int`/`Task`/`Task<int>`, with or without `string[] args`). Rename `Main` to `main` live and read error CS5001. Then run `CheckFile` and type `echo %ERRORLEVEL%` after each run: 1 when `students.txt` is missing, 0 after creating it.

**Ask the class.**

1. "`static int Main() { Console.WriteLine("Error"); return 3; }` What appears on the screen?" → **`Error` only**. "Error, then 3" means they think the exit code is printed.
2. "Is `static void main()` an entry point?" → **no**: C# is case-sensitive. Yes means they read past the name.
3. "Why must `Main` be `static`?" → **no object of the class exists yet when the CLR calls it**.

::: misconception
"The exit code is printed on the screen." `return 1;` shows nothing. Run `CheckFile`, then `echo %ERRORLEVEL%` *immediately*: another command in between may change the value. Print your own message too.
:::

**Check before moving on.** "Write a `Main` heading that returns an exit code and takes no arguments." (`static int Main()`)

**Assign.**

- **Easy:** Practice Q1, Q2, Q3.
- **Core:** 3.1 Check yourself question 2: a scheduled job prints "Error" from `static void Main()` and the scheduler records success. Explain why and rewrite `Main`. *Rubric: void gives 0 explained (2), `int Main` with `return 1` (2), message still printed (1).*
- **Stretch:** Write `static async Task<int> Main()` that awaits `Task.Delay(1000)` and returns 0. Say in one line when this form is worth using (only when `Main` needs `await`).

**Use.** Notes 3.1, Figure 3.2 · Exam: Q1, Q2, Q3, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.2 Command line arguments

*60 min · Session 2 · Medium*

::: keyidea
Arguments arrive as strings in `args`, without the program name. Check `args.Length` first, convert with `TryParse`, and only then use the values.
:::

**Open with.** `ping google.com` works for any address because you give the address when you start it. Write `"72" + "65"` on the board and ask for the result (`7265`): arguments are text.

**Board example.** Run `ShowArgs` three ways; students predict first. `Sita Sharma 72` → count 3; `"Sita Sharma" 72` → count 2, quotes removed; no arguments → count 0. Then `Average.exe`: check count (exit 1), loop from index 1 with `TryParse` and range test (exit 2), cast to `double`: (72 + 65 + 90) / 3 = 75.67.

**Ask the class.**

1. "`ShowArgs.exe Hari "Lake Side" 44`: what is in `args[1]`?" → **`Lake Side`**. `Hari` means the C `argv[0]` habit; `Lake` means they ignore quotes; quotes kept means they think the quotes stay.
2. "`args.Length` for `Copy.exe a.txt "b c.txt"`?" → **2**.
3. "What does `int.TryParse("72.5", out n)` give?" → **`false`, n = 0**. "Exception" means they are mixing it up with `Parse`.

::: misconception
"`args[0]` is the program name." True for `argv[0]` in C, not in C#. Skip `args[0]` and you lose real input. Also: Visual Studio's Debug-tab arguments are not stored in the `.exe`, so a double-click gets none.
:::

**Check before moving on.** "Why test `args.Length` before using `args[0]`?" (with no arguments, `args[0]` throws `IndexOutOfRangeException`)

**Assign.**

- **Easy:** Practice Q5, Q6.
- **Core:** "Your turn" `Fee.exe <fee> <discountPercent>`: `Fee.exe 1500 10` prints `Net fee: 1350`; wrong input prints a usage message and returns 1. *Rubric: count checked (1), `decimal.TryParse` for both (2), discount 0-100 enforced (1), correct result and exit code (1).*
- **Stretch:** Practice Q7 (sum of all integer arguments, reporting bad ones).

**Use.** Notes 3.2, Figure 3.3, Parse/TryParse table · Exam: Q5, Q6, Q7, Q11, Q13. Settings note: Debug-tab arguments per configuration [verify].

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.3 Compiling and building

*60 min · Session 3 · Medium*

::: keyidea
A project builds into one assembly; a solution groups projects. MSBuild runs the compiler for each, in Debug (for you) or Release (for users), into `bin\Debug` or `bin\Release`.
:::

**Open with.** "In a lab exam or on a server there may be no Visual Studio window. What really happens when you press Build?" Compiling is one step inside building.

**Board example.** In the Developer Command Prompt: `csc /target:library /out:GradeLib.dll Grader.cs`, then `csc /reference:GradeLib.dll /out:Report.exe Program.cs`, run → `85: Distinction`, `62: First Division`, `31: Fail`. Drop `/reference` and read CS0246. Then build the same as a solution (Figure 3.4) and run `BuildMode` from both folders: only Debug prints `[test] program started`.

**Ask the class.**

1. "Yesterday you built in Release. Today, Debug selected, you change the message and Build. You run `bin\Release\App.exe`. What do you see?" → **the old message**. "New" means they think Build updates both folders.
2. "Which file describes a project, and which a solution?" → **`.csproj`; `.sln`**.
3. "Build twice with no change: why is the second faster? Would Rebuild be?" → **Build compiles only what changed; Rebuild cleans and compiles everything each time**.

::: misconception
"I changed the code, so `bin\Release` is new." Draw a folder (solution) holding two recipes (projects); each recipe makes one dish (assembly), on one shelf per configuration. Before delivery: select Release, Rebuild, copy from `bin\Release` with the libraries.
:::

**Check before moving on.** "Which folder do you copy for a customer, and what goes with the `.exe`?" (`bin\Release`; the libraries it needs)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** Practice Q9: solution vs project, and using a class library both in Visual Studio and with `csc`. *Rubric: project/solution (2), class library defined (1), VS steps with Add Reference (1), correct `csc` commands (1).*
- **Stretch:** Practice Q8: Debug vs Release, with a `#if DEBUG` example and why the customer gets Release.

**Use.** Notes 3.3, Figures 3.4, 3.5, csc options table · Lab: introduction to IDE · Exam: Q4, Q8, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.4 Menu-driven programs

*60 min · Session 4 · Medium*

::: keyidea
A robust console program is a loop around a `switch`, with every input passing through one validating method before it is used.
:::

**Open with.** Cover the middle column of the "Need / Statement" table: menu at least once, one action from many, ask until valid. Students fill in `do`-`while`, `switch`, `while (true)`.

**Board example.** Build `MarksMenu` in three stages: the `do`-`while` loop, the `switch`, then `ReadInt(prompt, min, max)` with `TryParse && number >= min && number <= max`. Trace the sample run on Figure 3.6: "five" and 120 are refused; marks 72 and 35 give `average: 53.50`, passed 1.

**Ask the class.**

1. "`n` from 0; `while (n < 3) { n++; switch (n) { case 1: A; case 2: B; default: C } }`, each case with `break`. Output?" → **`A B C`**. "`A`" means they think `break` ends the `while`.
2. "Why is `do`-`while` good for a menu?" → **the menu appears at least once**.
3. "Why does `ReadInt` use `while (true)`, not `for`?" → **the number of wrong tries is unknown**; the way out is `return`.

::: misconception
"`break` in `case 3` ends the menu loop." `break` leaves the *nearest* `switch` or loop: here the `switch`. End the loop with its condition (`choice != 3`) or `return`. Ask: "Where is the way out?"
:::

**In-class activity (12 min, pairs, "Break the menu").** Run `MarksMenu`, choose 1, predict then try: only Enter, ` 45 `, `45.5`, `-1`, `101`, `+40`. (*Refused, 45, refused, refused, refused, 40*.) Name the failed test: empty and `45.5` fail `TryParse`; `-1` and `101` fail the range.

**Check before moving on.** "What does `break` in `case 3` leave?" (only the `switch`)

**Assign.**

- **Easy:** Practice Q10 (five faults in a menu).
- **Core:** Teacher guide *Electricity bill* `Bill.exe`: first 50 units Rs. 5, above 50 Rs. 8; arguments or menu; library; Release build. Tests: 30 → 150, 50 → 250, 120 → 810. *Rubric (10): bills (3), `TryParse` and exit codes (2), menu loop (2), library reference (2), Release with `.dll` (1).*
- **Stretch:** Practice Q13 (`Fine.exe` nightly job: judge and redesign).

**Use.** Notes 3.4, Figure 3.6 · Lab: error handling · Exam: Q10, Q12, Q13.
