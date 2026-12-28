# Unit 3: Developing Console Application

## Learning objectives
By the end of this unit you will be able to:

1. Identify the valid forms of `Main` and explain why each form is used. *(Understand)*
2. Return an exit code from a program and read it at the command prompt. *(Apply)*
3. Write programs that read, count and validate command line arguments. *(Apply)*
4. Compile programs with `csc` and with Visual Studio, and add a reference to a library. *(Apply)*
5. Compare Build, Rebuild and Clean, Debug and Release, and solution and project. *(Analyse)*
6. Create a menu-driven console program that survives wrong input. *(Create)*

## Before you start
- Creating and running a console project, `csc.exe`, assemblies and references (Unit 1, Sections 1.2, 1.3 and 1.6).
- `if`, `switch` and the loops (Unit 2, Section 2.5); arrays (2.6); methods (2.7).
- Exceptions with `try`/`catch` (2.8) and static members (2.9).

::: check
1. What does the C# compiler `csc.exe` produce: machine code or something else? What turns it into machine code?
2. Which loop always runs its body at least once?
3. What happens to a running program if a statement throws an exception and nothing catches it?
:::

## The big picture
Every night at 11 p.m. the college library wants a list of late books. Nobody sits at the computer then. Windows must start the program, tell it which date to check, and learn afterwards whether it worked. At 10 a.m. a librarian opens a different program, sees a menu, types numbers and sometimes types nonsense.

Both are **console applications**: programs that read text from the keyboard and write text to a command window, with no buttons or forms. The first gets its input when it starts; the second asks while it runs. They are also the quickest way to learn how any .NET program starts, is built and makes decisions. Figure 3.1 shows the four topics.

```mermaid
%% caption: Figure 3.1 — Concept map of Unit 3
mindmap
  root((Console application))
    3.1 Main
      Valid forms
      Exit codes
      async Main
    3.2 Arguments
      args array
      Quotes
      TryParse
    3.3 Building
      csc and MSBuild
      Debug and Release
      References
    3.4 Control statements
      Menu loop
      Input validation
```

## 3.1 Entry Point Method - Main
A program may hold hundreds of methods. Which one runs first? And when the program ends, how can Windows know if it succeeded?

::: definition
The **entry point** is the method where the CLR starts running a program. In C# it is a static method named `Main`.

An **exit code** (or return code) is a whole number that a program gives to the operating system when it ends. By convention `0` means success and any other number means a problem.
:::

In plain words: `Main` is the front door of the program, and the exit code is the note it leaves when it goes out.

### Valid forms of Main
You may choose two things: whether `Main` returns an `int`, and whether it accepts arguments. Each choice also has an asynchronous form, explained below.

| | No arguments | With arguments |
|---|---|---|
| Returns nothing | `static void Main()` | `static void Main(string[] args)` |
| Returns exit code | `static int Main()` | `static int Main(string[] args)` |
| Async, no exit code | `static async Task Main()` | `static async Task Main(string[] args)` |
| Async, with exit code | `static async Task<int> Main()` | `static async Task<int> Main(string[] args)` |

The rules behind the table:

- `Main` must be `static`, because the CLR calls it before any object of your class exists.
- The name is exactly `Main`. With `main` the compiler reports error CS5001: no suitable entry point.
- The access modifier does not matter. `private` (the default) and `public` both work.
- The parameter name `args` is only a habit; the type must be `string[]`.
- If two classes both have a valid `Main`, the compiler reports error CS0017. Choose one with **Project Properties > Application > Startup object**, or with the `/main` option of `csc`.

### Returning an exit code
With `void Main`, a program that ends normally gives exit code `0`. With `int Main`, you decide the number.

::: {.example title="A program that reports success or failure"}
A nightly job needs the file `students.txt`. The program must tell Windows if the file is missing.

```csharp
using System;
using System.IO;

namespace CheckFile
{
    class Program
    {
        static int Main()
        {
            if (!File.Exists("students.txt"))
            {
                Console.WriteLine("students.txt not found.");
                return 1;                       // problem
            }
            string[] lines = File.ReadAllLines("students.txt");
            Console.WriteLine("Students: " + lines.Length);
            return 0;                           // success
        }
    }
}
```

Sample run in the Windows Command Prompt:

```text
C:\Labs>CheckFile.exe
students.txt not found.
C:\Labs>echo %ERRORLEVEL%
1
C:\Labs>echo Sita>students.txt
C:\Labs>echo Ram>>students.txt
C:\Labs>CheckFile.exe
Students: 2
C:\Labs>echo %ERRORLEVEL%
0
```

1. The file does not exist at first, so `return 1` ends `Main`, and with it the program.
2. `%ERRORLEVEL%` holds the exit code of the last program. (In PowerShell, use `$LASTEXITCODE`.)
3. The two `echo` lines with `>` and `>>` create the file and add a second line to it.
4. Now the file has two lines, so the program prints 2 and returns 0.
:::

To end the program from another method, call `Environment.Exit(1);`. It stops the program at once with that exit code.

### async Main
Some work is mostly waiting: for a web server, a file or a database. In C# such work is done by *asynchronous* methods. An **asynchronous method** is marked `async` and returns a **`Task`**, an object that represents work still in progress. The keyword **`await`** pauses the method until the task finishes, without keeping a thread busy.

`await` is allowed only inside an `async` method. Since **C# 7.1**, `Main` itself may be `async`:

```csharp
using System;
using System.Threading.Tasks;

namespace AsyncDemo
{
    class Program
    {
        static async Task<int> Main()
        {
            Console.WriteLine("Contacting server...");
            await Task.Delay(1000);      // stands for one second of real waiting
            Console.WriteLine("Server replied.");
            return 0;                    // becomes the exit code
        }
    }
}
```

```text
C:\Labs>AsyncDemo.exe
Contacting server...
Server replied.
```

The second line appears after about one second. The return type must be `Task` or `Task<int>`; `async void Main` is not accepted. Behind the scenes the compiler writes a hidden ordinary entry point that calls your `Main` and waits for its task. You need this form only when `Main` uses `await`. Figure 3.2 shows the life of any console program.

```mermaid
%% caption: Figure 3.2 — From start to exit code
sequenceDiagram
  participant W as Windows
  participant C as CLR
  participant M as Main
  W->>C: start Report.exe
  C->>M: call Main(args)
  M->>M: run statements
  M-->>C: return 0
  C-->>W: exit code 0
```

::: try
Which of these can be an entry point? (a) `public static void Main()`; (b) `static void main()`; (c) `static string Main()`; (d) `static async Task Main(string[] a)`; (e) `static int Main(string args)`. The first is done for you: (a) is valid, because the access modifier does not matter and "void, no arguments" is in the table.
:::

::: misconception
**"The exit code is printed on the screen."** The word "return" makes this tempting. `return 1;` shows nothing. The number goes silently to the operating system; you must print your own message as well.
:::

::: keyidea
Every C# program starts at one static method named `Main`, and it can return an `int` that tells the operating system how the program ended.
:::

::: check
1. Explain why `Main` must be `static`.
2. A scheduled program fails, but the scheduler records "success". The programmer wrote `static void Main()` and printed "Error" on the screen. What went wrong, and what would you change?
3. Give one reason to write `static async Task Main()` instead of `static void Main()`.
:::

## 3.2 Command line parameters
You have typed `copy a.txt b.txt` or `ping google.com`. The same `ping` program works for any address, because you give it the address when you start it. How does a C# program receive such values?

::: definition
**Command line parameters** (or command line arguments) are the values typed after the program's name when it is started. C# passes them to `Main` as an array of strings, usually named `args`.
:::

The operating system gives the CLR one line of text. The CLR cuts it into pieces at the spaces and stores the pieces in `args`. Three facts follow:

- **Everything is a string.** `72` arrives as `"72"`; you must convert it before doing arithmetic.
- **Counting starts at 0**, and `args.Length` is the number of arguments. With no arguments, `args` is an empty array (length 0), not `null`.
- **The program's name is not included.** In C, `argv[0]` is the program name; in C#, `args[0]` is the first real argument.

### Spaces and quotes
A space separates arguments. To keep a space *inside* one argument, put it in double quotes. This program shows what `Main` receives; the square brackets make the edges of each string visible.

```csharp
using System;

namespace ShowArgs
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("Count: " + args.Length);
            for (int i = 0; i < args.Length; i++)
                Console.WriteLine("args[" + i + "] = [" + args[i] + "]");
        }
    }
}
```

```text
C:\Labs>ShowArgs.exe Sita Sharma 72
Count: 3
args[0] = [Sita]
args[1] = [Sharma]
args[2] = [72]
C:\Labs>ShowArgs.exe "Sita Sharma" 72
Count: 2
args[0] = [Sita Sharma]
args[1] = [72]
C:\Labs>ShowArgs.exe
Count: 0
```

The quotes are removed; they only group the words. Figure 3.3 shows the second command.

```mermaid
%% caption: Figure 3.3 — How a command line becomes args
flowchart LR
  L["ShowArgs.exe #quot;Sita Sharma#quot; 72"] --> S["Split at spaces outside quotes"]
  S --> N["Program name: left out"]
  S --> A["args 0: Sita Sharma"]
  S --> B["args 1: 72"]
```

One trap: a backslash just before a closing quote turns that quote into an ordinary character. So `"C:\My Reports\"` arrives as `C:\My Reports"`, with a quote at the end, and later arguments may be joined to it. Leave out the last backslash, or double it: `"C:\My Reports\\"`.

### Converting safely with TryParse
`int.Parse("abc")` throws an exception. Users make typing mistakes every day, so a wrong argument is not a surprise. `int.TryParse` is made for this: it returns `true` or `false` and puts the number in an `out` variable. (An **`out` parameter** is one through which a method hands back an extra result.)

| Text | `int.Parse(text)` | `int.TryParse(text, out int n)` |
|---|---|---|
| `"72"` | returns 72 | `true`, n = 72 |
| `"abc"`, `""` or `"72.5"` | throws `FormatException` | `false`, n = 0 |
| `"99999999999"` (too big) | throws `OverflowException` | `false`, n = 0 |
| `null` | throws `ArgumentNullException` | `false`, n = 0 |

For amounts with decimals, `decimal.TryParse` and `double.TryParse` work the same way.

::: {.example title="Average marks from the command line"}
**Problem.** Write `Average.exe`. The first argument is a student's name; the rest are marks from 0 to 100. Print the average and Pass (40 or more) or Fail. Handle wrong input.

```csharp
using System;

namespace Average
{
    class Program
    {
        static int Main(string[] args)
        {
            if (args.Length < 2)                          // 1. enough arguments?
            {
                Console.WriteLine("Usage: Average.exe <name> <mark> [<mark> ...]");
                return 1;
            }

            int total = 0;
            for (int i = 1; i < args.Length; i++)         // 2. skip the name
            {
                int mark;
                if (!int.TryParse(args[i], out mark) || mark < 0 || mark > 100)
                {
                    Console.WriteLine("Not a valid mark: " + args[i]);
                    return 2;                             // 3. different problem
                }
                total += mark;
            }

            double average = (double)total / (args.Length - 1);
            string result = average >= 40 ? "Pass" : "Fail";
            Console.WriteLine(args[0] + ": " + average.ToString("F2") + " " + result);
            return 0;
        }
    }
}
```

```text
C:\Labs>Average.exe "Sita Sharma" 72 65 90
Sita Sharma: 75.67 Pass
C:\Labs>Average.exe Ram 72 abc
Not a valid mark: abc
C:\Labs>echo %ERRORLEVEL%
2
C:\Labs>Average.exe
Usage: Average.exe <name> <mark> [<mark> ...]
```

1. **Check the count first.** Reading `args[0]` of an empty array throws `IndexOutOfRangeException`. A *usage message* tells the user the correct form; `[ ]` marks optional parts.
2. **Loop over the marks.** They start at index 1. Because `||` stops at the first true part, the range is tested only when the conversion worked.
3. **Use different exit codes** (1 = too few arguments, 2 = bad mark), so a calling script knows the reason.
4. **Calculate.** $(72 + 65 + 90) / 3 = 227 / 3 = 75.67$. Without `(double)`, integer division would give 75.
:::

### Setting arguments in Visual Studio
When you press F5 you do not type a command line. Give Visual Studio the arguments instead:

1. In **Solution Explorer**, right-click the project and choose **Properties**.
2. Open the **Debug** tab. Under **Start options**, find **Command line arguments**.
3. Type only the arguments, without the program name: `"Sita Sharma" 72 65 90`.
4. Save, then press **Ctrl+F5** (run without debugging).

The arguments are saved for the selected configuration (Debug or Release, Section 3.3), so enter them again if you switch. [verify]

The setting is only for testing inside Visual Studio. It is not stored in the `.exe`, so your users must still type their own arguments.

::: {.example title="Same thing in VB.NET"}
In VB.NET the entry point with an exit code is a `Function Main`:

```vb
Imports System

Module AverageVb
    Function Main(args As String()) As Integer
        If args.Length < 2 Then
            Console.WriteLine("Usage: AverageVb.exe <name> <mark> [<mark> ...]")
            Return 1
        End If
        Dim total As Integer = 0
        For i As Integer = 1 To args.Length - 1
            Dim mark As Integer
            If Not Integer.TryParse(args(i), mark) Then
                Console.WriteLine("Not a valid mark: " & args(i))
                Return 2
            End If
            total += mark
        Next
        Dim average As Double = total / (args.Length - 1)
        Console.WriteLine(args(0) & ": " & average.ToString("F2"))
        Return 0
    End Function
End Module
```

```text
C:\Labs>AverageVb.exe "Sita Sharma" 72 65 90
Sita Sharma: 75.67
```

Array items use round brackets, `args(i)`. In VB.NET `/` always gives a decimal result, so no cast is needed. To keep the box short, the 0 to 100 check is left out.
:::

::: try
Write `Fee.exe <fee> <discountPercent>`. `Fee.exe 1500 10` must print `Net fee: 1350`. Wrong input must print a usage message and return 1. Start like this, then finish the program:

1. Check `args.Length != 2`.
2. Convert both arguments with `decimal.TryParse`.
3. Reject a discount below 0 or above 100.
:::

::: misconception
**"`args[0]` is the program name."** This is true for `argv[0]` in C, so the habit is strong. In C#, `args[0]` is the first value the user typed after the name. If you skip it, you lose real input.
:::

::: keyidea
Arguments arrive as strings in `args`: check `args.Length` first, then convert with `TryParse`, and only then use the values.
:::

::: check
1. What are `args.Length` and `args[2]` for `Send.exe Ram "New Baneshwor" 9800000000 urgent`?
2. Your program works in Visual Studio but prints the usage message when a friend double-clicks the `.exe`. Explain why.
3. What goes wrong if you write `int n = int.Parse(args[0]);` as the first line of `Main`? Name two different failures.
:::

## 3.3 Compiling and Building Projects
You press one key and Visual Studio makes an `.exe`. But in a lab exam, on a server or in an automatic nightly build there may be no Visual Studio window. What really happens when you press that key?

::: definition
**Compiling** is translating source code into an assembly, done by a compiler such as `csc.exe`.

**Building** is the whole process of producing a runnable program: compiling every project in the right order and copying the results and needed libraries to the output folder. Visual Studio uses the **MSBuild** tool for this.
:::

Compiling is one step inside building.

### Compiling with csc
Open **Start > Developer Command Prompt for VS**. It is a normal command window in which `csc` and `msbuild` can be found. Use `cd` to go to your folder, then:

| Command or option | Effect |
|---|---|
| `csc Program.cs` | Makes `Program.exe` in the current folder |
| `csc *.cs` | Compiles all `.cs` files together into one `.exe` |
| `/out:Report.exe` | Chooses the output file name |
| `/target:library` | Makes a `.dll` instead of an `.exe` (`/t:library`) |
| `/target:winexe` | Makes a Windows program with no console window |
| `/reference:GradeLib.dll` | Uses the types in another assembly (`/r:`) |
| `/debug` | Also makes a `.pdb` file, which links MSIL to source lines |
| `/optimize` | Asks for faster code (`/o`) |
| `/define:DEBUG` | Defines a symbol for `#if` |
| `/langversion:7.3` | Limits the language to C# 7.3 |
| `/nologo` | Hides the compiler's heading lines |

`csc` itself does not read your project's settings. Add `/langversion:7.3` if you want the same limit as in a .NET Framework project.

::: {.example title="A library and a program, by hand"}
**Problem.** The grading rule is used by many programs, so put it in a class library. A **class library** is a `.dll` with classes but no entry point.

```csharp
// File: Grader.cs
namespace GradeLib
{
    public static class Grader
    {
        public static string GetGrade(int marks)
        {
            if (marks >= 80) return "Distinction";
            if (marks >= 60) return "First Division";
            if (marks >= 40) return "Pass";
            return "Fail";
        }
    }
}
```

```csharp
// File: Program.cs
using System;
using GradeLib;            // short names; the reference loads the assembly

namespace ReportApp
{
    class Program
    {
        static void Main()
        {
            int[] marks = { 85, 62, 31 };
            foreach (int m in marks)
                Console.WriteLine(m + ": " + Grader.GetGrade(m));
        }
    }
}
```

```text
C:\Labs>csc /nologo /target:library /out:GradeLib.dll Grader.cs
C:\Labs>csc /nologo /reference:GradeLib.dll /out:Report.exe Program.cs
C:\Labs>Report.exe
85: Distinction
62: First Division
31: Fail
```

1. Compile the library first, because the program needs it. `/target:library` is required: there is no `Main`.
2. Compile the program with a reference. Without it you get error CS0246: the namespace `GradeLib` could not be found.
3. Run it. `GradeLib.dll` must stay beside `Report.exe`, because the CLR loads it at run time.
:::

### Solution and project in Visual Studio
Typing these commands for twenty files is slow, so Visual Studio keeps the list for you.

::: definition
A **project** is a set of source files, references and settings that builds into *one* assembly. It is described by a `.csproj` file (`.vbproj` for VB.NET).

A **solution** is a container for one or more related projects. It is described by a `.sln` file.
:::

```mermaid
%% caption: Figure 3.4 — One solution, two projects, two assemblies
flowchart TB
  S["College.sln"] --> P1["GradeLib.csproj"]
  S --> P2["ReportApp.csproj"]
  P2 -. reference .-> P1
  P1 --> D1["GradeLib.dll"]
  P2 --> D2["ReportApp.exe"]
  D1 -. copied beside .-> D2
```

To make the solution of Figure 3.4:

1. **File > New > Project > Console App (.NET Framework)**. Name the project `ReportApp` and the solution `College`.
2. Right-click the solution > **Add > New Project > Class Library (.NET Framework)**. Name it `GradeLib` and write the `Grader` class there.
3. In `ReportApp`, right-click **References > Add Reference**. Choose **Projects** and tick `GradeLib`. Use **Assemblies** for Framework libraries such as `System.Windows.Forms`, and **Browse** for a `.dll` file that you received.
4. Right-click `ReportApp` > **Set as Startup Project**: this is the one F5 runs.
5. Press **Ctrl+Shift+B** to build the solution. MSBuild follows the reference, so it builds `GradeLib` first.

### bin, obj and the three build commands
Building fills two folders inside each project folder:

- **`obj`** holds intermediate (working) files of the build. You can ignore it.
- **`bin`** holds the final result: the `.exe` or `.dll`, the `.pdb` file and copies of referenced libraries. Each configuration has its own subfolder, `bin\Debug` or `bin\Release`.

Both can be made again from the source, so do not submit them with your assignment or put them in version control.

| Build menu command | What it does | When to use it |
|---|---|---|
| **Build** | Compiles only what changed since the last build | Normal daily work; fastest |
| **Clean** | Deletes the files that earlier builds made; compiles nothing | Before zipping or copying a project |
| **Rebuild** | Clean, then build everything | Strange errors, or a final version |

The same work from the Developer Command Prompt is:

```bat
msbuild College.sln /t:Rebuild /p:Configuration=Release
```

`/t:` chooses the target (Build, Clean or Rebuild) and `/p:` sets a property.

### Debug and Release
A **configuration** is a named set of build settings. New projects have two. You choose one in the list on the toolbar.

| Criterion | Debug | Release |
|---|---|---|
| Purpose | Finding errors while you write | Giving the program to users |
| Optimisation | Off | On |
| `DEBUG` symbol | Defined | Not defined |
| Stepping through code | Easy; code matches source | Harder; lines may be combined or moved |
| Speed | Slower | Usually faster |
| Output folder | `bin\Debug` | `bin\Release` |

The `DEBUG` symbol lets you keep test messages out of the final program. Lines between `#if DEBUG` and `#endif` are compiled only when the symbol is defined:

```csharp
using System;

namespace BuildMode
{
    class Program
    {
        static void Main()
        {
#if DEBUG
            Console.WriteLine("[test] program started");
#endif
            Console.WriteLine("Welcome to the library.");
        }
    }
}
```

```text
C:\Labs\BuildMode>bin\Debug\BuildMode.exe
[test] program started
Welcome to the library.
C:\Labs\BuildMode>bin\Release\BuildMode.exe
Welcome to the library.
```

Figure 3.5 puts the steps of one build together.

```mermaid
%% caption: Figure 3.5 — What happens in one build
flowchart LR
  A["Source + references"] --> B{"Anything changed?"}
  B -- no --> F["Keep old output"]
  B -- yes --> C["csc compiles"]
  C -- errors --> E["Error List"]
  C -- success --> O["obj"]
  O --> D["Copy to bin"]
```

::: misconception
**"I changed the code, so the `.exe` in `bin\Release` is new."** If the toolbar says Debug, only `bin\Debug` was updated. The old Release file is still there. Before you give a program to anyone, select Release, rebuild, and copy from `bin\Release`.
:::

::: keyidea
A project builds into one assembly, a solution groups projects, and MSBuild runs the compiler for each one in Debug (for you) or Release (for users).
:::

::: check
1. Write the two `csc` commands that make `Tax.dll` from `Tax.cs` and then `Bill.exe` from `Bill.cs`, which uses it.
2. You press Build twice without any change. Why is the second build much quicker? Would Rebuild also be quicker the second time?
3. A friend copies only `ReportApp.exe` to a pen drive, and it fails on another PC. Suggest the most likely reason.
:::

## 3.4 Using control statements in Console Application
A first program runs from top to bottom and stops. A useful one shows a menu, does what you choose, refuses bad input and comes back for more. Which statements give it this behaviour?

::: definition
**Control statements** decide which statements run and how many times. They are selection (`if`, `switch`), iteration (`for`, `while`, `do`-`while`, `foreach`) and jumps (`break`, `continue`, `return`).

A **menu-driven program** repeatedly shows a list of choices, reads one, performs it, and stops only when the user chooses to exit.

**Input validation** is checking that input is acceptable *before* using it.
:::

You met each statement in Unit 2. Here is the job each one does in a console program:

| Need | Statement | Why it fits |
|---|---|---|
| Show the menu at least once | `do`-`while` | The test comes after the body |
| Choose one action from many | `switch` | One value, several fixed cases |
| Ask again until input is valid | `while (true)` with `return` or `break` | The number of tries is unknown |
| Check a range or a condition | `if`-`else` | Works with any true/false test |
| Visit every stored value | `foreach` | No index to manage |
| Repeat a known number of times | `for` | The counter is built in |

Figure 3.6 shows how they fit together.

```mermaid
%% caption: Figure 3.6 — Flow of a menu-driven program
flowchart TB
  A([Start]) --> B["Show menu"]
  B --> C["Read choice"]
  C --> D{"Valid number?"}
  D -- no --> E["Show message"] --> C
  D -- yes --> F{"switch choice"}
  F -- 1 --> G["Add mark"] --> H
  F -- 2 --> I["Show report"] --> H
  F -- 3 --> J["Say goodbye"] --> H
  H{"choice is 3?"} -- no --> B
  H -- yes --> K([End])
```

::: {.example title="A menu-driven marks register"}
**Problem.** Let a teacher add marks and see a report as often as she likes. No input may crash the program.

```csharp
using System;
using System.Collections.Generic;

namespace MarksMenu
{
    class Program
    {
        static void Main()
        {
            List<int> marks = new List<int>();
            int choice;
            do
            {
                Console.WriteLine("1. Add mark  2. Report  3. Exit");
                choice = ReadInt("Choice: ", 1, 3);
                switch (choice)
                {
                    case 1:
                        marks.Add(ReadInt("Mark: ", 0, 100));
                        break;
                    case 2:
                        ShowReport(marks);
                        break;
                    case 3:
                        Console.WriteLine("Goodbye.");
                        break;
                }
            } while (choice != 3);
        }

        // Asks again and again until the user types a number from min to max.
        static int ReadInt(string prompt, int min, int max)
        {
            while (true)
            {
                Console.Write(prompt);
                string line = Console.ReadLine();
                if (line == null)              // input was closed (Ctrl+Z, then Enter)
                    Environment.Exit(1);
                int number;
                if (int.TryParse(line, out number) && number >= min && number <= max)
                    return number;             // leaves the loop and the method
                Console.WriteLine("Enter a number from " + min + " to " + max + ".");
            }
        }

        static void ShowReport(List<int> marks)
        {
            if (marks.Count == 0)
            {
                Console.WriteLine("No marks yet.");
                return;
            }
            int total = 0, passed = 0;
            foreach (int m in marks)
            {
                total += m;
                if (m >= 40) passed++;
            }
            double average = (double)total / marks.Count;
            Console.WriteLine("Marks: " + marks.Count + ", passed: " + passed
                + ", average: " + average.ToString("F2"));
        }
    }
}
```

Sample run. Text inside « » is what the user types before pressing Enter; do not type the « » marks.

```text
C:\Labs>MarksMenu.exe
1. Add mark  2. Report  3. Exit
Choice: «2»
No marks yet.
1. Add mark  2. Report  3. Exit
Choice: «five»
Enter a number from 1 to 3.
Choice: «1»
Mark: «120»
Enter a number from 0 to 100.
Mark: «72»
1. Add mark  2. Report  3. Exit
Choice: «1»
Mark: «35»
1. Add mark  2. Report  3. Exit
Choice: «2»
Marks: 2, passed: 1, average: 53.50
1. Add mark  2. Report  3. Exit
Choice: «3»
Goodbye.
```

1. **Outer loop.** `do`-`while` shows the menu, acts, and then tests `choice != 3`.
2. **Reading.** `Console.ReadLine()` returns the whole line as a string. `ReadInt` is the only place where input is read, so the checking code is written once and used for both the menu and the marks.
3. **Validation.** Two tests are joined with `&&`: is it a number, and is it in range? "five" fails the first and 120 fails the second. In both cases the loop asks again.
4. **`switch`.** It needs no `default` here, because `ReadInt` has already refused every number outside 1 to 3.
5. **Empty list.** The `if` at the top of `ShowReport` avoids a division by zero count.
6. **Report.** $(72 + 35) / 2 = 107 / 2 = 53.50$, and only 72 reaches 40.
:::

::: try
Write a canteen bill program, `Canteen.exe`. It reads item prices (whole rupees) one at a time and stops when the user types 0. Then it prints the number of items and the total. Refuse text and negative numbers. The loop begins like this:

```text
while (true)
    print "Price (0 to finish): " and read a line
    if it is not a number, or it is negative: print a message and continue
    ...
```
:::

::: misconception
**"`break` inside `case 3` ends the menu loop."** In a plain loop, `break` ends the loop, so this seems right. But `break` always leaves the *nearest* `switch` or loop, and here that is the `switch`. The loop goes on. End it with the loop condition (`choice != 3`) or with `return`.
:::

::: keyidea
A robust console program is a loop around a `switch`, with every input passing through one validating method before it is used.
:::

::: check
1. Why does `ReadInt` use `while (true)` and not a `for` loop?
2. What would the user see if `ReadInt` used `int.Parse` and the user typed `five`?
3. The menu gets a new choice, "3. Delete last mark", and Exit becomes 4. List every place in `Main` that must change.
:::

## Connections
Section 3.2 uses the arrays and Section 3.4 the methods and loops of Unit 2, and the references of Section 3.3 come from Unit 1. In Unit 4 the data and methods of a program like `MarksMenu` move into classes of their own. In Unit 5, a Windows Forms program also starts at `Main`, but buttons and events replace the menu loop. The same build steps, configurations and references return there and in Units 6 and 7. At work, console programs run nightly jobs, import data and help to test libraries.

## Summary
- A C# program starts at one static method named `Main`, which returns `void`, `int`, `Task` or `Task<int>` and takes nothing or a `string[]`.
- The returned `int` is the exit code: 0 means success; the Command Prompt shows it with `echo %ERRORLEVEL%`.
- Since C# 7.1, `Main` can be `async`, so that it can use `await`.
- Arguments arrive as strings in `args`, without the program name; double quotes keep words with spaces together.
- Check `args.Length` first, and convert with `TryParse`, which returns `false` instead of throwing an exception.
- `csc` compiles source files; MSBuild and Visual Studio build whole solutions and put the results in `bin`.
- Build compiles what changed, Clean deletes output, and Rebuild does both for everything.
- Use Debug while you develop and Release for users.
- A menu-driven program puts a `switch` inside a loop and validates every input.

## Key terms
| Term | Meaning |
|---|---|
| Console application | Program that reads and writes text in a command window |
| Entry point | Method where the CLR starts a program; `Main` in C# |
| Exit code | Number a program returns to the operating system; 0 means success |
| Asynchronous method | Method marked `async` that can wait for work without keeping a thread busy |
| `Task` | Object that represents work still in progress |
| Command line arguments | Values typed after the program name, received in `args` |
| `TryParse` | Method that converts text and returns `true` or `false` instead of throwing |
| `out` parameter | Parameter through which a method hands back an extra result |
| Compiling | Translating source code into an assembly |
| Building | Compiling all projects in order and collecting the output |
| MSBuild | The build tool used by Visual Studio |
| Class library | Assembly (`.dll`) with classes but no entry point |
| Project | Files and settings that build into one assembly (`.csproj`) |
| Solution | Container for related projects (`.sln`) |
| Configuration | Named set of build settings, such as Debug or Release |
| Control statement | Statement that decides what runs and how often |
| Menu-driven program | Program that repeats a list of choices until the user exits |
| Input validation | Checking input before using it |

## Practice questions

### Short answer
**Q1.** What is the entry point of a C# program? Why must it be static? *[2 marks · Remember]*

**Q2.** Write any four valid forms of the `Main` method. *[2 marks · Remember]*

**Q3.** What is an exit code? How can you see it in the Command Prompt? *[2 marks · Understand]*

**Q4.** Differentiate between Build and Rebuild in Visual Studio. *[2 marks · Understand]*

**Q5.** The `ShowArgs` program of Section 3.2 is started with `ShowArgs.exe Ram "New Road" 5`. Write its output. *[2 marks · Apply]*

**Q6.** Why is `int.TryParse` better than `int.Parse` for reading user input? *[2 marks · Understand]* *(links Unit 2)*

### Medium answer
**Q7.** What are command line arguments? Write a C# program that prints the sum of all integers given on the command line and reports any argument that is not an integer. *[5 marks · Apply]*

**Q8.** Differentiate between the Debug and Release configurations. Which one should be given to a customer, and why? *[5 marks · Analyse]*

**Q9.** What is the difference between a solution and a project? Explain how a console application can use a class library, both in Visual Studio and with `csc`. *[5 marks · Understand]* *(links Unit 1)*

**Q10.** The following menu program should print "Added" for 1 and "Bye" for 2, and stop only after 2. Find its five faults and write a corrected program. *[5 marks · Analyse]* *(links Unit 2)*

```text
static void main()
{
    int choice = int.Parse(Console.ReadLine());
    while (true)
    {
        switch (choice)
        {
            case 1: Console.WriteLine("Added");
            case 2: Console.WriteLine("Bye"); break;
        }
    }
}
```

### Long answer
**Q11.** Explain the `Main` method in detail: its rules, its different forms, exit codes, command line arguments and the asynchronous form. Give suitable examples. *[10 marks · Understand]*

**Q12.** Write a menu-driven console program in C# for a simple bank account with the choices Deposit, Withdraw, Balance and Exit. Validate all input and do not allow a withdrawal larger than the balance. Explain the control statements you used. *[10 marks · Create]*

**Q13.** *Case study.* A college library wants a program, `Fine.exe`, that a nightly script starts once for each late book, without any user. It needs the number of late days and the fine per day. The office must know in the morning if it failed. The fine rule will also be used by a future desktop program. At present the programmer reads the values with `Console.ReadLine`, shows errors only on the screen, and copies the program from `bin\Debug`. Judge this design and recommend a better one, with code for `Main`. *[10 marks · Evaluate]*

## Answers

### Before you start
1. It produces an assembly that contains MSIL, not machine code. At run time the JIT compiler of the CLR turns the MSIL into machine code.
2. The `do`-`while` loop, because it tests its condition after the body.
3. The program stops with an error message (an unhandled exception), and the statements after that point do not run.

### 3.1 Entry Point Method - Main
1. When the program starts, no object of the class exists yet. A static method belongs to the class itself, so the CLR can call it without creating an object.
2. A `void Main` that ends normally gives exit code 0, which means success, even if the text on the screen says "Error". Change it to `static int Main()` and write `return 1;` after printing the error.
3. `Main` must wait for asynchronous work, such as a reply from a server, and so needs `await`. `await` is allowed only in an `async` method.

**Your turn:** (a) valid. (b) Not valid: C# is case-sensitive, and the name must be `Main`. (c) Not valid: the return type must be `void`, `int`, `Task` or `Task<int>`. (d) Valid: an async form, and the parameter may have any name. (e) Not valid: the parameter must be an array, `string[]`, not one `string`.

### 3.2 Command line parameters
1. `args.Length` is 4: `Ram`, `New Baneshwor`, `9800000000`, `urgent`. `args[2]` is the string `"9800000000"`.
2. In Visual Studio the arguments come from the Debug tab of the project's properties. They are not stored in the `.exe`. A double-click starts the program with no arguments, so `args.Length` is 0 and the usage message appears.
3. With no arguments, `args[0]` throws `IndexOutOfRangeException`. With text such as `abc`, `int.Parse` throws `FormatException`. (A number that is too big gives `OverflowException`.)

**Your turn:** the completed program and a test.

```csharp
using System;

namespace Fee
{
    class Program
    {
        static int Main(string[] args)
        {
            decimal fee, discount;
            if (args.Length != 2
                || !decimal.TryParse(args[0], out fee)
                || !decimal.TryParse(args[1], out discount)
                || fee < 0 || discount < 0 || discount > 100)
            {
                Console.WriteLine("Usage: Fee.exe <fee> <discountPercent>");
                return 1;
            }
            Console.WriteLine("Net fee: " + (fee - fee * discount / 100));
            return 0;
        }
    }
}
```

```text
C:\Labs>Fee.exe 1500 10
Net fee: 1350
C:\Labs>Fee.exe 1500 ten
Usage: Fee.exe <fee> <discountPercent>
C:\Labs>echo %ERRORLEVEL%
1
```

The discount is $1500 \times 10 / 100 = 150$, so the net fee is $1500 - 150 = 1350$.

### 3.3 Compiling and Building Projects
1. `csc /target:library /out:Tax.dll Tax.cs`, then `csc /reference:Tax.dll /out:Bill.exe Bill.cs`. The library comes first, because the second command needs it.
2. Build compiles only what changed. Nothing changed, so it keeps the old output. Rebuild would not become quicker in this way, because it deletes the output and compiles everything each time.
3. `GradeLib.dll` is missing. The program needs this library beside the `.exe` at run time. Copy all the needed files from `bin\Release`, not only the `.exe`. (Another possible reason is that the other PC does not have the right .NET Framework version.)

### 3.4 Using control statements in Console Application
1. Nobody knows how many times the user will type something wrong. A `for` loop suits a known number of repetitions; `while (true)` repeats until `return` runs after a valid number.
2. `int.Parse("five")` throws `FormatException`. Nothing catches it, so the program stops with an error message and all marks entered so far are lost.
3. The menu text; the allowed range in `ReadInt("Choice: ", 1, 3)`, which becomes 1 to 4; the old `case 3`, which becomes `case 4`; a new `case 3` for deleting (which must check that the list is not empty); and the loop condition, which becomes `choice != 4`.

**Your turn:** the completed program and a test. Text in « » is typed by the user; do not type the marks.

```csharp
using System;

namespace Canteen
{
    class Program
    {
        static void Main()
        {
            int items = 0;
            long total = 0;                        // long: a big total still fits
            while (true)
            {
                Console.Write("Price (0 to finish): ");
                string line = Console.ReadLine();
                if (line == null) break;           // input was closed
                int price;
                if (!int.TryParse(line, out price) || price < 0)
                {
                    Console.WriteLine("Enter 0 or a positive whole number.");
                    continue;                      // ask again
                }
                if (price == 0) break;             // leaves the while loop
                items++;
                total += price;
            }
            Console.WriteLine("Items: " + items + ", total: Rs. " + total);
        }
    }
}
```

```text
C:\Labs>Canteen.exe
Price (0 to finish): «60»
Price (0 to finish): «tea»
Enter 0 or a positive whole number.
Price (0 to finish): «25»
Price (0 to finish): «0»
Items: 2, total: Rs. 85
```

Here `break` does end the loop, because no `switch` surrounds it.

### Practice questions
**Q1.** The entry point is the method where the CLR starts running a program. In C# it is the method named `Main`. It must be static because, when the program starts, no object of the class exists. A static method belongs to the class itself, so the CLR can call it without creating an object first. When `Main` ends normally, the program usually ends too.

**Q2.** Any four of the forms below (½ mark each):

1. `static void Main()`: no arguments and no exit code.
2. `static void Main(string[] args)`: receives command line arguments.
3. `static int Main()`: returns an exit code.
4. `static int Main(string[] args)`: receives arguments and returns an exit code.
5. `static async Task Main()`: can use `await` (since C# 7.1).
6. `static async Task<int> Main(string[] args)`: can use `await`, receives arguments and returns an exit code.

**Q3.** An exit code is a whole number that a program gives to the operating system when it ends. By convention 0 means success and any other number means a problem. In C#, `static int Main()` sets it with `return`, for example `return 1;`. To see it in the Command Prompt, run the program and then type `echo %ERRORLEVEL%`. In PowerShell the variable is `$LASTEXITCODE`.

**Q4.** **Build** compiles only what changed since the last build and keeps the rest, so it is fast and suits daily work. **Rebuild** first cleans, which means that it deletes the files made by earlier builds, and then compiles everything again. It is slower, but it removes old output. Use it for strange errors or before making the final version of a program.

**Q5.** The quotes join `New Road` into one argument, so there are three arguments. The program name is not counted.

```text
C:\Labs>ShowArgs.exe Ram "New Road" 5
Count: 3
args[0] = [Ram]
args[1] = [New Road]
args[2] = [5]
```

The last value is the string `"5"`, not a number. The quotes themselves are removed before `Main` receives the value.

**Q6.** Users often type wrong values. `int.Parse` then throws an exception, such as `FormatException` for `abc`, and the program stops unless a `try`/`catch` handles it. `int.TryParse` throws nothing in this case. It returns `false`, so a simple `if` can show a message and ask again. When it returns `true`, the converted number is in the `out` variable.

**Q7.** Marking points:

- Definition of command line arguments (1 mark)
- `string[] args`, strings, starting at index 0, program name not included (1 mark)
- Loop over `args` with conversion by `TryParse` (2 marks)
- Report of wrong arguments and correct output (1 mark)

Model answer: Command line arguments are the values typed after the program's name when it is started. They let the same program work on different data without being changed and without asking the user. In C# the CLR splits the command line at the spaces and passes the pieces to `Main` as a string array, `args`. The first argument is `args[0]`; unlike C, the program name is not included. `args.Length` gives the number of arguments, and double quotes keep a value with spaces together. Because every argument is a string, numbers must be converted.

```csharp
using System;

namespace SumArgs
{
    class Program
    {
        static int Main(string[] args)
        {
            long sum = 0;                 // long: a big total still fits
            int exitCode = 0;
            foreach (string text in args)
            {
                int number;
                if (int.TryParse(text, out number))
                    sum += number;
                else
                {
                    Console.WriteLine("Not an integer: " + text);
                    exitCode = 1;
                }
            }
            Console.WriteLine("Sum = " + sum);
            return exitCode;
        }
    }
}
```

```text
C:\Labs>SumArgs.exe 10 20 x 12
Not an integer: x
Sum = 42
```

The `foreach` loop visits every argument. `TryParse` returns `true` for `10`, `20` and `12`, and they are added: $10 + 20 + 12 = 42$. For `x` it returns `false`, so the program reports it and goes on. The exit code 1 tells a calling script that some input was wrong. With no arguments the loop does not run, and the program prints `Sum = 0`.

**Q8.** Marking points:

- Meaning of configuration (1 mark)
- At least three correct differences (3 marks)
- Release for customers, with reason (1 mark)

Model answer: A configuration is a named set of build settings. A new Visual Studio project has two: Debug and Release. Both compile the same source files, but with different settings.

| Point | Debug | Release |
|---|---|---|
| Purpose | Finding errors during development | Giving the program to users |
| Optimisation | Off, so the code follows the source closely | On, so the program usually runs faster |
| `DEBUG` symbol | Defined; `#if DEBUG` code is included | Not defined; that code is left out |
| Stepping through code | Easy | Harder, because lines may be combined or moved |
| Output folder | `bin\Debug` | `bin\Release` |

For example, suppose a program contains these lines:

```text
#if DEBUG
    Console.WriteLine("[test] program started");
#endif
```

The message appears when the Debug version runs. In the Release version it does not appear, because the line was never compiled.

The customer should receive the **Release** version. It is optimised, so it usually runs faster, and it does not show the programmer's test messages. While writing the program, the programmer should use Debug, because it is easy to stop at a line and follow the values of the variables.

One mistake is common. Each configuration has its own output folder, so building in Debug does not update `bin\Release`. Before delivery, the programmer should select Release on the toolbar, choose **Rebuild**, test that version, and copy the `.exe` from `bin\Release` together with the libraries it needs. From the command prompt the same can be done with `msbuild College.sln /t:Rebuild /p:Configuration=Release`.

**Q9.** Marking points:

- Project: builds into one assembly, `.csproj` (1 mark)
- Solution: container of projects, `.sln` (1 mark)
- Class library defined: `.dll`, no entry point (1 mark)
- Visual Studio steps with Add Reference (1 mark)
- Correct `csc` commands (1 mark)

Model answer: A **project** is a set of source files, references and settings that builds into one assembly, an `.exe` or a `.dll`. It is described by a `.csproj` file. A **solution** is a container for one or more related projects and is described by a `.sln` file. A solution does not produce an assembly itself; its projects do. For example, the solution `College` can hold the console project `ReportApp` and the library project `GradeLib`.

A **class library** is an assembly with the extension `.dll`. It has classes but no entry point, so it cannot be run alone. Other programs use its public classes, which avoids writing the same code twice.

**In Visual Studio:**

1. Create the console application, then right-click the solution and choose **Add > New Project > Class Library (.NET Framework)**.
2. Write the public class, for example `Grader`, in the library.
3. In the console project, right-click **References > Add Reference > Projects** and tick `GradeLib`.
4. Add `using GradeLib;` and call `Grader.GetGrade(85)`.
5. Build the solution. MSBuild builds the library first and copies `GradeLib.dll` beside the `.exe`.

**With `csc`** in the Developer Command Prompt:

```bat
csc /target:library /out:GradeLib.dll Grader.cs
csc /reference:GradeLib.dll /out:Report.exe Program.cs
```

The first command makes the library; the second makes the program and refers to it. If the reference is missing, the compiler reports error CS0246, because `using` only shortens names and does not load an assembly. At run time the `.dll` must be beside the `.exe`, because the CLR loads it from there. The library may even be written in VB.NET, since both languages compile to MSIL.

**Q10.** Marking points (1 mark each): `main` must be `Main`; `int.Parse` crashes on text; `choice` is read only once, outside the loop; `case 1` has no `break`; the loop never ends.

Model answer: The five faults are:

1. **`main` is written with a small letter.** C# is case-sensitive, so the compiler finds no entry point (error CS5001).
2. **`int.Parse` is used for user input.** If the user types `abc`, it throws `FormatException` and the program stops. `int.TryParse` should be used.
3. **The choice is read before the loop.** It is read only once, so the same choice would be repeated for ever. Reading must be inside the loop.
4. **`case 1` has no `break`.** C# does not allow one case with statements to fall into the next, so the compiler reports an error.
5. **The loop never ends.** The `break` in `case 2` leaves only the `switch`, not the `while (true)` loop. The loop needs a condition that becomes false.

Faults 1 and 4 stop compilation. The others appear only when the program runs. Corrected program (in the test, text in « » is typed by the user):

```csharp
using System;

namespace FixedMenu
{
    class Program
    {
        static void Main()
        {
            int choice;
            do
            {
                Console.Write("1. Add  2. Exit: ");
                string line = Console.ReadLine();
                if (line == null) return;          // input was closed
                if (!int.TryParse(line, out choice))
                    choice = 0;                    // treated as a wrong choice
                switch (choice)
                {
                    case 1: Console.WriteLine("Added"); break;
                    case 2: Console.WriteLine("Bye"); break;
                    default: Console.WriteLine("Enter 1 or 2."); break;
                }
            } while (choice != 2);
        }
    }
}
```

```text
C:\Labs>FixedMenu.exe
1. Add  2. Exit: «abc»
Enter 1 or 2.
1. Add  2. Exit: «1»
Added
1. Add  2. Exit: «2»
Bye
```

The `do`-`while` loop suits a menu, because the menu must appear at least once. The `default` case handles every other number and also text.

**Q11.** Marking points:

- Definition of entry point and role of the CLR (1 mark)
- Rules: static, exact name, return types, parameter type, one entry point (2 marks)
- Forms of `Main` (2 marks)
- Exit codes with example (2 marks)
- Command line arguments with example (2 marks)
- `async Main`: C# 7.1, `Task`/`Task<int>`, `await` (1 mark)

Model answer: `Main` is the **entry point** of a C# program: the method where the CLR starts running it. When `Main` ends normally, the program usually ends.

**Rules.**

1. `Main` must be `static`, because the CLR calls it before any object of the class exists.
2. The name must be exactly `Main`. C# is case-sensitive, so `main` gives error CS5001.
3. It returns `void`, `int`, `Task` or `Task<int>`.
4. It takes no parameter or one parameter of type `string[]`.
5. It may be `public` or `private`.
6. If two classes have a valid `Main`, the programmer must choose one as the startup object; otherwise the compiler reports error CS0017.

**Forms.** There are four ordinary forms and four asynchronous forms:

| | No arguments | With arguments |
|---|---|---|
| No exit code | `static void Main()` | `static void Main(string[] args)` |
| Exit code | `static int Main()` | `static int Main(string[] args)` |
| Async | `static async Task Main()` | `static async Task Main(string[] args)` |
| Async, exit code | `static async Task<int> Main()` | `static async Task<int> Main(string[] args)` |

**Exit codes.** An exit code is a number given to the operating system when the program ends. By convention 0 means success and other numbers mean problems. With `void Main`, a normal end gives 0. With `int Main`, the programmer returns the number. It is not printed; in the Command Prompt it is seen with `echo %ERRORLEVEL%`. Scripts and scheduled jobs use it to learn whether a program worked. `Environment.Exit(1)` ends the program with a code from any method.

**Command line arguments.** The values typed after the program name arrive in the string array `args`. The name of the program is not included, `args.Length` gives the count, and quotes keep words with spaces together. Numbers must be converted, best with `TryParse`. This example uses both arguments and exit codes:

```csharp
using System;

namespace Square
{
    class Program
    {
        static int Main(string[] args)
        {
            int n;
            if (args.Length != 1 || !int.TryParse(args[0], out n))
            {
                Console.WriteLine("Usage: Square.exe <number>");
                return 1;                  // problem
            }
            Console.WriteLine((long)n * n);
            return 0;                      // success
        }
    }
}
```

```text
C:\Labs>Square.exe 12
144
C:\Labs>Square.exe
Usage: Square.exe <number>
C:\Labs>echo %ERRORLEVEL%
1
```

**Asynchronous Main.** Since C# 7.1, `Main` may be marked `async` and return `Task` or `Task<int>`. Then it can use `await` to wait for work such as a server's reply without keeping a thread busy:

```text
static async Task Main()
{
    Console.WriteLine("Contacting server...");
    await Task.Delay(1000);
    Console.WriteLine("Server replied.");
}
```

The compiler creates a hidden ordinary entry point that calls this method and waits for its task. `async void Main` is not allowed. If `Main` does not use `await`, an ordinary form is simpler.

In short, `Main` connects a program to the operating system: arguments come in through `args`, and the result goes out as an exit code.

**Q12.** Marking points:

- Menu shown in a loop that ends only on Exit (2 marks)
- `switch` with correct cases and `break` (2 marks)
- Validation with `TryParse`, range check and asking again (2 marks)
- Withdrawal compared with the balance; correct arithmetic (2 marks)
- Explanation of the control statements (2 marks)

Model answer:

```csharp
using System;

namespace BankMenu
{
    class Program
    {
        static void Main()
        {
            int balance = 0;                       // whole rupees
            int choice;
            do
            {
                Console.WriteLine("1. Deposit  2. Withdraw  3. Balance  4. Exit");
                choice = ReadInt("Choice: ", 1, 4);
                switch (choice)
                {
                    case 1:
                        balance += ReadInt("Amount: ", 1, 100000);
                        break;
                    case 2:
                        int amount = ReadInt("Amount: ", 1, 100000);
                        if (amount > balance)
                            Console.WriteLine("Not enough balance.");
                        else
                            balance -= amount;
                        break;
                    case 3:
                        Console.WriteLine("Balance: Rs. " + balance);
                        break;
                    case 4:
                        Console.WriteLine("Thank you.");
                        break;
                }
            } while (choice != 4);
        }

        static int ReadInt(string prompt, int min, int max)
        {
            while (true)
            {
                Console.Write(prompt);
                string line = Console.ReadLine();
                if (line == null) Environment.Exit(1);   // input was closed
                int number;
                if (int.TryParse(line, out number) && number >= min && number <= max)
                    return number;
                Console.WriteLine("Enter a number from " + min + " to " + max + ".");
            }
        }
    }
}
```

Sample run (text in « » is typed by the user):

```text
C:\Labs>BankMenu.exe
1. Deposit  2. Withdraw  3. Balance  4. Exit
Choice: «1»
Amount: «-50»
Enter a number from 1 to 100000.
Amount: «5000»
1. Deposit  2. Withdraw  3. Balance  4. Exit
Choice: «2»
Amount: «8000»
Not enough balance.
1. Deposit  2. Withdraw  3. Balance  4. Exit
Choice: «2»
Amount: «1500»
1. Deposit  2. Withdraw  3. Balance  4. Exit
Choice: «3»
Balance: Rs. 3500
1. Deposit  2. Withdraw  3. Balance  4. Exit
Choice: «4»
Thank you.
```

**Explanation of the control statements.**

- **`do`-`while`** repeats the menu. It tests the condition after the body, so the menu appears at least once. The loop ends when `choice` is 4.
- **`switch`** selects one action from four fixed values. Every case ends with `break`, which leaves only the `switch`; the loop then continues. No `default` is needed, because `ReadInt` returns only numbers from 1 to 4.
- **`while (true)`** in `ReadInt` asks again until the input is valid. The number of tries is unknown, so a `for` loop would not suit. `return` leaves both the loop and the method.
- **`if`** in `ReadInt` checks two things: `TryParse` tests whether the text is a whole number, and the comparisons test the range. `TryParse` returns `false` for wrong text, so no exception stops the program.
- **`if`-`else`** in `case 2` protects the balance. The amount is subtracted only when it is not larger than the balance.

In the sample run the balance is $5000 - 1500 = 3500$. The withdrawal of 8000 was refused and changed nothing. All reading is in one method, so the checking code is written once and used for the menu and for both amounts.

**Q13.** Marking points:

- `Console.ReadLine` is unsuitable with no user; use command line arguments (2 marks)
- Validation with `args.Length` and `TryParse`, usage message (2 marks)
- Exit codes to report failure (2 marks)
- Fine rule in a class library with a reference (2 marks)
- Release build, copied with its `.dll`; correct code (2 marks)

Model answer: **Judgement.** The present design does not fit the task. It was made for a person at the keyboard, but a nightly script starts this program without one. I find four problems and recommend a change for each.

**1. Input.** `Console.ReadLine` waits for someone to type. At night nobody does, so the program may wait without end. The two values should be **command line arguments**. The script knows the late days of each book and starts, for example, `Fine.exe 12 5`, for 12 late days at Rs. 5 per day.

**2. Validation.** Arguments can be missing or wrong. The program should check `args.Length` first and convert with `int.TryParse`. Negative values make no sense, so they should be refused too. A usage message explains the correct form.

**3. Reporting failure.** Nobody is there to read the screen. The program should return an **exit code**: 0 for success, 1 for the wrong number of arguments and 2 for wrong values. The script reads this number from `%ERRORLEVEL%` and can write failures to a file for the office. The messages are still useful when a person tests the program.

**4. Reuse.** The fine rule will be needed by a desktop program. It should be in a **class library**, `FineLib.dll`, as a public method. Both programs add a reference to it. If the rule changes, it is changed in one place. The solution then has a library project and a console project, and the desktop project can be added later.

Code for the recommended design; `FineRule` goes in the library project:

```csharp
using System;
using FineLib;

namespace FineLib                         // library project: FineLib.dll
{
    public static class FineRule
    {
        public static long Calculate(int days, int perDay)
        {
            return (long)days * perDay;   // long: no overflow
        }
    }
}

namespace Fine                            // console project: Fine.exe
{
    class Program
    {
        static int Main(string[] args)
        {
            if (args.Length != 2)
            {
                Console.WriteLine("Usage: Fine.exe <days> <finePerDay>");
                return 1;
            }
            int days, perDay;
            if (!int.TryParse(args[0], out days) || days < 0
                || !int.TryParse(args[1], out perDay) || perDay < 0)
            {
                Console.WriteLine("Days and fine must be whole numbers, 0 or more.");
                return 2;
            }
            Console.WriteLine("Fine: Rs. " + FineRule.Calculate(days, perDay));
            return 0;
        }
    }
}
```

```text
C:\Labs>Fine.exe 12 5
Fine: Rs. 60
C:\Labs>Fine.exe 12 five
Days and fine must be whole numbers, 0 or more.
C:\Labs>echo %ERRORLEVEL%
2
```

**5. Delivery.** The copy from `bin\Debug` is not optimised and may show test messages inside `#if DEBUG`. The programmer should select the **Release** configuration, choose Rebuild, and copy `Fine.exe` together with `FineLib.dll` from `bin\Release`. Without the library beside it, the program cannot calculate the fine.

**Conclusion.** A menu and `Console.ReadLine` are right for a program that a librarian uses in the daytime. For a nightly job, arguments come in, an exit code goes out, and no step may wait for a person. The new design meets all the needs of the library.

## Further reading
- Jose Mojica, *C# & VB.NET Conversion Pocket Reference* (O'Reilly Media): the C# and VB.NET forms of the same statements, useful for the entry point and control statements (Sections 3.1, 3.2 and 3.4).
- Evangelos Petroutsos, *Mastering Visual Basic .NET* (BPB Publications): working in Visual Studio and control statements from the VB.NET side (Sections 3.3 and 3.4).
