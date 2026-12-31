# Unit 1: Overviews of VB.NET and C#.NET Language — Summary

## Big ideas

- The **.NET Framework** (2002) is a Windows **platform**: a runtime (the **CLR**) plus a large class library. Modern .NET (Core, 5 and later) is its open-source, cross-platform successor with the same core ideas.
- **C#** (C-style, case-sensitive) and **VB.NET** (English keywords, case-insensitive) are two languages for one platform. They differ in syntax only.
- There are **two compilations**: `csc.exe` / `vbc.exe` make **MSIL** in an assembly; at run time the **JIT compiler** turns each method into native code on its first call.
- The **CLR** runs the code, the **CTS** defines one shared set of types, and the **CLS** is the subset of rules that lets every language use a library.
- The **FCL** (with the **BCL** at its core) gives every language the same classes, grouped in namespaces and stored in assemblies.

## Key terms

| Term | Meaning |
|------------------|------------------------------------------------------------------|
| Managed code | code run under the control of the CLR (unmanaged code runs directly on the OS) |
| MSIL / CIL | CPU-independent intermediate language that .NET compilers produce |
| JIT compiler | CLR part that converts MSIL to native code when a method is first called |
| Assembly | `.exe` or `.dll` holding MSIL, metadata and a manifest; the unit of deployment |
| Metadata / manifest | metadata describes the types and members inside; the manifest describes the assembly (name, version, culture, files, dependencies) |
| GAC | machine-wide store for shared, strong-named assemblies |
| CLR | execution engine: loads, verifies, JIT-compiles and runs managed code |
| Garbage collection | automatic freeing of objects no variable can reach; generations 0, 1, 2 |
| CTS | rules defining all .NET types; value types and reference types |
| CLS | subset of CTS rules for public members, so every language can use them |
| FCL / BCL | the full class library / its core of basic types |
| Namespace | named group of related types, e.g. `System.IO` |

## Algorithms and code at a glance

- **From source to running code:** `.cs` / `.vb` → `csc.exe` / `vbc.exe` → assembly (MSIL + metadata) → CLR class loader → JIT compiler → native code runs. Native code stays in memory, so later calls skip the JIT.
- **CTS names:** `int` = `Integer` = `System.Int32` (max 2147483647); `long` = `Long` = `System.Int64`; `string` = `String` = `System.String` (reference type); `uint` = `UInteger` = `System.UInt32` (not in the CLS).
- **CLS check:** `[assembly: CLSCompliant(true)]` makes the C# compiler warn (CS3001, CS3002) about public members that use `uint`; it still builds. Change `uint` to `int` to fix.
- **Using a VB.NET library from C#:** Add Reference to `GradeLib`, then `using GradeLib;`, then `new Grader()`. Output for 85, 67, 42: A, B, C.
- **Namespaces:** files → `System.IO`; `List<T>` → `System.Collections.Generic`; `StringBuilder` → `System.Text`; `Max`, `Average` → `System.Linq`; SQL Server → `System.Data.SqlClient`; forms → `System.Windows.Forms`; ASP.NET → `System.Web`.


## Mistakes to avoid

- ".NET is a programming language." No: it is a platform; C# and VB.NET target it.
- "VB.NET is VB6 renamed, so it is weaker." No: it has classes, inheritance and exceptions, and compiles to the same MSIL.
- "C# is interpreted, because its `.exe` holds no machine code." No: the JIT compiles each method once to native code.
- "CTS and CLS are the same." No: the CLS is a subset; `uint` is in the CTS but not in the CLS.
- "`using System.Data;` adds the library." No: `using` only allows short names; the project needs a reference to the assembly.

## Exam checklist

- I can define the .NET Framework, managed code, MSIL and the GAC, and give two differences between CTS and CLS. *(2 marks)*
- I can write the CTS name of a C# or VB.NET type, e.g. `typeof(long).FullName` gives `System.Int64` (`Long`). *(2 marks)*
- I can explain the compilation and execution of a .NET program with a diagram, and compare it with C. *(5 marks)*
- I can name four namespaces and their uses, and correct a library that breaks the CLS (unsigned types, names differing only in case). *(5 marks)*
- I can explain the main components with a layered diagram, the CLR's services compared with the JVM, and recommend technologies for a case study (Windows Forms, ADO.NET, ASP.NET). *(10 marks)*
