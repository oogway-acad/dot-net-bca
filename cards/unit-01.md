# Unit 1: Overviews of VB.NET and C#.NET Language — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 1.1 What the .NET Framework is | 30 min | Easy | ".NET is a language" | Framework or .NET 10 for three clients |
| 1.2 C# and VB.NET | 30 min | Easy | case-sensitivity; "VB.NET is VB6 renamed" | Hello in both, plus a comparison table |
| 1.3 Components, MSIL and JIT | 40 min | Hard | the two compilations | Trace a program from source to native code |
| 1.4 Scope of .NET | 20 min | Easy | "Web Forms runs on a Linux server" | Practice Q13 (Dharan college) |
| 1.5a The CLR | 20 min | Medium | "GC frees an object at once" | CLR services table from memory |
| 1.5b The CTS | 30 min | Medium | `int` and `Int32` seen as two types | Predict CTS names with `GetType` |
| 1.5c The CLS and mixing languages | 35 min | Hard | CTS and CLS mixed up | Practice Q10: fix a non-CLS library |
| 1.6 The class library | 35 min | Medium | "`using` loads the library" | Pick namespaces for five tasks |

**Needs from before:** compiling C to a native `.exe`; Java bytecode and the JVM; classes and objects. **Sets up:** Unit 2 (value and reference types, from 1.5b); Unit 3 (`Main` and building projects); Units 5–7 tour `System.Windows.Forms`, `System.Data` and `System.Web` (1.6).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.1 What the .NET Framework is

*30 min · Session 1 · Easy*

::: keyidea
The .NET Framework is a Windows **platform**: a runtime (the CLR) that runs managed code, plus a class library that every .NET language shares.
:::

**Open with.** Sita writes the fee calculation in C#; Ram writes receipt printing in VB.NET. Ask: "How can Ram's code call Sita's class directly?" Collect guesses; the unit answers it. Show Figure 1.1.

**Board example.** Two columns: **managed code** (runs under the CLR, which handles memory, type checks and errors) and **unmanaged code** (runs straight on the OS, like a C program). Then draw Figure 1.2: Framework 1.0 (2002) to 4.8, and the modern line from .NET Core (2016) to .NET 5 (2020) to .NET 10 (2025). Say: 4.8.1 is the last Framework version [verify].

**Ask the class.**

1. "Is .NET a language?" → **No: a platform; C# and VB.NET are languages that target it**. "Yes" means they copy the name; compare Java and Kotlin on the JVM.
2. "A web service must run on Linux servers. Framework 4.8 or .NET 10?" → **.NET 10**. Choosing 4.8 means they missed "Windows only".
3. "Why does this course use the Framework, if it gets no new features?" → **ASP.NET Web Forms (Unit 7) exists only there**.

::: misconception
"The Framework is dead, so this course is out of date." The core ideas (CLR, MSIL, CTS, class library) are the same in modern .NET. Only Web Forms and the GAC stay behind.
:::

**Check before moving on.** "Managed or unmanaged: a C program compiled with `gcc`?" (unmanaged)

**Assign.**

- **Easy:** Practice Q1, Q2.
- **Core:** Three clients: a Windows-only shop, a Linux-hosted website, a college that needs Web Forms. Framework 4.x or modern .NET for each, with one reason from the comparison table. *Rubric: right choice (1 each), reason from the table (1 each).*
- **Stretch:** Make your own five-row table comparing Framework 4.x and modern .NET, from memory, then check it against Notes 1.1.

**Use.** Notes 1.1, Figures 1.1 and 1.2, Framework vs modern .NET table · Exam: Q1, Q2.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.2 C# and VB.NET

*30 min · Session 1 · Easy*

::: keyidea
C# and VB.NET differ in **syntax only**. Both compile to the same MSIL and use the same runtime and library.
:::

**Open with.** Live in Visual Studio: **File > New > Project > Console App (.NET Framework)**, once in C#, once in Visual Basic; **Ctrl+F5**. Both print their hello line with the same `Console.WriteLine`.

**Board example.** Put the two Hello programs side by side. Point at: `using System;` / `Imports System`; `class Program` / `Module HelloVb`; `static void Main` / `Sub Main()`. `static`, because no object exists at start-up; a VB.NET module's members are all shared already. Cover the VB.NET column of the comparison table and let students fill it from the code.

**Ask the class.**

1. "`Dim city As String = "Biratnagar"` in C#?" → **`string city = "Biratnagar";`**. A missing `;` shows they still think line-ends close statements.
2. "Declare `Total`, then use `total`. C# and VB.NET?" → **C#: error CS0103; VB.NET: works, names are case-insensitive**. Run it live.
3. "Which language's `.exe` can do more?" → **neither: same MSIL**.

::: misconception
"VB.NET is Visual Basic 6 renamed, so it is weaker." It was rebuilt for .NET: classes, inheritance, interfaces, exceptions, same MSIL. VB6 code does not even compile in VB.NET unchanged.
:::

**Check before moving on.** "Write `Dim marks As Integer = 85` in C#." (`int marks = 85;`)

**Assign.**

- **Easy:** Rewrite three VB.NET declarations (`Integer`, `String`, `Double`) in C#.
- **Core:** Create, run and screenshot Hello in both languages. Add a five-row table of differences you can see in your own code. *Rubric: both programs run (2), five correct differences (5), each row shows both syntaxes (3).*
- **Stretch:** Show one name clash that compiles in C# but not in VB.NET, and explain why.

**Use.** Notes 1.2, "Your first program in both languages", comparison table · Lab: Introduction to IDE.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.3 Components, MSIL and JIT

*40 min · Session 2 · Hard (the central idea of the unit)*

::: keyidea
There are **two compilations**. `csc.exe`/`vbc.exe` turn source into MSIL in an assembly; at run time the CLR's JIT compiler turns each method into native code on its **first** call.
:::

**Open with.** "When you press Ctrl+F5, what happens between your `.cs` file and the text on screen?" A recipe in a common language (MSIL) that a local cook (the JIT compiler) prepares once in each kitchen.

**Board example.** Draw Figure 1.3 (languages, CLS/CTS, ASP.NET/WinForms/ADO.NET, BCL, CLR, Windows), then Figure 1.4: `.cs`/`.vb` → compiler → assembly (MSIL + metadata + manifest) → class loader → JIT → native code. Live: `ildasm HelloCs.exe`, find only `ldstr` and `call`. Then private assembly vs shared assembly in the GAC (needs a strong name).

**Ask the class.**

1. ConcepTest 1: "What does `Hello.exe` contain?" → **MSIL, metadata and a manifest**. "Native code" means they think .NET compiles like C; "MSIL plus the CLR" means every program carries its own runtime.
2. ConcepTest 2: "`CalculateFee` is called 1,000 times. How often does the JIT convert it?" → **once**. "1,000" means they think native code is thrown away; "per line" means JIT = interpreter.
3. "Metadata or manifest: the list of other assemblies needed?" → **manifest**. Metadata describes types and members.

::: misconception
"C# is interpreted, like Python." The JIT *compiles* each method once and the processor runs native code. Nothing runs line by line.
:::

**Check before moving on.** "Order: JIT compiler, `csc.exe`, class loader, native code." (`csc.exe`, class loader, JIT compiler, native code)

**Assign.**

- **Easy:** Practice Q3, Q5.
- **Core:** Practice Q7: the compile and run path with a diagram. *Rubric: compile-time stage (1), assembly contents (1), class loader and JIT (1), first-call-only (1), diagram (1).*
- **Stretch:** Practice Q8: why the C# program runs unchanged on 32-bit and 64-bit PCs.

**Use.** Notes 1.3, Figures 1.3 and 1.4, "Looking inside HelloCs.exe" · Interactive: Two compilations: MSIL, then JIT · Exam: Q3, Q5, Q7, Q8, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.4 Scope of .NET

*20 min · Session 2 · Easy*

::: keyidea
.NET covers desktop, web, data, services, cloud, mobile and games. This course builds three: **Windows Forms** (Unit 5), **ADO.NET** (Unit 6) and **ASP.NET Web Forms** (Unit 7).
:::

**Open with.** "Supermarket billing screens, bank systems, admission portals: what are they written in?" Often C#. Nepali job portals list "C#/.NET developer" posts, especially in banking.

**Board example.** The pharmacy in Pokhara: (a) billing on two Windows PCs → Windows Forms; (b) stock database → SQL Server through ADO.NET (`SqlConnection`); (c) a stock-check website → Web Forms now, or ASP.NET Core on modern .NET for a new long-lived project; (d) any mix of C# and VB.NET, one CLR.

**Ask the class.**

1. "A college server runs Linux. Results website?" → **ASP.NET Core on modern .NET**. "Web Forms" means they missed that the Framework is Windows only.
2. "A bus company wants a phone app?" → **.NET MAUI** (Xamarin in older projects).
3. "Two reasons a bank picks .NET?" → **productivity (designers, big library) and safety (managed code, GC)**.

::: misconception
".NET is only for Windows desktop programs." Older books say so. Since .NET Core (2016) it runs on Linux and macOS, powers web and cloud services, and C# scripts the Unity game engine.
:::

**In-class activity (12 min, think-pair-share).** "Five clients": grocery billing on one Windows PC · results online on a Linux server · clinic program saving to SQL Server · bus-ticket phone app · student 2D game. (*Windows Forms or WPF; ASP.NET Core; ADO.NET; .NET MAUI; Unity with C#*) If a pair writes "Web Forms" for the Linux one, send them to the first row of the table in 1.1.

**Check before moving on.** "One technology each: Windows inventory screen, reading SQL Server, a website." (Windows Forms; ADO.NET; ASP.NET)

**Assign.**

- **Easy:** Name the unit of this course that builds each of the three course technologies.
- **Core:** Practice Q13 (Dharan college) in groups of four: one technology and one reason per part, then the old VB.NET library. *Rubric: right technology (1 each), Framework vs modern .NET justified (2), library reuse explained (2).*
- **Stretch:** Redo the pharmacy example for a hospital that also wants a phone app.

**Use.** Notes 1.4, scope table, "Choosing a .NET technology for a pharmacy" · Exam: Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.5a The CLR

*20 min · Session 3 · Medium*

::: keyidea
The **CLR** is the execution engine: it loads assemblies, verifies type safety, JIT-compiles MSIL, collects garbage, and handles exceptions, threads and security. It is to .NET what the JVM is to Java.
:::

**Open with.** "In C, who frees memory?" You, with `free()`; forget one and a long-running program eats RAM. "In C# you write `new` and never free anything. Who does it?"

**Board example.** The CLR services table, one line each: class loader, code verifier, JIT, garbage collector, exception manager, threads, security engine, interop. Then garbage collection: objects no variable can reach are freed; generations 0, 1, 2; new objects in gen 0; survivors move up. Most die young, so gen 0 is checked often and older ones rarely.

**Ask the class.**

1. "The CLR or the class library: `Console.WriteLine`? The JIT compiler?" → **library; CLR**. Ask: "Does it run my program, or do I call it?"
2. "When does the GC free an object you stopped using?" → **when the CLR decides, not at once**.
3. "Which CLR service passes errors to `try`/`catch`, even across languages?" → **the exception manager**. "Garbage collector" means they think of the CLR as memory only.

::: misconception
"The garbage collector frees an object as soon as I finish with it." It runs when the CLR decides. Use the `malloc`/`free` comparison: the CLR, not the programmer, picks the moment.
:::

**Check before moving on.** "Name three CLR services." (any three from the table)

**Assign.**

- **Easy:** Write the full forms of CLR, CTS, CLS, FCL, BCL, MSIL, JIT and GAC.
- **Core:** Write the CLR services table from memory, one line each, then mark what you missed. *Rubric: eight services (4), correct one-line role (4), GC generations explained (2).*
- **Stretch:** Practice Q12: CLR functions, JIT and GC, compared with the JVM.

**Use.** Notes 1.5 "The Common Language Runtime", Figure 1.5, CLR services table · Exam: Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.5b The CTS

*30 min · Session 3 · Medium*

::: keyidea
Every type in every .NET language maps to one **CTS** type. `int`, `Integer` and `Int32` are nicknames for `System.Int32`. Types are **value types** (hold data) or **reference types** (hold a reference to a heap object).
:::

**Open with.** "Sita's C# method takes an `int`; Ram passes an `Integer`. How does the computer know they are the same?"

**Board example.** The CTS table with the C# and VB.NET columns covered; students guess, then reveal. Run `CtsDemo`: `marks.GetType().FullName` and `total.GetType().FullName` both print `System.Int32`; `int.MaxValue` is 2147483647 in both languages, because the CTS fixes 32 bits; `int` is a value type, `string` is not. Note `System.DateTime` has a VB.NET keyword (`Date`) but none in C#, and `uint` (`UInteger`) is the one row that is not CLS-compliant: save it for 1.5c. Then students predict the "Your turn" `TryTypes` lines on paper and compare with a neighbour before running it.

**Ask the class.**

1. ConcepTest 3: "`a.GetType().Name + " " + (typeof(int) == typeof(Int32))`?" → **`Int32 True`**. "`int`" means they think the keyword is the real name; "False" means two similar types.
2. "CTS name of VB.NET `Integer`?" → **`System.Int32`**.
3. "Value or reference: `System.String`?" → **reference**.

::: misconception
"`int` in C# and `Integer` in VB.NET are two types that convert." They are one type. That is why Ram's code can call Sita's method with no conversion.
:::

**Check before moving on.** "Output of `Console.WriteLine(typeof(long).FullName);`?" (`System.Int64`; VB.NET keyword `Long`)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** Pick five rows of the CTS table. Write the predicted `FullName` and value/reference answer for each, then a C# program using `typeof(...).FullName` and `IsValueType` that checks them. *Rubric: five predictions written first (3), program runs (3), output matches or mismatch explained (4).*
- **Stretch:** Write the same program in VB.NET with `GetType(...)` and show both print identical lines.

**Use.** Notes 1.5 "The Common Type System", CTS table, "Proving that int and Integer are the same CTS type" · Exam: Q1, Q6.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.5c The CLS and mixing languages

*35 min · Sessions 3–4 · Hard*

::: keyidea
The **CLS** is a **subset** of the CTS: rules a library's **public** members follow so every language can use them. No unsigned types, no names that differ only in case. Inside a method, any CTS type is fine.
:::

**Open with.** Draw a big circle (CTS) with a smaller one inside (CLS). Put `int` in the small circle and `uint` between the two.

**Board example.** Build `FeeLib` with `[assembly: CLSCompliant(true)]` and `public uint TotalFee(uint months)`. Read the warnings CS3002 and CS3001; change both `uint` to `int`; build clean. Then `GradeLib`: a VB.NET class library, **Add Reference > Projects**, `using GradeLib;`, `new Grader()` from C#; prints `85 -> A`, `67 -> B`, `42 -> C`.

**Ask the class.**

1. ConcepTest 4: "`uint rate` inside a public method that takes and returns `int`. Build result?" → **no CLS warning**. "Error" means they think rules stop the build; "warning" means they think rules cover locals.
2. "Public `GetMarks()` and `getMarks()`. VB.NET problem?" → **it sees one name twice; case-only difference breaks a CLS rule**.
3. "Why can C# call `GradeOf` with no conversion?" → **`Integer` and `int` are both `System.Int32`, and only CLS types are used**.

::: misconception
"CTS and CLS are the same thing." The CTS is the *full* set of types; the CLS is the smaller set of rules for public members. `uint` is in the CTS, not the CLS.
:::

**Check before moving on.** "One type that is in the CTS but not in the CLS?" (`System.UInt32` / `uint`)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** *One library, two languages.* VB.NET `HostelLib` with `FeeFor(months)`: Rs. 2500 a month, plus Rs. 500 once if over 3 months unpaid; call from C#. Tests: 2 → 5000, 3 → 7500, 5 → 13000. Half a page using MSIL, metadata, CTS, CLR. *Rubric (10): correct fees (3), C# references and calls it (3), four words used correctly (3), clear names and comments (1).*
- **Stretch:** Practice Q10: find and fix both CLS problems.

**Use.** Notes 1.5 "The Common Language Specification", "A VB.NET library used from C#" · Exam: Q4, Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.6 The class library

*35 min · Session 4 · Medium*

::: keyidea
The **FCL**, with the **BCL** at its core, gives every language the same tested classes, grouped in **namespaces** (logical names) and stored in **assemblies** (physical files).
:::

**Open with.** "You need a square root, a date plus 100 days and a list that grows. In C you write each. In .NET?" Already written, tested and shared.

**Board example.** Figure 1.6 and the namespace table. Stress: a namespace is a *logical* group of names; an assembly is a *physical* file, and one can hold many of the other. Run `LibraryTour`; students predict each line: `12`, `2025-04-11`, `72, 65, 90, 81`, `90`, `77`, `KATHMANDU`. `AddDays` handles month lengths; the average is 308 / 4 = 77. Then live: remove the `GradeLib` reference but keep `using GradeLib;`. The build fails: why?

**Ask the class.**

1. "Which namespace for reading `marks.txt`? A `Dictionary`? `StringBuilder`? SQL Server?" → **`System.IO`; `System.Collections.Generic`; `System.Text`; `System.Data.SqlClient`**.
2. "BCL or FCL: `System.Windows.Forms.Form`?" → **FCL**; `String`, `Console`, `Math` are BCL.
3. "`using System.Windows.Forms;` in a console project gives 'Forms does not exist'. Fix?" → **Add Reference to the assembly**. "Add another `using`" means they think `using` loads code.

::: misconception
"`using System.Data;` adds the database library, like `#include`." `using` only allows short names and loads nothing; the project needs a *reference* to the assembly.
:::

**Check before moving on.** "What two things let you write `new Grader()` in C#?" (a reference to `GradeLib`, and `using GradeLib;`)

**Assign.**

- **Easy:** Practice Q9.
- **Core:** Write a C# program that uses one class each from `System`, `System.Collections.Generic`, `System.Text` and `System.Linq`, with a comment naming each namespace. *Rubric: four namespaces used correctly (4), program runs (3), comments name the namespace (3).*
- **Stretch:** Explain, with `mscorlib.dll` as the example, how one assembly holds several namespaces.

**Use.** Notes 1.6, Figure 1.6, namespace table, "A short tour of the class library" · Exam: Q9.
