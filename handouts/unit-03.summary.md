# Unit 3: Developing Console Application — Summary

## Big ideas

- Every C# program starts at one static method named `Main`. It returns `void`, `int`, `Task` or `Task<int>` and takes nothing or a `string[]`.
- The returned `int` is the **exit code**: 0 means success. It is not printed; `echo %ERRORLEVEL%` shows it. Since C# 7.1 `Main` can be `async`, to use `await`.
- Arguments arrive as strings in `args`, without the program name; double quotes keep words with spaces together. Check `args.Length` first, then convert with `TryParse`.
- `csc` compiles; MSBuild and Visual Studio build whole solutions into `bin`. Use Debug while you develop and Release for users.
- A robust menu program is a loop around a `switch`, with every input passing one validating method.

## Key terms

| Term | Meaning |
|------------------------|--------------------------------------------------------------|
| Console application | program that reads and writes text in a command window |
| Entry point | method where the CLR starts a program; `Main` in C# |
| Exit code | number a program returns to the operating system; 0 means success |
| `Task` / `await` | object for work still in progress / waits for it inside an `async` method |
| Command line arguments | values typed after the program name, received in `args` |
| `TryParse` / `out` | converts text and returns `true` or `false` / hands back the extra result |
| Compiling / building | source into an assembly / all projects in order, output collected |
| Class library | `.dll` with classes but no entry point |
| Project / solution | files that build into one assembly (`.csproj`) / container of projects (`.sln`) |
| Configuration | named set of build settings: Debug or Release |
| Menu-driven program | repeats a list of choices until the user exits |
| Input validation | checking input before using it |

## Algorithms and code at a glance

| Task | Code |
|------------------------------|----------------------------------------------------------|
| Report failure | `static int Main()` … `return 1;` then `echo %ERRORLEVEL%` |
| Check and convert arguments | `if (args.Length < 2) { …usage…; return 1; }`, then `int.TryParse(args[i], out mark)` |
| Make a library and use it | `csc /target:library /out:GradeLib.dll Grader.cs`; `csc /reference:GradeLib.dll /out:Report.exe Program.cs` |
| Rebuild for users | `msbuild College.sln /t:Rebuild /p:Configuration=Release` |
| Test-only lines | `#if DEBUG` … `#endif` (left out of Release) |
| Menu loop | `do { show; choice = ReadInt("Choice: ", 1, 3); switch (choice) { … } } while (choice != 3);` |
| Ask until valid | `while (true) { read; if (TryParse && in range) return number; message; }` |

Results to remember: `Average.exe "Sita Sharma" 72 65 90` prints `Sita Sharma: 75.67 Pass`; Build compiles only what changed, Clean deletes output, Rebuild does both.

## Mistakes to avoid

- "The exit code is printed on the screen." No: `return 1;` shows nothing; print your own message too.
- "`args[0]` is the program name." No: that is C's `argv[0]`; in C# it is the first real argument.
- Using `int.Parse` on user input: text such as `abc` throws `FormatException` and stops the program.
- "I changed the code, so `bin\Release` is new." Not if the toolbar says Debug: select Release and rebuild.
- Copying only the `.exe`: the libraries it references must go beside it.
- "`break` in `case 3` ends the menu loop." No: it leaves only the nearest `switch`.

## Exam checklist

- I can write four valid forms of `Main`, say why it is static, and explain an exit code and `%ERRORLEVEL%`. *(2 marks)*
- I can write the output of `ShowArgs` for a command with quotes, and say why `TryParse` beats `Parse`. *(2 marks)*
- I can write a program that sums or averages command line arguments and reports bad ones. *(5 marks)*
- I can compare Debug and Release, and solution and project, and use a class library in Visual Studio and with `csc`. *(5 marks)*
- I can find the faults in a broken menu program and correct it. *(5 marks)*
- I can explain `Main` in full (rules, forms, exit codes, arguments, `async`), write a validated menu program, and judge a design such as `Fine.exe`. *(10 marks)*
