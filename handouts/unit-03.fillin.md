# Unit 3: Developing Console Application

## Session 1: The entry point and exit codes (3.1)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** The {{entry point}} is the method where the CLR starts a program. In C# it is a {{static}} method named {{Main}}. An {{exit code}} is the whole number a program gives to the operating system when it ends; by convention {{0}} means success.

**2.** Complete the valid forms of `Main`.

| | No arguments | With arguments |
|----------------------|------------------------------|------------------------------------|
| Returns nothing | `static void Main()` | {{static void Main(string[] args)}} |
| Returns exit code | {{static int Main()}} | `static int Main(string[] args)` |

**3.** `Main` must be `static` because no {{object}} of the class exists yet. Writing `main` gives error {{CS5001}}. Two classes with a valid `Main` give error {{CS0017}}.

**4.** Complete the run of `CheckFile` (it returns 1 when `students.txt` is missing).

| Typed at `C:\Labs>` | Screen shows |
|------------------------------------------|------------------------------|
| `CheckFile.exe` (no file) | `students.txt not found.` |
| `echo %ERRORLEVEL%` | {{1}} |
| `CheckFile.exe` (file with two lines) | {{Students: 2}} |
| `echo %ERRORLEVEL%` | {{0}} |

**5.** `Main` may be `async` since C# {{7.1}}. It must return `Task` or {{Task<int>}}. Use this form only when `Main` uses {{await}}.

**6.** `static int Main() { Console.WriteLine("Error"); return 3; }` shows only `Error`. Where does the 3 go, and why does a nightly job need it?

::: answer 3
The 3 goes silently to the operating system, not to the screen. Nobody watches a nightly job, so the scheduler or script reads the exit code (`%ERRORLEVEL%`) to learn whether the program worked.
:::

## Session 2: Command line parameters (3.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Command line arguments arrive in `Main` as an array of {{strings}}, usually named `args`. {{args.Length}} is the number of arguments. Unlike C's `argv[0]`, `args[0]` is the first real {{argument}}, not the program name.

**2.** Predict what `ShowArgs` prints.

| Command | Count | args |
|------------------------------------|----------|------------------------------|
| `ShowArgs.exe Sita Sharma 72` | 3 | `[Sita] [Sharma] [72]` |
| `ShowArgs.exe "Sita Sharma" 72` | {{2}} | {{[Sita Sharma] [72]}} |
| `ShowArgs.exe` | {{0}} | (nothing) |

**3.** Complete the conversion table.

| Text | `int.Parse(text)` | `int.TryParse(text, out int n)` |
|----------------------|------------------------------|------------------------------|
| `"72"` | returns 72 | `true`, n = 72 |
| `"abc"` | {{throws FormatException}} | {{false}}, n = 0 |
| `"99999999999"` | {{throws OverflowException}} | `false`, n = {{0}} |

**4.** `Average.exe` first checks `args.Length < 2` and returns {{1}}. A bad mark returns {{2}}. For `"Sita Sharma" 72 65 90` the average is 227 / 3 = {{75.67}}; without `(double)` integer division gives {{75}}.

**5.** Finish the loop of `Average.exe`:

```csharp
for (int i = {{1}}; i < args.Length; i++)
{
    int mark;
    if (!int.TryParse(args[i], {{out mark}}) || mark < 0 || mark > 100)
        { Console.WriteLine("Not a valid mark: " + args[i]); return 2; }
    total += mark;
}
```

**6.** Your program works in Visual Studio but prints the usage message when a friend double-clicks the `.exe`. Why?

::: answer 3
The arguments typed in the Debug tab of the project's properties are only for testing in Visual Studio; they are not stored in the `.exe`. A double-click gives no arguments, so `args.Length` is 0.
:::

## Session 3: Compiling and building (3.3)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** {{Compiling}} translates source code into an assembly. {{Building}} compiles every project in order and copies the results and libraries to the output folder; Visual Studio uses {{MSBuild}} for this.

**2.** Complete the two commands that make the library, then the program.

```bat
csc /nologo {{/target:library}} /out:GradeLib.dll Grader.cs
csc /nologo {{/reference:GradeLib.dll}} /out:Report.exe Program.cs
```

Leaving out the reference gives error {{CS0246}}. At run time `GradeLib.dll` must stay {{beside}} `Report.exe`.

**3.** A {{project}} builds into one assembly and is described by a `.csproj` file. A {{solution}} groups related projects and is described by a {{.sln}} file.

**4.** The {{obj}} folder holds working files; the {{bin}} folder holds the final result.

| Command | What it does | When to use it |
|----------------|----------------------------------------|----------------------------------|
| Build | compiles only {{what changed}} | normal daily work |
| Clean | {{deletes}} earlier build output | before zipping a project |
| Rebuild | {{Clean}}, then build everything | strange errors, final version |

**5.** Debug has optimisation {{off}} and defines the {{DEBUG}} symbol; Release puts its output in {{bin\Release}}. Lines between `#if DEBUG` and `#endif` are not {{compiled}} in Release.

**6.** You built in Release yesterday. Today, with Debug on the toolbar, you change the code and press Build. Is `bin\Release\App.exe` new? What should you do before giving it to a customer?

::: answer 3
No. A Debug build updates only `bin\Debug`; the old Release file is still there. Select Release, rebuild, and copy the `.exe` with the libraries it needs from `bin\Release`.
:::

## Session 4: Menu-driven programs (3.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Which statement for which need?

| Need | Statement | Why it fits |
|----------------------------------|------------------------|----------------------------------|
| Show the menu at least once | {{do-while}} | the test comes after the body |
| Choose one action from many | {{switch}} | one value, several fixed cases |
| Ask again until input is valid | {{while (true)}} | the number of tries is unknown |
| Visit every stored value | {{foreach}} | no index to manage |
| Repeat a known number of times | `for` | the counter is built in |

**2.** Finish `ReadInt`:

```csharp
if (int.TryParse(line, out number) && number >= min
    && {{number <= max}})
    {{return number;}}
Console.WriteLine("Enter a number from " + min + " to " + max + ".");
```

**3.** Break the menu: at `Mark:`, empty text and `45.5` fail {{TryParse}}; `-1` and `101` fail the {{range}} test; `+40` is accepted as {{40}}.

**4.** In the sample run the marks are 72 and 35. The report shows {{1}} passed and an average of {{53.50}}.

**5.** `break` always leaves the {{nearest}} `switch` or loop. So `break` in `case 3` leaves only the {{switch}}; the menu loop ends through its condition, `choice != 3`.

**6.** Why does `MarksMenu` read every input through one method, `ReadInt`, and not with `int.Parse` in each case?

::: answer 3
`int.Parse("five")` would throw `FormatException` and stop the program, losing all marks. `ReadInt` uses `TryParse` and a range test and asks again, and because it is written once it checks both the menu choice and the marks.
:::
