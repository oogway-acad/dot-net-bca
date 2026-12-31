# Unit 1: Overviews of VB.NET and C#.NET Language

## Session 1: The platform and its two languages (1.1, 1.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** The .NET Framework is Microsoft's platform for building and running applications on Windows. It has two main parts: a runtime, the {{CLR}}, and a large {{class library}}.

**2.** {{Managed}} code runs under the control of the CLR. {{Unmanaged}} code, such as a normal C program, runs directly on the operating system.

**3.** .NET is not a language but a {{platform}}. Version {{4.8.1}} is the last Framework version. Modern .NET (Core, 5 and later) runs on Windows, Linux and {{macOS}}. This course uses the Framework because ASP.NET {{Web Forms}} exists only there.

**4.** Complete the comparison.

| Criterion | C# | VB.NET |
|------------------------|-----------------------|-----------------------------|
| Use a namespace | `using System;` | {{Imports System}} |
| Container for `Main` | `class Program` | {{Module HelloVb}} |
| End of statement | {{;}} | end of line |
| Declare a variable | {{int marks = 85;}} | `Dim marks As Integer = 85` |
| Case of names | {{case-sensitive}} | {{case-insensitive}} |
| Compiled output | {{MSIL}} | {{the same MSIL}} |

**5.** In C#, `static void Main` is the {{entry point}}: `static` because no object exists yet at start-up. In VB.NET a {{Module}} holds `Sub Main`; all its members are shared, so it needs no `static`.

**6.** A C# program declares `int Total = 5;` and prints `total`. The same in VB.NET builds and prints 5. Why does only C# fail?

::: answer 3
C# is case-sensitive, so `total` is a different, undeclared name and the compiler gives error CS0103. VB.NET is case-insensitive, so `total` and `Total` are the same variable.
:::

## Session 2: Components and scope (1.3, 1.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** The main components of the .NET Framework: the {{CLR}}, which runs the code; the {{FCL}}, the reusable classes; the {{CTS}} and CLS, the shared type rules; the languages and their compilers; and ADO.NET, Windows Forms and ASP.NET.

**2.** A .NET compiler does not make machine code. It makes {{MSIL}}, a CPU-independent instruction set. At run time the {{JIT}} compiler converts each method to native code on its {{first}} call.

**3.** Complete the path from source to running program (Figure 1.4).

`Hello.cs` → {{csc.exe}} → assembly ({{MSIL}} + metadata) → CLR {{class loader}} → {{JIT compiler}} → native code runs

**4.** An assembly is an `.exe` or `.dll` file. {{Metadata}} describes every type and member inside it; the {{manifest}} describes the assembly itself: name, version, culture, files and dependencies.

**5.** A shared assembly is installed in the {{GAC}} (Global Assembly Cache). It must have a {{strong name}}: name, version, culture and public-key token.

**6.** Five clients: one .NET technology each.

| Client | Technology |
|----------------------------------------------|-----------------------------|
| Grocery shop: billing screen on a Windows PC | {{Windows Forms (or WPF)}} |
| College results online, Linux server | {{ASP.NET Core}} |
| Clinic: Windows program saves to SQL Server | {{ADO.NET}} |
| Bus company: phone app for tickets | {{.NET MAUI}} |
| Student team: a 2D game | {{Unity}} |

**7.** A program calls `CalculateFee` 1,000 times. Why does the JIT compiler convert it only once?

::: answer 3
The JIT compiler converts a method to native code on its first call and keeps that native code in memory. Later calls run the stored native code and skip the JIT step. Nothing is interpreted line by line.
:::

## Session 3: CLR, CTS and CLS (1.5)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** The CLR {{runs}} the code. Its {{class loader}} loads assemblies, its {{code verifier}} checks that MSIL is type-safe, and its {{garbage collector}} frees objects no longer in use.

**2.** In C you call `malloc()` and must remember {{free()}}. In C# you write {{new}} and never free anything. New objects start in generation {{0}}, which is checked often because most objects die young.

**3.** Complete the CTS table.

| CTS type | C# | VB.NET | Value or reference | In the CLS? |
|------------------|-------------|---------------|--------------------|-------------|
| `System.Int32` | `int` | {{Integer}} | Value | Yes |
| `System.Double` | {{double}} | `Double` | {{Value}} | Yes |
| {{System.String}} | `string` | `String` | {{Reference}} | Yes |
| `System.UInt32` | {{uint}} | `UInteger` | Value | {{No}} |

**4.** `int.MaxValue` prints {{2147483647}} in both languages, because the CTS fixes the size of `Int32` at {{32}} bits.

**5.** The CLS is a {{subset}} of the CTS. Its rules apply only to {{public}} members. Two rules: no {{unsigned}} types, and no names that differ only in {{case}}.

**6.** `[assembly: CLSCompliant(true)]` on `public uint TotalFee(uint months)` gives two {{warnings}} (CS3002 and CS3001). The fix: change both `uint` to {{int}}.

**7.** A public method uses `uint rate = 2500;` only as a local variable. Why is there no CLS warning?

::: answer 3
The CLS rules cover only public members: parameters, return types and names that other languages can see. A local variable inside a method is never seen by another language, so any CTS type is fine there.
:::

## Session 4: Mixing languages and the class library (1.5, 1.6)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** `GradeLib` is a VB.NET class library. VB.NET uses the project name as the root namespace, so the full class name is {{GradeLib.Grader}}.

**2.** To use it from C#, Sita needs a {{reference}} to the `GradeLib` assembly (Add Reference) and the line {{using GradeLib;}}.

**3.** Complete the output of `GradeApp` (80 and above A, 60 and above B, else C).

```text
85 -> A
67 -> {{B}}
42 -> {{C}}
```

**4.** C# understands the VB.NET class because `vbc.exe` stored MSIL and {{metadata}} in `GradeLib.dll`, and VB.NET `Integer` and C# `int` are both {{System.Int32}}.

**5.** The {{FCL}} is the whole class library; its core, the {{BCL}}, holds basic types such as `String` and `Console`. A {{namespace}} is a named group of related types.

**6.** Which namespace? Files: {{System.IO}}. `List<T>`: {{System.Collections.Generic}}. `StringBuilder`: {{System.Text}}. `Max()` and `Average()`: {{System.Linq}}. SQL Server connection: {{System.Data.SqlClient}}.

**7.** A student removes the `GradeLib` reference but keeps `using GradeLib;`. Why does the build fail?

::: answer 3
A `using` line only allows short names; it loads nothing. Without a reference to the assembly, the compiler cannot find the namespace or the `Grader` type. A namespace is a logical group of names; an assembly is the physical file.
:::
