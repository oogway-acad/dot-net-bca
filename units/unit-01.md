# Unit 1: Overviews of VB.NET and C#.NET Language

## Learning objectives
By the end of this unit you will be able to:

1. Describe the .NET Framework and how it relates to modern .NET. *(Remember)*
2. Write and run a console program in C# and VB.NET, and compare their syntax. *(Apply)*
3. Explain the main components of the Framework and trace source code through MSIL and the JIT compiler. *(Understand)*
4. Recommend a suitable .NET technology for a given application. *(Evaluate)*
5. Explain the CLR, CTS and CLS, and predict the CTS type of a C# or VB.NET type. *(Apply)*
6. Analyse why a public member breaks cross-language use, using the CLS rules. *(Analyse)*
7. Choose the right class-library namespace for a task. *(Apply)*

## Before you start
- How C source is compiled and linked into a native `.exe` (first-year C programming course).
- How Java compiles to bytecode that the Java Virtual Machine (JVM) runs (C++/Java course).
- Classes, objects and inheritance (OOP course).

::: check
1. A C program compiled on a Windows PC gives `marks.exe`. Can you copy that `.exe` to a Linux machine and run it? Why or why not?
2. What does the Java compiler `javac` produce, and which program runs that output?
3. What is the difference between a class and an object? Give one example from a college database.
:::

## The big picture
Your college asks two students to build a fee system. Sita writes the fee calculation in C#; Ram, who learned Visual Basic at school, writes receipt printing in VB.NET. On most older platforms, joining two languages is painful. In .NET, Ram's code calls Sita's class directly, and both share one huge ready-made library for files, dates, databases, windows and web pages.

How? Both languages compile to the same intermediate language, one shared runtime runs it, and one shared set of type rules describes the data. Figure 1.1 maps these pieces; everything in Units 2 to 7 runs on top of them.

```mermaid
%% caption: Figure 1.1 — Concept map of Unit 1
mindmap
  root((.NET Framework))
    1.1 What it is
      History
      Modern .NET
    1.2 Languages
      C#
      VB.NET
    1.3 Components
      MSIL and JIT
      Assemblies
    1.4 Scope
      Desktop, web, data
    1.5 Building blocks
      CLR
      CTS
      CLS
    1.6 Class library
      BCL and FCL
      Namespaces
```

## 1.1 Introduction to .Net Framework
A C program must be recompiled for every new kind of machine, and it manages its own memory: forget one `free()` and it slowly eats the RAM. Microsoft wanted a platform where programs in *many* languages share one library, work together and have memory managed for them. The answer, released in 2002, was the .NET Framework.

::: definition
The **.NET Framework** is a software platform from Microsoft for building and running applications on Windows. It has two main parts: a runtime environment, the **Common Language Runtime (CLR)**, that loads and runs programs, and a large, reusable **class library** of ready-made types.

**Managed code** is code that runs under the control of the CLR, which handles memory, type checking and errors for it. **Unmanaged code** runs directly on the operating system with no such runtime (for example, a normal C program).
:::

### A short history
Figure 1.2 shows the main releases.

```mermaid
%% caption: Figure 1.2 — Timeline of .NET Framework and modern .NET
flowchart TB
  T1[".NET Framework (Windows only)"] --> A["2002: 1.0 with C#, VB.NET"]
  A --> B["2005: 2.0 adds generics"]
  B --> C["2007: 3.5 adds LINQ"]
  C --> D["2010: 4.0"]
  D --> E["2019: 4.8"]
  T2["Modern .NET (cross-platform)"] --> F["2016: .NET Core 1.0"]
  F --> G["2020: .NET 5"]
  G --> H["2025: .NET 10 (long-term)"]
```

Version 4.8.1, released in 2022, is the last version of the Framework (as of 2026) [verify]. Microsoft still supports it as part of Windows, with security and reliability fixes but no new features.

In 2016 Microsoft started a new, open-source, cross-platform runtime, **.NET Core**. In 2020 it became simply **.NET 5**, with a new version every year since (.NET 10, a long-term-support release, came out in November 2025). Microsoft calls this line "modern .NET".

| Criterion | .NET Framework 4.x | Modern .NET (Core, 5 and later) |
|---|---|---|
| Operating systems | Windows only | Windows, Linux, macOS |
| Source code | Not open source | Open source |
| New features | None now; fixes only | New version every November |
| Default C# version | C# 7.3 | Newest C# for that release |
| Web | ASP.NET Web Forms, MVC | ASP.NET Core (no Web Forms) |
| Shared libraries | Shared assemblies in one machine-wide store (the GAC, Section 1.3) | No GAC. The framework is installed once as a shared runtime; each app keeps its other libraries (NuGet packages) in its own folder |

The core ideas of this unit are the same in both. This course uses **.NET Framework 4.x in Visual Studio**, because ASP.NET Web Forms (Unit 7) exists only there. What you learn carries over to modern .NET.

::: misconception
**".NET is a programming language."** The name sounds like one. In fact .NET is a *platform*; C# and VB.NET are languages that *target* it, as Java and Kotlin target the JVM.
:::

::: keyidea
The .NET Framework is a Windows platform made of a runtime (the CLR) that runs managed code and a class library that every .NET language shares.
:::

::: check
1. Explain in your own words the difference between managed and unmanaged code.
2. A company wants its new web service to run on Linux servers. Should it choose .NET Framework 4.8 or .NET 10? Give one reason.
3. Why does this course use .NET Framework instead of modern .NET, even though the Framework gets no new features?
:::

## 1.2 Introduction to C# and VB
Microsoft shipped two main languages with the Framework in 2002, for two groups of programmers: those coming from C, C++ and Java, and those coming from classic Visual Basic. Which suits you?

::: definition
**C#** (pronounced "C sharp") is a modern, object-oriented language designed at Microsoft for .NET. It is type-safe: the compiler stops you mixing up types by mistake. Its syntax follows the C family: braces, semicolons, case-sensitive names. It is standardised as ECMA-334.

**VB.NET** (Visual Basic .NET) is the object-oriented successor of classic Visual Basic 6, redesigned for .NET. Its syntax uses English keywords (`Dim`, `End If`, `Sub`), one statement per line and case-insensitive names.
:::

Each has its own compiler (`csc.exe` for C#, `vbc.exe` for VB.NET), but both produce the *same* intermediate language.

### Your first program in both languages
In Visual Studio on the lab PC choose **File > New > Project**, pick **Console App (.NET Framework)**, choose the language (C# or Visual Basic), and press **Ctrl+F5** to run without debugging. Visual Studio creates almost exactly this code:

```csharp
using System;          // lets us write Console instead of System.Console

namespace HelloCs
{
    class Program
    {
        // Main is the entry point: the CLR starts running the program here
        static void Main(string[] args)
        {
            Console.WriteLine("Hello from C#!");
        }
    }
}
```

Output:

```text
Hello from C#!
```

```vb
Imports System         ' lets us write Console instead of System.Console

Module HelloVb
    ' Sub Main is the entry point in VB.NET
    Sub Main()
        Console.WriteLine("Hello from VB.NET!")
    End Sub
End Module
```

Output:

```text
Hello from VB.NET!
```

Both programs call the same `Console.WriteLine`, from the shared class library. A VB.NET **module** is a container whose members are all shared (static), so `Sub Main` needs no `static` keyword.

The **entry point** is where the program starts. C# writes `static void Main`: `static` because no object exists yet at start-up, `void` because it returns nothing. VB.NET writes `Sub Main()`: a `Sub` returns nothing (a `Function` returns a value).

| Criterion | C# | VB.NET |
|---|---|---|
| Syntax family | C, C++, Java | Classic Visual Basic |
| Use a namespace | `using System;` | `Imports System` |
| Container for `Main` | `class Program` | `Module HelloVb` |
| Case of names | Case-sensitive (`total` ≠ `Total`) | Case-insensitive (`total` = `Total`) |
| End of statement | `;` | End of line |
| Blocks | `{ }` | `End If`, `End Sub`, `Next` … |
| Declare a variable | `int marks = 85;` | `Dim marks As Integer = 85` |
| Comment | `// note` | `' note` |
| Status (2026) | Actively developed; this course uses C# 7.3 | Supported; Microsoft said in 2020 it will not add new language features |
| Compiled output | Same intermediate language (MSIL, Section 1.3) | Same intermediate language (MSIL, Section 1.3) |

The last row matters most: the language changes how you *write*, not what the program can *do*. This course uses **C# 7.3**, the default for .NET Framework projects.

::: misconception
**"VB.NET is Visual Basic 6 renamed, so it is weaker than C#."** In fact VB.NET was rebuilt for .NET: it has classes, inheritance, interfaces and exceptions, and compiles to the same intermediate language as C#. Old VB6 programs do not even compile in VB.NET without changes.
:::

::: keyidea
C# and VB.NET differ in syntax only; both compile to the same intermediate language and use the same runtime and library.
:::

::: check
1. Rewrite this VB.NET line in C#: `Dim city As String = "Biratnagar"`.
2. A VB.NET program declares `Dim Total As Integer` and later uses `total`. A C# program does the same with `int Total;` and later uses `total`. What happens in each language, and why?
:::

## 1.3 Main components of .Net Framework
When you press Ctrl+F5, what happens between your `.cs` file and the text on the screen? The parts of the Framework answer this (a favourite long exam question).

::: definition
The **main components of the .NET Framework** are:

1. the **Common Language Runtime (CLR)**, which runs the code;
2. the **Framework Class Library (FCL)**, the reusable classes;
3. the **Common Type System (CTS)** and **Common Language Specification (CLS)**, the shared type rules;
4. the **.NET languages and their compilers** (C#, VB.NET and others);
5. the application frameworks built on the library: **ADO.NET** (data access), **Windows Forms** (desktop) and **ASP.NET** (web).
:::

```mermaid
%% caption: Figure 1.3 — Layers of the .NET Framework
flowchart TB
  L["C#, VB.NET, other languages"] --> S["CLS and CTS rules"]
  S --> A["ASP.NET, Windows Forms, ADO.NET"]
  A --> B["Base Class Library"]
  B --> C["Common Language Runtime"]
  C --> O["Windows operating system"]
```

Read Figure 1.3 top down: you write in a language; the CTS and CLS make types from every language fit together; your code calls application frameworks built on the Base Class Library; all of it runs on the CLR, which talks to Windows.

### From source code to running program
Unlike C, a .NET compiler does not produce machine code. It produces an intermediate language that the CLR turns into machine code later.

::: definition
**MSIL** (Microsoft Intermediate Language), standardised as **CIL** (Common Intermediate Language), is a CPU-independent instruction set that .NET compilers produce.

The **JIT (Just-In-Time) compiler** is the part of the CLR that converts MSIL into native machine code for the current processor while the program runs, the first time each method is called.

An **assembly** is the unit of deployment in .NET: an `.exe` or `.dll` file that contains MSIL code, metadata and a manifest. **Metadata** is data that describes every type and member in the assembly. The **manifest** describes the assembly itself: its name, version, culture (language/region), the files that make it up, and the other assemblies it needs.
:::

```mermaid
%% caption: Figure 1.4 — Compile time and run time in .NET
flowchart TB
  A["Hello.cs"] --> C1["csc.exe"]
  B["Hello.vb"] --> C2["vbc.exe"]
  C1 --> D["Assembly: MSIL + metadata"]
  C2 --> D
  D --> E["CLR class loader"]
  E --> F["JIT compiler"]
  F --> G["Native code runs"]
```

At **compile time**, each language compiler produces an assembly of MSIL. At **run time**, the CLR loads the assembly, the JIT compiler converts each method to native code on its first call, and the processor runs it. The native code stays in memory, so later calls skip the JIT step.

Why the extra step? MSIL is the same for every language and processor, so one assembly runs on a 32-bit or 64-bit PC, and C# and VB.NET code mix freely. The cost is a little start-up time, which the **NGen** (Native Image Generator) tool can remove by precompiling.

::: {.interactive file="jit-compiler.html"}
Let `Main` call `PrintReport, ShowFee, PrintReport, PrintReport`. Predict how many methods the JIT compiler converts, with `Main`, and which method it never converts. Type the calls, build, and step through the run.
:::

::: {.example title="Looking inside HelloCs.exe"}
Visual Studio ships **ILDASM** (IL Disassembler). In the Developer Command Prompt type `ildasm HelloCs.exe` and double-click `Main` to see the MSIL (Debug build):

```text
.method private hidebysig static void Main(string[] args) cil managed
{
  .entrypoint
  .maxstack  8
  IL_0000:  nop
  IL_0001:  ldstr      "Hello from C#!"
  IL_0006:  call       void [mscorlib]System.Console::WriteLine(string)
  IL_000b:  nop
  IL_000c:  ret
}
```

1. `cil managed` means managed MSIL, not machine code; `.entrypoint` marks where the CLR starts (`hidebysig` and similar words are details you can ignore).
2. `ldstr` loads the string, `call` calls `WriteLine` (`[mscorlib]` is metadata naming the assembly that holds `Console`), and `ret` returns. `nop` (no operation) instructions are added in Debug builds so the debugger can stop on lines such as the opening brace.
:::

### Kinds of assembly and the GAC
A **private assembly** sits in the application's own folder and is used only by that application. A **shared assembly** is used by many applications and is installed in the Global Assembly Cache:

::: definition
The **Global Assembly Cache (GAC)** is a machine-wide folder where the .NET Framework stores shared assemblies. Only assemblies with a **strong name** (name + version + culture + public-key token, created with a digital key) can go into it, so two versions of one library can live side by side.
:::

For .NET Framework 4.x the GAC is `C:\Windows\Microsoft.NET\assembly`, managed with the `gacutil` tool.

::: misconception
**"C# is interpreted, like Python, because its `.exe` holds no machine code."** But the JIT *compiles* each method to native code once, and the processor runs that directly. Nothing is interpreted line by line.
:::

::: keyidea
Compilers turn every .NET language into MSIL inside an assembly; at run time the CLR's JIT compiler turns that MSIL into native code, method by method.
:::

::: check
1. List the stages a VB.NET source file passes through before its first line runs on the processor.
2. What is the difference between metadata and the manifest of an assembly?
3. Your college's reporting library is used by five different programs on the same server. Would you deploy it as a private or a shared assembly? Explain.
:::

## 1.4 Scope of .Net Technology
Why study .NET? Supermarket billing screens, bank systems and admission portals are often written in C#.

::: definition
The **scope of .NET technology** is the range of application types, devices and industries that .NET supports, from Windows desktop programs and websites to databases, services, cloud, mobile and games.
:::

| Application type | .NET Framework technology | Modern .NET technology (2026) |
|---|---|---|
| Desktop (Windows) | Windows Forms, WPF | Windows Forms, WPF |
| Web sites | ASP.NET Web Forms, ASP.NET MVC | ASP.NET Core, Blazor |
| Database programs | ADO.NET | ADO.NET, Entity Framework Core |
| Services | WCF, ASP.NET Web API, Windows Services | ASP.NET Core Web API, gRPC |
| Mobile | Xamarin (separate product) | .NET MAUI |
| Games | — | Unity game engine uses C# scripts |
| Cloud | Azure SDKs | Azure Functions, containers |

This course builds three: Windows Forms programs (Unit 5), ADO.NET database programs (Unit 6) and ASP.NET Web Forms sites (Unit 7).

### Why companies choose .NET
- **Productivity:** Visual Studio designers and a large library mean less code.
- **Safety:** managed code and garbage collection remove many bugs that crash C programs.
- **Careers:** Nepali job portals often list "C#/.NET developer" posts, especially in banking and enterprise software.

::: {.example title="Choosing a .NET technology for a pharmacy"}
A pharmacy in Pokhara wants (a) a billing program on its two Windows PCs, (b) a stock database, and (c) later, a website where customers check whether a medicine is in stock.

1. **Billing.** Windows PCs, buttons and text boxes: Windows Forms on .NET Framework (Unit 5).
2. **Stock database.** SQL Server, reached through ADO.NET classes such as `SqlConnection` (Unit 6).
3. **Website.** Browsers need a web technology: ASP.NET Web Forms on the Framework (Unit 7); for a new, long-lived project, ASP.NET Core on modern .NET looks further ahead.
4. **Language.** All parts can be C#, or partly VB.NET, since they share the CLR and library.
:::

::: misconception
**".NET is only for Windows desktop programs."** Older books give this impression. Since .NET Core (2016), .NET also runs on Linux and macOS and powers websites and cloud services, and C# is the scripting language of the Unity game engine.
:::

::: keyidea
.NET covers desktop, web, data, services, cloud, mobile and games; this course concentrates on desktop, data and web with the .NET Framework.
:::

::: check
1. Which .NET technology would you use for (a) a Windows inventory screen, (b) reading data from SQL Server, (c) a website? Name one for each.
2. Give two reasons a bank might choose .NET for its internal software.
:::

## 1.5 Building Blocks of .NET Platform (CLR, CTS and CLS)
Sita's C# method takes an `int`; Ram's VB.NET code passes an `Integer`. How does the computer know these are the same? And who frees memory when Ram is finished with an object? The three building blocks in Figure 1.5 answer this.

```mermaid
%% caption: Figure 1.5 — How the three building blocks relate
flowchart TB
  CLS["CLS: rules for public members"] -- "subset of" --> CTS["CTS: all .NET types"]
  CTS -- "used by" --> CLR["CLR: runs the code"]
```

### The Common Language Runtime (CLR)
::: definition
The **Common Language Runtime (CLR)** is the execution engine of the .NET Framework. It loads assemblies, checks code for type safety, JIT-compiles MSIL to native code, manages memory with a garbage collector, and handles exceptions, threads and security.
:::

The CLR is to .NET what the JVM is to Java. Its main services are:

| CLR service | What it does |
|---|---|
| Class loader | Loads assemblies and types into memory when first needed |
| Code verifier | Checks that MSIL is type-safe (strictly enforced for code that is not fully trusted) |
| JIT compiler | Converts MSIL to native code, one method at a time |
| Garbage collector | Frees memory of objects no longer in use |
| Exception manager | Passes errors (exceptions) to `try`/`catch` code, even across languages |
| Thread support | Lets a program run several tasks at once |
| Security engine | Stops code from doing what it is not allowed to do |
| Interop | Lets managed code call unmanaged code such as Windows DLLs and COM components |

::: definition
**Garbage collection (GC)** is the CLR service that automatically finds objects that no variable can reach any more and frees their memory. The **garbage collector** groups objects into **generations** 0, 1 and 2: new objects start in generation 0, and objects that survive a collection move to an older generation.
:::

In C you call `malloc()` and must remember `free()`; in C# you write `new` and never free anything. Most objects die young, so the GC checks generation 0 often and older generations rarely, which keeps collection fast.

### The Common Type System (CTS)
::: definition
The **Common Type System (CTS)** is the set of rules that defines how types are declared, used and managed in the CLR. Every type in every .NET language maps to a CTS type. The CTS divides types into **value types**, which hold their data directly (such as `System.Int32`), and **reference types**, which hold a reference to an object stored on the managed heap (such as `System.String`).
:::

Each language gives its own keyword to a CTS type:

| CTS type | C# keyword | VB.NET keyword | Value or reference | CLS-compliant? |
|---|---|---|---|---|
| `System.Int32` | `int` | `Integer` | Value | Yes |
| `System.Int64` | `long` | `Long` | Value | Yes |
| `System.Double` | `double` | `Double` | Value | Yes |
| `System.Decimal` | `decimal` | `Decimal` | Value | Yes |
| `System.Boolean` | `bool` | `Boolean` | Value | Yes |
| `System.Char` | `char` | `Char` | Value | Yes |
| `System.DateTime` | (none) | `Date` | Value | Yes |
| `System.String` | `string` | `String` | Reference | Yes |
| `System.Object` | `object` | `Object` | Reference | Yes |
| `System.UInt32` | `uint` | `UInteger` | Value | **No** |

::: {.example title="Proving that int and Integer are the same CTS type"}
We ask the CLR for the real type name with `GetType()` (on a variable) and `typeof` / `GetType(...)` (on a type name).

```csharp
using System;

namespace CtsDemo
{
    class Program
    {
        static void Main(string[] args)
        {
            int marks = 85;          // C# keyword
            Int32 total = 500;       // the CTS name of the same type
            Console.WriteLine(marks.GetType().FullName);
            Console.WriteLine(total.GetType().FullName);
            Console.WriteLine(typeof(double).FullName);
            Console.WriteLine(typeof(string).FullName);
            Console.WriteLine(int.MaxValue);
            Console.WriteLine(typeof(int).IsValueType);
            Console.WriteLine(typeof(string).IsValueType);
        }
    }
}
```

```vb
Imports System

Module CtsDemoVb
    Sub Main()
        Dim marks As Integer = 85     ' VB keyword
        Dim total As Int32 = 500      ' the CTS name of the same type
        Console.WriteLine(marks.GetType().FullName)
        Console.WriteLine(total.GetType().FullName)
        Console.WriteLine(GetType(Double).FullName)
        Console.WriteLine(GetType(String).FullName)
        Console.WriteLine(Integer.MaxValue)
        Console.WriteLine(GetType(Integer).IsValueType)
        Console.WriteLine(GetType(String).IsValueType)
    End Sub
End Module
```

Both programs print exactly the same:

```text
System.Int32
System.Int32
System.Double
System.String
2147483647
True
False
```

1. Lines 1–4: `int`, `Integer` and `Int32` all name **one** type, `System.Int32`; likewise for `Double` and `String`. Keywords are only nicknames.
2. Line 5: the largest `Int32` is $2^{31} - 1 = 2147483647$ in both languages, because the CTS fixes its size (32 bits).
3. Lines 6–7: `Int32` is a value type; `String` is a reference type.
:::

::: try
Complete this VB.NET program and predict its four output lines before you run it. Use the CTS table above.

```vb
Imports System

Module TryTypes
    Sub Main()
        Console.WriteLine(GetType(Long).FullName)      ' prints System.Int64
        ' add: the FullName of Char
        ' add: the FullName of Boolean
        ' add: whether Decimal is a value type
    End Sub
End Module
```
:::

### The Common Language Specification (CLS)
Not every language supports every CTS type: some have no unsigned integers (VB.NET gained `UInteger` only in 2005), and VB.NET ignores case.

::: definition
The **Common Language Specification (CLS)** is a subset of the CTS: a set of basic rules that a library's *public* members must follow so that any .NET language can use them. Code that follows these rules is **CLS-compliant**.
:::

Example CLS rules:

- Public members must not use unsigned types such as `uint` or `ulong` (`System.UInt32`, `System.UInt64`) as parameters or return values.
- Two public names must not differ only in letter case.
- Arrays must start at index 0.

The rules apply only to public members; inside a method any CTS type is fine. The `CLSCompliant` attribute asks the C# compiler to check them:

```csharp
using System;
[assembly: CLSCompliant(true)]   // ask the compiler to check the CLS rules

namespace FeeLib
{
    public class FeeCalculator
    {
        // uint is not in the CLS, so some languages may not call this
        public uint TotalFee(uint months)
        {
            return months * 2500;
        }
    }
}
```

The compiler builds the library but gives warnings:

```text
warning CS3002: Return type of 'FeeCalculator.TotalFee(uint)' is not CLS-compliant
warning CS3001: Argument type 'uint' is not CLS-compliant
```

Changing both `uint` to `int` removes the warnings.

::: {.example title="A VB.NET library used from C#"}
Ram writes a grading class in a **VB.NET Class Library (.NET Framework)** project named `GradeLib`. VB.NET uses the project name as the *root namespace*, so the full class name is `GradeLib.Grader`.

```vb
' GradeLib: a VB.NET class library (builds GradeLib.dll)
Public Class Grader
    ' Returns a letter grade for marks out of 100
    Public Function GradeOf(marks As Integer) As String
        If marks >= 80 Then
            Return "A"
        ElseIf marks >= 60 Then
            Return "B"
        Else
            Return "C"
        End If
    End Function
End Class
```

Sita adds a C# console project to the same solution, then right-clicks **References > Add Reference > Projects** and ticks `GradeLib`.

```csharp
using System;
using GradeLib;   // namespace of the VB.NET library

namespace GradeApp
{
    class Program
    {
        static void Main(string[] args)
        {
            Grader g = new Grader();          // a VB.NET class used from C#
            int[] marks = { 85, 67, 42 };
            foreach (int m in marks)
            {
                Console.WriteLine(m + " -> " + g.GradeOf(m));
            }
        }
    }
}
```

Output:

```text
85 -> A
67 -> B
42 -> C
```

1. `vbc.exe` put MSIL and metadata in `GradeLib.dll`; `csc.exe` read that metadata: a public method taking `System.Int32` and returning `System.String`.
2. VB.NET `Integer` and C# `int` are both `System.Int32` and only CLS types are used, so C# calls it with no conversion; one CLR runs both assemblies.
:::

::: misconception
**"CTS and CLS are the same thing."** The CTS is the *full* set of types; the CLS is a *subset* of rules for public members so that *every* language can use them. `uint` is in the CTS but not in the CLS.
:::

::: keyidea
The CLR runs and manages the code, the CTS defines one shared set of types, and the CLS is the subset of rules that lets every language use a library.
:::

::: check
1. Explain why the C# `int` and the VB.NET `Integer` can be passed to each other's methods without any conversion.
2. A C# library has two public methods, `GetMarks()` and `getMarks()`. What problem will a VB.NET programmer have? Which CLS rule is broken?
3. What would go wrong in a long-running server program if there were no garbage collector and programmers forgot to free memory?
:::

## 1.6 The Role of .NET Class Libraries
You need a square root, a date plus 100 days, and a list that grows. In C you would write code for each. In .NET it is already written, tested and shared by every language.

::: definition
The **Framework Class Library (FCL)** is the complete collection of reusable classes, interfaces and value types that ships with the .NET Framework. Its core, the **Base Class Library (BCL)**, holds the basic types every program needs: `Object`, `String`, `Int32`, `Console`, `Math`, collections, files and exceptions.

A **namespace** is a named group of related types, used to organise the library and avoid name clashes, for example `System.IO` for files.
:::

Figure 1.6 and the table below it show the namespaces you will meet most.

```mermaid
%% caption: Figure 1.6 — Some namespaces of the class library
flowchart LR
  S["System"] --> IO["System.IO"]
  S --> CG["System.Collections.Generic"]
  S --> T["System.Text"]
  S --> LQ["System.Linq"]
  S --> D["System.Data"]
  S --> WF["System.Windows.Forms"]
  S --> WB["System.Web"]
```

| Namespace | What it contains | Used in |
|---|---|---|
| `System` | Basic types, `Console`, `Math`, `DateTime`, exceptions | Every unit |
| `System.Collections.Generic` | `List<T>`, `Dictionary<TKey, TValue>` | Units 2–4 |
| `System.Text` | `StringBuilder`, text encodings | Units 2, 6 |
| `System.IO` | Files, folders, streams | Units 3, 5 |
| `System.Linq` | Queries on collections (`Max`, `Average`, `Where`) | Unit 5 |
| `System.Data`, `System.Data.SqlClient` | ADO.NET classes for databases | Unit 6 |
| `System.Windows.Forms` | Forms, buttons, text boxes | Units 5, 6 |
| `System.Web` | ASP.NET pages, sessions, cookies | Unit 7 |

A namespace is a *logical* group of names; an assembly is a *physical* file. One assembly can hold several namespaces (`mscorlib.dll` holds `System`, `System.IO` and more), and one namespace can span several assemblies. To use a class you need a **reference** to its assembly (Add Reference in Visual Studio) and, for short names, a `using`/`Imports` line.

### Why the class library matters
1. **Reuse and reliability:** thousands of tested classes, so you write only your own logic; for example, every form in Unit 5 inherits from `System.Windows.Forms.Form`.
2. **Consistency:** the same classes in every language; learn `Console.WriteLine` once.

::: {.example title="A short tour of the class library"}
The task: for a student's four test marks, print the best and the average, and a date 100 days after the start of term.

```csharp
using System;
using System.Collections.Generic;   // List<T>
using System.Linq;                  // Max(), Average()

namespace LibraryTour
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine(Math.Sqrt(144));                 // System.Math
            DateTime start = new DateTime(2025, 1, 1);         // System.DateTime
            Console.WriteLine(start.AddDays(100).ToString("yyyy-MM-dd"));
            List<int> marks = new List<int> { 72, 65, 90 };
            marks.Add(81);                                     // list grows
            Console.WriteLine(string.Join(", ", marks));
            Console.WriteLine(marks.Max());
            Console.WriteLine(marks.Average());
            Console.WriteLine("kathmandu".ToUpper());          // System.String
        }
    }
}
```

```vb
Imports System
Imports System.Collections.Generic
Imports System.Linq

Module LibraryTourVb
    Sub Main()
        Console.WriteLine(Math.Sqrt(144))
        Dim start As New DateTime(2025, 1, 1)
        Console.WriteLine(start.AddDays(100).ToString("yyyy-MM-dd"))
        Dim marks As New List(Of Integer) From {72, 65, 90}
        marks.Add(81)
        Console.WriteLine(String.Join(", ", marks))
        Console.WriteLine(marks.Max())
        Console.WriteLine(marks.Average())
        Console.WriteLine("kathmandu".ToUpper())
    End Sub
End Module
```

Both print:

```text
12
2025-04-11
72, 65, 90, 81
90
77
KATHMANDU
```

1. `Math.Sqrt` and `DateTime.AddDays` (which handles month lengths: 1 January + 100 days = 11 April 2025) come from `System`.
2. `List<int>` (VB: `List(Of Integer)`) from `System.Collections.Generic` grows with `Add`; an array cannot.
3. `Max()` and `Average()` come from `System.Linq`: $(72 + 65 + 90 + 81) / 4 = 308 / 4 = 77$.
4. Every call is identical in both languages; only the syntax around it changes.
:::

::: try
Without running it, say which namespace (and so which `using` line) each task needs, then check with the table above: (a) reading a text file `marks.txt`; (b) a `Dictionary` of roll numbers to names; (c) building a long string piece by piece with `StringBuilder`; (d) opening a connection to SQL Server. The first is done for you: (a) `System.IO`, so `using System.IO;`.
:::

::: misconception
**"`using System.Data;` adds the database library to my program."** It looks like C's `#include`, but `using` only allows short names and loads nothing. The project must *reference* the assembly (References > Add Reference), or the compiler cannot find the type.
:::

::: keyidea
The class library gives every .NET language the same tested building blocks, organised into namespaces and stored in assemblies.
:::

::: check
1. Explain the difference between the BCL and the FCL with one example class from each.
2. A student adds `using System.Windows.Forms;` to a console project and gets the error "The type or namespace name 'Forms' does not exist". What is missing, and how does she fix it?
3. Explain the difference between a namespace and an assembly.
:::

## Connections
Unit 2 builds on Section 1.5: CTS value and reference types become the data types of C# and VB.NET, and boxing moves between them. Unit 3 returns to `Main` and building projects. Units 5, 6 and 7 tour three large parts of the FCL: `System.Windows.Forms`, `System.Data` (ADO.NET) and `System.Web` (ASP.NET). The same ideas carry over to .NET 10.

## Summary
- The .NET Framework (2002) is a Windows platform: the CLR plus a large class library. Modern .NET (Core, 5 and later) is its open-source, cross-platform successor with the same core ideas.
- C# (C-style, case-sensitive) and VB.NET (English keywords, case-insensitive) are two languages for one platform.
- Every .NET compiler produces MSIL in an assembly (`.exe`/`.dll`) with metadata and a manifest; at run time the JIT compiler turns it into native code, method by method.
- The CLR loads and runs code and provides JIT compilation, garbage collection and exception handling.
- The CTS defines all types; `int` and `Integer` are nicknames for `System.Int32`. Types are value types or reference types.
- The CLS is the subset of CTS rules (no unsigned types or case-only name differences in public members) that lets any language use a library.
- The FCL, with the BCL at its core, gives every language the same classes, grouped in namespaces and stored in assemblies.

## Key terms
| Term | Meaning |
|---|---|
| .NET Framework | Microsoft's Windows platform: a runtime (CLR) plus a class library |
| Managed code | Code run under the control of the CLR |
| Unmanaged code | Code that runs directly on the operating system without the CLR |
| C# | C-style, case-sensitive, object-oriented language designed for .NET |
| VB.NET | Object-oriented successor of Visual Basic 6 with English-like, case-insensitive syntax |
| MSIL / CIL | CPU-independent intermediate language that .NET compilers produce |
| JIT compiler | CLR part that converts MSIL to native code when a method is first called |
| Assembly | `.exe` or `.dll` holding MSIL, metadata and a manifest; the unit of deployment |
| Metadata | Data in an assembly that describes its types and members |
| Manifest | Part of an assembly describing its name, version and dependencies |
| Global Assembly Cache (GAC) | Machine-wide store for shared, strong-named assemblies |
| CLR | Execution engine that loads, verifies, compiles and runs managed code |
| Garbage collection | Automatic freeing of memory of objects that are no longer reachable |
| CTS | Rules defining all types in .NET, shared by every language |
| Value type | Type whose variable holds the data directly, e.g. `System.Int32` |
| Reference type | Type whose variable holds a reference to an object on the heap, e.g. `System.String` |
| CLS | Subset of CTS rules that public members follow so every language can use them |
| FCL | The full class library of the .NET Framework |
| BCL | Core of the FCL with basic types, collections, files and exceptions |
| Namespace | Named group of related types, e.g. `System.IO` |

## Practice questions

### Short answer
**Q1.** What is the .NET Framework? *[2 marks · Remember]*

**Q2.** Define managed code. How is it different from unmanaged code? *[2 marks · Remember]*

**Q3.** What is MSIL? Why do .NET compilers produce MSIL instead of machine code? *[2 marks · Understand]*

**Q4.** Write two differences between CTS and CLS. *[2 marks · Understand]*

**Q5.** What is the Global Assembly Cache (GAC)? *[2 marks · Remember]*

**Q6.** Write the output of `Console.WriteLine(typeof(long).FullName);` and give the VB.NET keyword for the same type. *[2 marks · Apply]*

### Medium answer
**Q7.** Explain the compilation and execution process of a .NET program with a suitable diagram. *[5 marks · Understand]*

**Q8.** Compare how a C program and a C# program are compiled and run. Which one can run unchanged on a 32-bit and a 64-bit Windows PC, and why? *[5 marks · Analyse]* *(links prior course: C programming)*

**Q9.** What is the role of the .NET class library? Name four namespaces and state what each is used for. *[5 marks · Apply]*

**Q10.** A C# developer writes a public library method `public ulong Fine(uint days)` and also a public method `Report()` next to `report()`. The library must be usable from every .NET language, including the college's VB.NET team. Analyse the problems and suggest corrections. *[5 marks · Analyse]*

### Long answer
**Q11.** Explain the main components of the .NET Framework with a neat diagram. *[10 marks · Understand]*

**Q12.** What is the CLR? Explain its functions, including the JIT compiler and garbage collection. Compare the CLR with the Java Virtual Machine. *[10 marks · Understand]* *(links prior course: Java/OOP)*

**Q13.** *Case study.* A college in Dharan wants: (a) a Windows desktop program for its accounts office, (b) a database of student fees, and (c) a website where students check their results. The college already has a VB.NET library written by a former teacher; the new developers know only C#. The servers and office PCs run Windows. Recommend .NET technologies for each part, say whether to use .NET Framework 4.x or modern .NET, and justify how the old VB.NET library can be reused. *[10 marks · Evaluate]*

## Answers

### Before you start
1. No. The C compiler produced native machine code packed in the Windows `.exe` file format, and the code calls Windows functions. Linux uses a different executable format and different system calls, so the file will not run there; you must recompile the source on Linux.
2. `javac` produces bytecode in `.class` files. The Java Virtual Machine (JVM) runs the bytecode.
3. A class is a template that describes data and behaviour; an object is one instance made from it. For example, `Student` is a class; the student with roll number 21 named Anita is an object.

### 1.1 Introduction to .Net Framework
1. Managed code runs under the CLR, which allocates and frees memory, checks types and handles errors. Unmanaged code (such as a C program) runs directly on the operating system, and the programmer must manage memory.
2. .NET 10, because the .NET Framework runs only on Windows while modern .NET runs on Linux too.
3. The course uses Windows Forms and ASP.NET Web Forms. Web Forms exists only in the .NET Framework, and the Framework is still supported on Windows. The core ideas carry over to modern .NET.

### 1.2 Introduction to C# and VB
1. `string city = "Biratnagar";`
2. VB.NET is case-insensitive, so `total` and `Total` are the same variable and the program compiles. C# is case-sensitive, so `total` is a different, undeclared name and the compiler reports an error.

### 1.3 Main components of .Net Framework
1. Source file `.vb` → VB.NET compiler `vbc.exe` → assembly with MSIL and metadata → CLR class loader loads it → JIT compiler converts the called method to native code → the processor runs the native code.
2. Metadata describes each type and member *inside* the assembly (classes, methods, parameter types). The manifest describes the assembly *as a whole*: its name, version, culture, files and the other assemblies it depends on.
3. A shared assembly. One copy, given a strong name and installed in the GAC, serves all five programs, and a new version can be installed beside the old one. (Copying a private assembly into each program's folder also works, but then five copies must be updated separately.)

### 1.4 Scope of .Net Technology
1. (a) Windows Forms (or WPF); (b) ADO.NET (`System.Data.SqlClient`); (c) ASP.NET (Web Forms or MVC on the Framework; ASP.NET Core on modern .NET).
2. Any two: strong integration with Windows and SQL Server; managed code and type safety reduce crashes and memory bugs; a large tested class library speeds development; Visual Studio tools; long-term support from Microsoft.

### 1.5 Building Blocks of .NET Platform (CLR, CTS and CLS)
1. Both keywords are nicknames for the same CTS type, `System.Int32` (32-bit signed integer). After compilation both become `System.Int32` in the MSIL and metadata, so the CLR sees one type.
2. VB.NET is case-insensitive, so it sees `GetMarks` and `getMarks` as the same name and cannot choose between them. The broken CLS rule: public names must not differ only in case.
3. Every request would allocate new memory that is never returned. Memory use would grow until the server ran out of memory, slowed down and crashed (a memory leak).

**Your turn:** the completed program and its output.

```vb
Imports System

Module TryTypes
    Sub Main()
        Console.WriteLine(GetType(Long).FullName)
        Console.WriteLine(GetType(Char).FullName)
        Console.WriteLine(GetType(Boolean).FullName)
        Console.WriteLine(GetType(Decimal).IsValueType)
    End Sub
End Module
```

```text
System.Int64
System.Char
System.Boolean
True
```

### 1.6 The Role of .NET Class Libraries
1. The BCL is the core set of basic types, for example `System.String` or `System.Console`. The FCL is the whole library: the BCL plus larger frameworks, for example `System.Windows.Forms.Button` or `System.Data.SqlClient.SqlConnection`.
2. The project has no reference to the `System.Windows.Forms.dll` assembly. In Solution Explorer, right-click **References > Add Reference**, tick `System.Windows.Forms`, and build again. The `using` line alone cannot load an assembly.
3. A namespace is a logical, named group of types used to organise names (`System.IO`). An assembly is a physical `.dll` or `.exe` file that contains the compiled types. One assembly can hold many namespaces, and one namespace can span several assemblies.

**Your turn:** (a) `System.IO`; (b) `System.Collections.Generic` (`using System.Collections.Generic;`); (c) `System.Text` (`using System.Text;`); (d) `System.Data.SqlClient` (`using System.Data.SqlClient;`).

### Practice questions
**Q1.** The .NET Framework is a software platform from Microsoft for building and running applications on Windows. It consists of the Common Language Runtime, which runs managed code, and the Framework Class Library of reusable classes shared by all .NET languages such as C# and VB.NET.

**Q2.** Managed code is code that runs under the control of the CLR, which manages its memory (garbage collection), checks types and handles exceptions. Unmanaged code, such as a C program, runs directly on the operating system, and the programmer must manage memory and safety.

**Q3.** MSIL (Microsoft Intermediate Language, also CIL) is the CPU-independent instruction set that .NET compilers produce. Compilers produce it so that code from every language looks the same to the CLR (language interoperability) and so that one assembly can be JIT-compiled to native code for whatever processor it runs on.

**Q4.** (1) The CTS defines *all* the types the CLR supports; the CLS is a *subset* of rules from the CTS. (2) The CTS lets types be shared and checked at run time; the CLS ensures that a library's *public* members can be used from *every* .NET language. Example: `uint` is in the CTS but not in the CLS.

**Q5.** The Global Assembly Cache is a machine-wide folder where the .NET Framework stores shared assemblies used by many applications. Only strong-named assemblies (name, version, culture and public key) can be installed there, so several versions of one assembly can exist side by side. In .NET Framework 4.x it is `C:\Windows\Microsoft.NET\assembly`.

**Q6.** Output: `System.Int64`. The VB.NET keyword for this type is `Long`.

**Q7.** Marking points:

- Source code in C#/VB.NET compiled by the language compiler (`csc.exe`/`vbc.exe`) (1 mark)
- Output is an assembly containing MSIL, metadata and manifest, not machine code (1 mark)
- CLR class loader loads the assembly; code is verified for type safety (1 mark)
- JIT compiler converts each method to native code on its first call; native code kept for later calls (1 mark)
- Correct diagram, like Figure 1.4 (1 mark)

Model answer: In .NET, a program passes through two stages. At **compile time**, the programmer's C# source is compiled by `csc.exe` (VB.NET by `vbc.exe`). The compiler does not produce machine code. It produces an **assembly**, an `.exe` or `.dll` file containing MSIL (Microsoft Intermediate Language), **metadata** that describes every type and member, and a **manifest** that describes the assembly's name, version and dependencies. Because every language produces the same MSIL, code from different languages can work together.

At **run time**, the Common Language Runtime takes over. Its class loader loads the assembly and the types it needs. The code is verified to be type-safe. When a method is called for the first time, the **JIT (Just-In-Time) compiler** converts its MSIL into native machine code for the current processor. The processor then runs that native code. The native code stays in memory, so later calls of the same method skip compilation. While the program runs, the CLR also manages memory with the garbage collector and handles exceptions.

Diagram: `.cs`/`.vb` source → compiler → assembly (MSIL + metadata) → CLR class loader → JIT compiler → native code → CPU (as in Figure 1.4).

**Q8.** Marking points:

- C: compiler and linker produce native machine code `.exe` for one processor/OS (1 mark)
- C#: compiler produces MSIL assembly; JIT converts to native code at run time (1 mark)
- C# runs under the CLR (managed: GC, type checks); C runs unmanaged (1 mark)
- The C# assembly can run unchanged on 32-bit and 64-bit Windows, because MSIL is CPU-independent and the JIT produces native code for whichever processor it finds (1 mark)
- C must be recompiled for each target; clear comparison (1 mark)

Model answer: A C program is compiled and linked straight into native machine code. The resulting `.exe` contains instructions for one processor type and one operating system, and it runs directly on that operating system with no runtime in between. The programmer must free memory with `free()`; mistakes cause leaks and crashes.

A C# program is compiled by `csc.exe` into MSIL, stored in an assembly with metadata. MSIL is not machine code. When the program runs, the CLR loads the assembly and its JIT compiler converts each method into native code for the actual processor, the first time it is called. The code is managed: the CLR checks types and the garbage collector frees memory.

Therefore the C# assembly, compiled as MSIL rather than for one processor, can run unchanged on both 32-bit and 64-bit Windows PCs: the JIT on each machine produces the right native code. The C program must be compiled separately for each target. The cost of the C# approach is a small JIT delay when a method first runs.

**Q9.** Marking points:

- Role: reusable, tested classes shared by all .NET languages (1 mark)
- Consistency across languages, productivity, organised by namespaces (1 mark)
- Four namespaces with correct uses (½ mark each, 2 marks)
- BCL as core vs FCL as whole, or a short example (1 mark)

Model answer: The .NET class library (the FCL, with the BCL at its core) is a large collection of ready-made, tested classes that every .NET language can use. Its role is to save the programmer from writing common code again. Because C# and VB.NET call the same classes, such as `Console.WriteLine` or `Math.Sqrt`, what you learn in one language works in the other. The library is organised into namespaces so that names are easy to find and do not clash, and its classes are stored in assemblies that a project references.

Four namespaces:

1. `System`: basic types, `Console`, `Math`, `DateTime`.
2. `System.IO`: reading and writing files and folders.
3. `System.Data` / `System.Data.SqlClient`: ADO.NET classes for database access.
4. `System.Windows.Forms`: forms, buttons and other controls for desktop programs.

For example, `new List<int> { 72, 65, 90 }` from `System.Collections.Generic` gives a list that grows, and `Average()` from `System.Linq` computes the average 77 of 72, 65, 90 and 81 without a loop.

**Q10.** Marking points:

- `ulong` and `uint` are unsigned types, which are not in the CLS (1 mark)
- Some languages may not support unsigned types, so the method is not usable from every language (1 mark)
- `Report()` and `report()` differ only in case; VB.NET is case-insensitive and cannot tell them apart (1 mark)
- Fix: use `long`/`int`, and give the methods different names (1 mark)
- Add `[assembly: CLSCompliant(true)]` so the compiler warns about such problems (1 mark)

Model answer: The library breaks two CLS rules. First, `ulong` (`System.UInt64`) and `uint` (`System.UInt32`) are unsigned types. They are part of the CTS, but not of the CLS, because not every .NET language supports unsigned integers. Modern VB.NET does have `UInteger` and `ULong`, but other .NET languages may not, so a CLS-compliant library avoids them in public members. Second, `Report()` and `report()` differ only in letter case. C# is case-sensitive, so it sees two methods. VB.NET is case-insensitive, so it sees one name twice and cannot decide which method is meant.

Corrections: change the signature to `public long Fine(int days)` (or `decimal` for money); rename one method, for example `Report()` and `DailyReport()`. Finally, add `[assembly: CLSCompliant(true)]` to the library. The C# compiler then warns about every public member that breaks the CLS (warnings such as CS3001 and CS3002), so the problems are caught before any other team meets them.

**Q11.** Marking points:

- Definition of .NET Framework (1 mark)
- Layered diagram: languages, CLS/CTS, ASP.NET/WinForms/ADO.NET, BCL, CLR, OS (2 marks)
- CLR and its main services (2 marks)
- FCL/BCL and namespaces (1 mark)
- CTS and CLS (2 marks)
- Languages/compilers and MSIL/JIT; ADO.NET, Windows Forms and ASP.NET (2 marks)

Model answer: The .NET Framework is Microsoft's platform for building and running applications on Windows. It is made of several components arranged in layers (see Figure 1.3: languages at the top; then the CLS and CTS; then ASP.NET, Windows Forms and ADO.NET; then the Base Class Library; then the CLR; and the Windows operating system at the bottom).

**1. Common Language Runtime (CLR).** The CLR is the execution engine. It loads assemblies with the class loader, verifies that code is type-safe, uses the JIT compiler to turn MSIL into native code, manages memory with the garbage collector, handles exceptions, supports threads, enforces security, and lets managed code call unmanaged code. Code that runs under the CLR is called managed code. For example, when a method finishes with a `Student` object and no variable refers to it any more, the garbage collector frees its memory without any code from the programmer.

**2. Framework Class Library (FCL).** This is a large set of reusable classes shared by every .NET language. Its core, the Base Class Library, provides basic types such as `String` and `Int32`, collections, file input/output and exceptions. Classes are organised into namespaces such as `System`, `System.IO` and `System.Collections.Generic`. For example, one call to `File.ReadAllText` in `System.IO` reads a whole text file, from C# or VB.NET alike.

**3. Common Type System (CTS).** The CTS defines all the types that the CLR supports and how they are declared and used. It divides types into value types (such as `System.Int32`) and reference types (such as `System.String`). Each language keyword maps to a CTS type: C# `int` and VB.NET `Integer` are both `System.Int32`.

**4. Common Language Specification (CLS).** The CLS is a subset of the CTS rules that public members must follow so that every language can use a library, for example no unsigned types and no names that differ only in case.

**5. Languages and compilers.** C#, VB.NET and other languages have compilers (`csc.exe`, `vbc.exe`) that produce MSIL in assemblies containing metadata and a manifest. At run time the JIT compiler converts the MSIL to native code. Because both languages produce the same MSIL, a class written in VB.NET can be used from C# in the same solution.

**6. Application frameworks.** ADO.NET (`System.Data`) gives access to databases such as SQL Server. Windows Forms (`System.Windows.Forms`) builds desktop programs. ASP.NET (`System.Web`) builds web applications. For example, a college fee system could use Windows Forms for the office screens, ADO.NET to store fees in SQL Server and ASP.NET for a results website, all on the same CLR and class library.

Together these components let programmers write in their chosen language, reuse a large library, mix languages in one solution, and rely on the CLR for memory management and safety.

**Q12.** Marking points:

- Definition of CLR as execution engine for managed code (1 mark)
- Class loader and code verification (1 mark)
- JIT compilation explained: MSIL to native on first call, kept in memory (2 marks)
- Garbage collection: automatic freeing of unreachable objects, generations 0/1/2 (2 marks)
- Exception handling, threads, security, interop (2 marks)
- Comparison with JVM: similarities and differences (2 marks)

Model answer: The Common Language Runtime (CLR) is the execution engine of the .NET Framework. Every .NET program, whatever its language, runs under the CLR, which is why such code is called managed code.

**Loading and verification.** When a program starts, the class loader reads the assembly, using its manifest and metadata to find the types and the other assemblies it needs. The code verifier checks that the MSIL is type-safe, for example that it does not treat an integer as an object reference (strictly enforced for code that is not fully trusted).

**JIT compilation.** The assembly contains MSIL, not machine code. The first time a method is called, the JIT compiler converts its MSIL into native code for the current processor. The native code is kept in memory, so later calls run at full speed. This lets one assembly run on different processors.

**Garbage collection.** Programs create objects with `new` but never free them. The garbage collector periodically finds objects that no variable can reach and frees their memory. It groups objects into generations 0, 1 and 2. New objects start in generation 0, which is collected often because most objects die young; objects that survive move to older generations, which are collected less often. This prevents memory leaks and dangling pointers common in C.

**Other services.** The exception manager passes errors to `try`/`catch` blocks, even when the error happens in code written in another language. The CLR supports multiple threads, enforces security, and through interop lets managed code call unmanaged code such as Windows DLLs and COM components.

**CLR and JVM compared.** Both are virtual execution engines: Java compiles to bytecode for the JVM, .NET compiles to MSIL for the CLR, and both use JIT compilation and garbage collection. The main difference is in design aim: the CLR, through the CTS and CLS, was designed from the start for many languages (C#, VB.NET and others) sharing one type system, while the JVM was designed for Java first. Also, the .NET Framework CLR runs only on Windows, while the JVM has always targeted many operating systems (modern .NET is now cross-platform too).

**Q13.** Marking points:

- Desktop: Windows Forms (or WPF) on .NET Framework, with reason (2 marks)
- Database: SQL Server with ADO.NET (`System.Data.SqlClient`) (2 marks)
- Website: ASP.NET Web Forms/MVC on the Framework, or ASP.NET Core with justification (2 marks)
- Choice of .NET Framework 4.x vs modern .NET, justified (2 marks)
- Reuse of VB.NET library: MSIL, CTS, CLS, Add Reference (2 marks)

Model answer: **Desktop accounts program.** The office PCs run Windows and staff need forms, buttons and grids. I recommend a Windows Forms application on .NET Framework 4.x, built in Visual Studio. Windows Forms is simple, the designer is drag-and-drop, and it works well on Windows.

**Fee database.** The fee data should be stored in SQL Server, because it works smoothly with .NET. The desktop program and the website access it through ADO.NET, using classes such as `SqlConnection` and `SqlCommand` from `System.Data.SqlClient`.

**Results website.** Students use browsers, so a web technology is needed. On the .NET Framework, ASP.NET Web Forms lets the developers build pages with controls and code-behind in C#. Since the servers are Windows machines, the Framework runs there without problems.

**Framework or modern .NET?** Everything runs on Windows, the team needs Windows Forms and Web Forms, and the old library targets the Framework, so .NET Framework 4.x is the practical choice now. It is supported as part of Windows. Its limit is that it gets no new features, so if the website later needs Linux hosting or long-term growth, it could move to ASP.NET Core on modern .NET; the C# skills and the core ideas carry over.

**Reusing the VB.NET library.** The C# developers do not need to rewrite or even understand VB.NET syntax. The VB.NET library is already compiled into an assembly of MSIL with metadata. The C# project adds a reference to it (Add Reference) and a `using` line for its namespace, and then creates its objects and calls its methods like any C# class. This works because both languages compile to MSIL, both run on one CLR, and types map to the same CTS types (VB.NET `Integer` and C# `int` are both `System.Int32`). The team should check that the library's public members follow the CLS, for example no unsigned types; if they do, the library can be used from any .NET language.

## Further reading
- Jose Mojica, *C# & VB.NET Conversion Pocket Reference* (O'Reilly Media): side-by-side C# and VB.NET syntax, useful for Section 1.2 and for the rest of the course.
- Evangelos Petroutsos, *Mastering Visual Basic .NET* (BPB Publications): introduction to the .NET Framework, the CLR and the class library from the VB.NET side (Sections 1.1, 1.3, 1.5, 1.6).
- Bill Evjen, Scott Hanselman, Devin Rader, Farhan Muhammad and Srinivasa Sivakumar, *Professional ASP.NET 2.0 Special Edition* (Wrox): the web part of .NET's scope (Section 1.4), and preparation for Unit 7.
