# Unit 3: Developing Console Application — Teacher Guide

## At a glance
**Hours:** 4 (four 60-minute sessions). Sessions 1 and 2 need a projector with Visual Studio and a Command Prompt. Sessions 3 and 4 work best in the lab.

**Learning objectives**
1. Identify the valid forms of `Main`.
2. Return an exit code and read it at the command prompt.
3. Read, count and validate command line arguments.
4. Compile with `csc` and Visual Studio, and add a reference.
5. Compare Build, Rebuild and Clean; Debug and Release; solution and project.
6. Create a menu-driven program that survives wrong input.

**Hardest ideas**
- **An exit code is invisible.** Students expect `return 1;` to print 1 (3.1).
- **`args[0]` is the first real argument.** The habit from C's `argv[0]` is strong (3.2).
- **`break` inside a `switch` does not end the loop** around it (3.4).

**Before Session 1, check on a lab PC**
- `csc` works in the Developer Command Prompt.
- The Debug-tab arguments disappear when you switch from Debug to Release. The notes mark this [verify].

## Session plan

### Session 1 (60 min): The entry point and exit codes (3.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 3 questions in "Before you start" | Before you start |
| 5-10 | The two library programs: one asks while it runs, one gets its input at the start | The big picture, Figure 3.1 |
| 10-25 | Mini-lecture: entry point, the table of eight forms and the rules. Live: rename `Main` to `main` and read error CS5001 together | 3.1, "Valid forms of Main" |
| 25-32 | "Your turn" in pairs: which of (b) to (e) are valid? | 3.1 |
| 32-42 | Live demo: `CheckFile`, with `echo %ERRORLEVEL%` after each run. | 3.1, Figure 3.2 |
| 42-49 | ConcepTest 1: vote, pair discussion, re-vote | 3.1 misconception |
| 49-55 | `async Main`: run `AsyncDemo`; stress "only if you need `await`" | 3.1, "async Main" |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min): Command line parameters (3.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.1 "Check yourself" Q1-Q3 | 3.1 |
| 5-17 | Mini-lecture: `args`, `args.Length`, quotes. Run `ShowArgs`; students predict each output first | 3.2, Figure 3.3 |
| 17-24 | ConcepTest 2: vote, pair discussion, re-vote | 3.2 misconception |
| 24-32 | `Parse` and `TryParse`: cover the last two columns of the table and let students guess | 3.2 |
| 32-44 | Worked example `Average.exe`: check count, convert, check range, calculate | 3.2 |
| 44-48 | Demo: set the arguments in Visual Studio, Ctrl+F5 | 3.2 |
| 48-55 | Pairs start "Your turn" (`Fee.exe`); finish at home | 3.2 |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min): Compiling and building (3.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.2 "Check yourself" Q1-Q3 | 3.2 |
| 5-20 | Compile `GradeLib.dll` and `Report.exe` by hand. Then leave out `/reference` and read error CS0246 | 3.3, "Compiling with csc" |
| 20-35 | Students build the same thing as a solution, following the five steps | 3.3, Figure 3.4 |
| 35-45 | Mini-lecture: `bin`, `obj`, the three build commands, Debug and Release. Run `BuildMode` from both folders | 3.3, Figure 3.5 |
| 45-52 | ConcepTest 3: vote, pair discussion, re-vote | 3.3 misconception |
| 52-55 | 3.3 "Check yourself" Q1, on paper | 3.3 |
| 55-60 | Exit ticket, Session 3 | |

### Session 4 (60 min): Menu-driven programs (3.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.3 "Check yourself" Q2 and Q3 | 3.3 |
| 5-13 | Which statement for which need? Cover the middle column of the table; students fill it | 3.4 |
| 13-28 | Build `MarksMenu` in three stages: the loop, the `switch`, then `ReadInt`. Trace the sample run on Figure 3.6 | 3.4, Figure 3.6 |
| 28-40 | In-class activity: "Break the menu" | 3.4 |
| 40-47 | ConcepTest 4: vote, pair discussion, re-vote | 3.4 misconception |
| 47-55 | Pairs: Practice Q10 (five faults), one fault per pair, then share | Practice questions |
| 55-60 | Exit ticket, Session 4 | |

If time is short, set Q10 and the `Canteen.exe` "Your turn" as homework. Keep the activity.

## ConcepTests
After each answer, the wrong options are listed with the false belief that leads to each one. Outputs 1, 2 and 4 were checked by running the code; 3 follows from the two output folders in 3.3.

**ConcepTest 1.** `static int Main() { Console.WriteLine("Error"); return 3; }` What appears on the screen?
A. `Error`  B. `Error`, then `3`  C. `3`  D. Nothing, because the program failed
**Answer: A.** B: the exit code is printed. C: `return` prints and replaces other output. D: a non-zero code cancels the program's output.

**ConcepTest 2.** A program is started with `ShowArgs.exe Hari "Lake Side" 44`. What is in `args[1]`?
A. `Hari`  B. `Lake`  C. `Lake Side`  D. `"Lake Side"`, with the quotes
**Answer: C.** A: counts the program name as `args[0]`, as in C. B: splits at every space and ignores the quotes. D: the quotes stay in the string.

**ConcepTest 3.** Yesterday you built a program in Release. Today, with Debug selected on the toolbar, you change its message and press Build. You run `bin\Release\App.exe`. What do you see?
A. The new message  B. The old message  C. An error: file not found  D. Both messages
**Answer: B.** A: Build updates both folders. C: a Debug build deletes the Release output. D: output is added to the old file.

**ConcepTest 4.** What does this print?

```csharp
int n = 0;
while (n < 3)
{
    n++;
    switch (n)
    {
        case 1: Console.Write("A "); break;
        case 2: Console.Write("B "); break;
        default: Console.Write("C "); break;
    }
}
```

A. `A`  B. `A B`  C. `A B C`  D. `A A A`
**Answer: C.** A: `break` ends the `while` loop. B: stops when `n` is 3, forgetting that the test came before `n++`. D: `switch` always starts again at the first case.

## In-class activity
**"Break the menu"** (12 min, Session 4, pairs)

Each pair runs `MarksMenu`, chooses 1 (Add mark) and tries the inputs below. They write a prediction *before* pressing Enter.

| Typed at `Mark:` | Prediction | Result |
|---|---|---|
| (only Enter) | | Refused |
| `45` with a space before and after | | Accepted as 45 |
| `45.5` | | Refused |
| `-1` | | Refused |
| `101` | | Refused |
| `+40` | | Accepted as 40 |

Hide the last column until the end. "Refused" means that the message `Enter a number from 0 to 100.` appears and the program asks again. After an accepted mark, choose 1 again.

**Expected output:** a filled table, and one sentence for each refused input naming the test that failed. Empty text and `45.5` fail `TryParse`; `-1` and `101` pass it but fail the range test.

## Exit ticket
**Session 1**
1. Write a `Main` heading for a program that must return an exit code and takes no arguments. *(`static int Main()`)*
2. What does exit code 0 mean? *(success, by convention)*

**Session 2**
1. What is `args.Length` for `Copy.exe a.txt "b c.txt"`? *(2)*
2. Why do we test `args.Length` before using `args[0]`? *(with no arguments, `args[0]` throws `IndexOutOfRangeException`)*

**Session 3**
1. Which file describes a project, and which describes a solution? *(`.csproj`; `.sln`)*
2. Which folder do you copy from for a customer, and what must go with the `.exe`? *(`bin\Release`; the libraries it needs)*

**Session 4**
1. Why is `do`-`while` a good loop for a menu? *(the menu appears at least once)*
2. What does `break` in `case 3` leave? *(only the `switch`)*

## Common sticking points
- **Where did the exit code go?** It goes to Windows, not to the screen. Run `CheckFile`, then type `echo %ERRORLEVEL%` immediately; another command in between may change the value.
- **Forgetting that arguments are strings.** Write `"72" + "65"` on the board and ask for the result (`7265`).
- **Solution, project, assembly.** Draw a folder (solution) with two recipes (projects). Each recipe makes one dish (assembly).
- **Why `while (true)` is not a bug.** Ask: "Where is the way out?" In `ReadInt` it is `return`.
- **Why `long` in Q7, Q11 and Q13?** Two valid `int` values can still overflow silently when added or multiplied.

## Assignment idea
**Electricity bill calculator** (one week, individual). Write `Bill.exe`. Use these practice rates: the first 50 units cost Rs. 5 each, and every unit above 50 costs Rs. 8. `Bill.exe 120` prints the bill and returns 0; wrong input prints a usage message and returns 1. With no arguments, the program shows a menu: 1. Calculate a bill, 2. Show the total of all bills so far, 3. Exit. Put the calculation in a class library and submit the Release build and the source, without `obj`.

Test values: 30 units → Rs. 150; 50 units → Rs. 250; 120 units → Rs. 810.

| Criterion | Marks |
|---|---|
| Correct bill for the three test values | 3 |
| Argument checking with `TryParse`, usage message and exit codes | 2 |
| Menu loop that ends only on Exit and refuses wrong input | 2 |
| Class library with a project reference | 2 |
| Release build submitted, with the library beside the `.exe` | 1 |
