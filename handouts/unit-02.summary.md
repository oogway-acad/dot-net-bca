# Unit 2: Language Basics — Summary

## Big ideas

- Use `int` to count, `double` to measure and `decimal` for money (exact in base 10). Make every narrowing conversion visible: a C# cast, or `CInt` with VB.NET `Option Strict On`.
- A string is **immutable**: keep the result of each method (`s = s.Trim();`). Build text in a loop with `StringBuilder`.
- **Boxing** copies a value into a new heap object; **unboxing** copies it back, only to the exact type.
- The same line can differ: C# picks integer division by the operand types, VB.NET by the operator (`/` or `\`). `new int[3]` has 3 elements; `Dim a(3)` has 4.
- By value passes a copy; `ref` / `ByRef` passes the variable itself. Catch specific exceptions, clean up in `finally`, and hide fields behind checked properties.

## Key terms

| Term | Meaning |
|--------------------|--------------------------------------------------------------|
| Type conversion | changing a value to another type, implicitly (widening) or explicitly (narrowing) |
| String / StringBuilder | immutable Unicode text / text that can be changed in place (`System.Text`) |
| Boxing / unboxing | copying a value type into a heap object / copying it out to the exact type |
| Short-circuit | skipping the right operand when the left decides (`&&`, `AndAlso`) |
| Array | fixed-size, zero-based object of same-type elements; a reference type |
| Jagged array | array of arrays, rows of different lengths (`int[][]`) |
| Procedure / function | code block that returns no value (`void`, `Sub`) / returns a value (`Function`) |
| Exception | object describing a run-time error; all derive from `System.Exception` |
| Encapsulation | hiding data in a class behind controlled public members |
| Property | member used like a field that runs `get` / `set` code |
| Static member | belongs to the class, one copy (`static`, VB.NET `Shared`) |

## Algorithms and code at a glance

| Task | C# | VB.NET |
|----------------------|------------------------------------|------------------------------|
| Money literal; convert | `45.50m`; `(int)x` cuts, `Convert.ToInt32` rounds | `45.50D`; `Fix` cuts, `CInt` rounds |
| Integer division | `7 / 2` (both `int`) = 3; `%` | `7 \ 2` = 3; `Mod` |
| Short-circuit and | `&&` | `AndAlso` |
| Choose by value | `switch`, `case`, `break` required | `Select Case`, `Case 60 To 79` |
| Three elements | `int[] a = new int[3];` | `Dim a(2) As Integer` |
| Pass the variable; output | `ref int m`; `out int q` | `ByRef m As Integer` (both) |
| Handle errors | `try` / `catch (FormatException)` / `finally` / `throw` | `Try` / `Catch ex As …` / `Finally` / `Throw` |
| Checked property | `set` tests `value`, then `throw new ArgumentException(…)` | `Set(value As Integer)` … `Throw New …` |

Results to remember: `0.1 + 0.2 == 0.3` is `False` with `double`, `True` with `decimal`; 1,000 joins with `+=` write 500,500 characters; `Divide(17, 5, …)` gives 3 and 2; `int.TryParse("abc", out n)` returns `false` without a crash.

## Mistakes to avoid

- "`var` makes a variable that holds anything." No: after `var n = 5;`, `n = "five";` does not compile.
- "Calling `s.ToUpper();` changes `s`." No: the new string is lost unless you assign it.
- "The box and the variable are linked." No: boxing copies, so they are independent.
- "An array is a reference type, so it is passed by reference." No: the reference is passed by value; a new array assigned inside is not seen by the caller.
- "`int[] b = a;` makes a second array." No: both refer to one array; use `Clone()`.
- "An empty `catch { }` makes the program safe." No: it hides the error and the program goes on with wrong data.

## Exam checklist

- I can predict C# and VB.NET results for `/`, `\`, `%`, `Mod`, casts and `CInt`, and say how many elements an array declaration creates. *(2 marks)*
- I can define boxing and unboxing, and give two differences between `ref` and `out`, and between a `Sub` and a `Function`. *(2 marks)*
- I can compare `String` and `StringBuilder` with code, and explain `try`, `catch`, `finally` and `throw` with an example. *(5 marks)*
- I can write a C# program that passes arguments by value, `ref` and `out`, and a class that protects its data with a property and counts objects with a static member. *(10 marks)*
- I can evaluate a faulty program (double money, `int.Parse`, `+=` in a loop, `ArrayList`, public field) and justify each correction. *(10 marks)*
