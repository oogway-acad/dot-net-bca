# Unit 1: Overviews of VB.NET and C#.NET Language — Teacher Guide

## At a glance
**Hours:** 4 (four 60-minute sessions). All sessions need a projector with Visual Studio. Students need no PCs, but Sessions 1 and 4 are better in the lab.

**Learning objectives**
1. Describe the .NET Framework and its relation to modern .NET.
2. Write and run a console program in C# and VB.NET, and compare their syntax.
3. Explain the main components, and trace source code through MSIL and the JIT compiler.
4. Recommend a .NET technology for a given application.
5. Explain the CLR, CTS and CLS, and predict CTS types.
6. Analyse why a public member breaks cross-language use.
7. Choose the right namespace for a task.

**Hardest ideas**
- **There are two compilations.** `csc.exe` makes MSIL; the JIT compiler makes native code later (1.3).
- **CTS and CLS are not the same.** One is all the types; the other is a smaller set of rules for public members (1.5).
- **A namespace is not an assembly,** and `using` loads nothing (1.6).

**Before Session 1, check on a lab PC**
- **Console App (.NET Framework)** is offered for both C# and Visual Basic. If it is missing, add the .NET desktop development workload in the Visual Studio Installer.
- `ildasm` starts from the Developer Command Prompt (needed in Session 2).
- Section 1.1 says that 4.8.1 is the last Framework version. The notes mark this [verify].

## Session plan

### Session 1 (60 min): The platform and its two languages (1.1, 1.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-7 | Retrieval starter: the 3 questions in "Before you start" | Before you start |
| 7-12 | Sita and Ram's fee system: how can two languages share code? Collect guesses | The big picture, Figure 1.1 |
| 12-25 | Mini-lecture: runtime plus library, managed and unmanaged code, Framework and modern .NET | 1.1, Figure 1.2 |
| 25-30 | 1.1 "Check yourself" Q2 and Q3 in pairs | 1.1 |
| 30-43 | Live: create and run Hello in C#, then in VB.NET | 1.2, "Your first program in both languages" |
| 43-50 | Cover the VB.NET column of the comparison table; students fill it from the code | 1.2 |
| 50-55 | Live: declare `int Total = 5;` and print `total`. Read error CS0103 together, then do the same in VB.NET, where it works | 1.2 "Check yourself" Q2 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min): Components and scope (1.3, 1.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 1.1 "Check yourself" Q1 and 1.2 "Check yourself" Q1 | 1.1, 1.2 |
| 5-20 | Mini-lecture: draw the layers, then the path from source to native code; project the interactive page "Two compilations: MSIL, then JIT" | 1.3, Figures 1.3 and 1.4 |
| 20-27 | ConcepTest 1: vote, pair discussion, re-vote | 1.3 |
| 27-34 | Live: open `HelloCs.exe` in ILDASM. Find `ldstr` and `call` only | 1.3, "Looking inside HelloCs.exe" |
| 34-40 | ConcepTest 2: vote, pair discussion, re-vote | 1.3 misconception |
| 40-43 | Private and shared assemblies, the GAC | 1.3 |
| 43-55 | In-class activity: "Five clients" | 1.4 |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min): CLR, CTS and CLS (1.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 1.3 "Check yourself" Q1 and Q2 | 1.3 |
| 5-18 | Mini-lecture: the CLR services table; garbage collection compared with `malloc` and `free` | 1.5, Figure 1.5 |
| 18-28 | CTS: cover the C# and VB.NET columns of the type table; students guess. Run `CtsDemo` | 1.5 |
| 28-34 | ConcepTest 3: vote, pair discussion, re-vote | 1.5 |
| 34-39 | "Your turn" (`TryTypes`): predict on paper, then compare | 1.5 |
| 39-48 | CLS: build `FeeLib`, read the two warnings, change `uint` to `int`, build again | 1.5 |
| 48-55 | ConcepTest 4: vote, pair discussion, re-vote | 1.5 |
| 55-60 | Exit ticket, Session 3 | |

### Session 4 (60 min): Mixing languages and the class library (1.5, 1.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 1.5 "Check yourself" Q1 and Q2 | 1.5 |
| 5-17 | Live: build `GradeLib` in VB.NET, add the reference, call it from C# | 1.5, "A VB.NET library used from C#" |
| 17-28 | Mini-lecture: BCL and FCL, namespaces. Then run `LibraryTour`; students predict each line | 1.6, Figure 1.6 |
| 28-34 | "Your turn": which namespace? | 1.6 |
| 34-40 | Live: remove the `GradeLib` reference but keep `using GradeLib;`. Why does the build fail? | 1.6 misconception |
| 40-55 | Practice Q13 (Dharan college) in groups of four: one recommendation and one reason per part, then compare with the marking points | Practice questions |
| 55-60 | Exit ticket, Session 4 | |

If time is short, set Q13 as homework. Keep the `GradeLib` demo: it shows the main idea of the unit.

## ConcepTests
After each answer, the wrong options are listed with the false belief that leads to each one. Tests 3 and 4 were checked by compiling the code.

**ConcepTest 1.** You compile `Hello.cs` with `csc.exe`. What does `Hello.exe` contain?
A. Native machine code for your processor  B. MSIL, metadata and a manifest  C. The C# source text, to be interpreted  D. MSIL and a copy of the CLR
**Answer: B.** A: .NET compiles like C. C: C# is interpreted. D: every program carries its own runtime.

**ConcepTest 2.** A program calls the method `CalculateFee` 1,000 times in one run. How many times does the JIT compiler convert it?
A. 1,000  B. 1  C. 0, because `csc.exe` already made native code  D. Once for each line, each time it runs
**Answer: B.** A: native code is thrown away after each call. C: there is only one compilation. D: the JIT compiler is an interpreter.

**ConcepTest 3.** What does this print?

```csharp
int a = 5;
Console.WriteLine(a.GetType().Name + " " + (typeof(int) == typeof(Int32)));
```

A. `int True`  B. `Int32 True`  C. `Int32 False`  D. `int False`
**Answer: B.** A: the keyword is the real type name. C: `int` and `Int32` are two similar types. D: both of these beliefs together.

**ConcepTest 4.** A library has `[assembly: CLSCompliant(true)]`. This public method is in a public class:

```csharp
public int Total(int months)
{
    uint rate = 2500;
    return months * (int)rate;
}
```

What happens when you build it?
A. An error: `uint` is not allowed  B. A CLS warning  C. No CLS warning  D. It builds, but VB.NET cannot call `Total`
**Answer: C.** A: breaking a CLS rule stops the build. B: the rules also cover code inside a method. D: other languages can see local variables.

## In-class activity
**"Five clients"** (12 min, Session 2, think-pair-share)

Give 2 minutes alone, 4 minutes in pairs and 6 minutes to share. For each client, students write one .NET technology and one reason. They may use the table in 1.4.

| Client | Expected answer |
|---|---|
| A grocery shop needs a billing screen on one Windows PC | Windows Forms (or WPF): desktop program on Windows |
| A college wants results online, and its server runs Linux | ASP.NET Core on modern .NET: the Framework runs only on Windows |
| A clinic's Windows program must save patients in SQL Server | ADO.NET, called from the desktop program |
| A bus company wants a phone app for tickets | .NET MAUI (Xamarin in older projects) |
| A student team wants to make a 2D game | Unity, with C# scripts |

**Expected output:** five technologies, each with a reason taken from the client's needs. The Linux server is the trap. If a pair writes "Web Forms", send them to the first row of the table in 1.1.

## Exit ticket
**Session 1**
1. Is .NET a language? Explain in one sentence. *(no: a platform, a runtime plus a library; C# and VB.NET are languages that target it)*
2. Write `Dim marks As Integer = 85` in C#. *(`int marks = 85;`)*

**Session 2**
1. Put in order: JIT compiler, `csc.exe`, class loader, native code. *(`csc.exe`, class loader, JIT compiler, native code)*
2. What must an assembly have before it can go into the GAC? *(a strong name)*

**Session 3**
1. What is the CTS name of VB.NET `Integer`? *(`System.Int32`)*
2. Name one type that is in the CTS but not in the CLS. *(`System.UInt32`, or `uint`)*

**Session 4**
1. What two things let you write `new Grader()` in C#? *(a reference to the `GradeLib` assembly, and `using GradeLib;`)*
2. Which namespace has the classes for files? *(`System.IO`)*

## Common sticking points
- **Two compilations.** Compare with a recipe written in a common language (MSIL) that a local cook (the JIT compiler) prepares in each kitchen (processor). The cook prepares each dish once and keeps it ready.
- **CTS and CLS.** Draw a large circle (CTS) with a smaller one inside (CLS). Put `int` in the small circle and `uint` between the two.
- **CLR and class library.** The CLR *runs* your code; your code *calls* the library. Ask of each item, "Does it run my program, or do I call it?"
- **"The garbage collector frees an object as soon as I finish with it."** It runs when the CLR decides, not at once.
- **Too many abbreviations.** Keep CLR, CTS, CLS, FCL, BCL, MSIL, JIT and GAC in a corner of the board. At each starter, point to one and ask for its full form.

## Assignment idea
**One library, two languages** (one week, individual). In VB.NET, write a class library `HostelLib` with a class `Hostel` and a function `FeeFor(months As Integer) As Integer`. The fee is Rs. 2500 for each month, plus Rs. 500 once if more than 3 months are unpaid. Call it from a C# console project and print the fee for the three test values. Add half a page in your own words: how did C# understand a VB.NET class? Use the words MSIL, metadata, CTS and CLR. `GradeLib` in 1.5 is the model.

Test values: 2 months → Rs. 5000; 3 months → Rs. 7500; 5 months → Rs. 13000.

| Criterion | Marks |
|---|---|
| VB.NET library gives the correct fee for the three test values | 3 |
| C# project references and calls the library | 3 |
| Explanation uses the four words correctly | 3 |
| Clear names and comments in both languages | 1 |
