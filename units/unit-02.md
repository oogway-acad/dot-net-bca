# Unit 2: Language Basics

## Learning objectives
By the end of this unit you will be able to:

1. Choose data types and convert between them safely. *(Apply)*
2. Compare `string` with `StringBuilder` and decide when each is right. *(Analyse)*
3. Explain boxing and unboxing with a memory diagram. *(Understand)*
4. Predict the result of C# and VB.NET expressions. *(Apply)*
5. Write programs with control statements, arrays and strings. *(Apply)*
6. Write procedures and functions that pass arguments by value, by `ref` and by `out`. *(Apply)*
7. Handle run-time errors with exceptions. *(Apply)*
8. Design a small class with private data, properties and static members. *(Create)*

## Before you start
- The CTS, value types and reference types (Unit 1, Section 1.5).
- Running a console program in both languages (Unit 1, Section 1.2).
- `if`, loops, arrays, functions and pointers (C programming course); classes and `try`/`catch` (C++/Java course).

::: check
1. Which CTS type do C# `int` and VB.NET `Integer` both name?
2. What does a value-type variable hold? And a reference-type variable?
3. Which part of the CLR frees objects that are no longer used?
:::

## The big picture
Hari moves his uncle's shop billing program from C to .NET, half in C# and half in VB.NET. Strange things happen. `0.1 + 0.2` is not exactly `0.3`. `7 / 2` is `3` in one file and `3.5` in the other. An array declared with `3` has three elements in C# but four in VB.NET. Typing "abc" as a quantity stops the program.

Each follows a clear rule. You can already program, so this unit concentrates on what *differs* from C, C++ and Java, and between C# and VB.NET. Figure 2.1 shows the topics.

```mermaid
%% caption: Figure 2.1 — Concept map of Unit 2
mindmap
  root((Language basics))
    Data
      Variables and types
      String, StringBuilder
      Boxing
      Arrays and strings
    Logic
      Operators
      Control statements
    Structure
      Procedures, functions
      Encapsulation, static
    Safety
      Exception handling
```

**How to run the listings.** Most listings are statements: paste them inside `Main` and add `using System.Text;` (`Imports System.Text`) at the top for `StringBuilder`. Listings 2.7 and 2.9 are complete files: replace the whole file. In VB.NET, keep your project's module name (usually `Module1`), and write `Option Strict On` as the first line; Section 2.1 explains why.

## 2.1 Variables and Data Types
Which type should hold money? In C you would use `double`, but then `(int)(0.29 * 100)` gives 28 paisa, not 29. .NET has a better answer.

::: definition
A **variable** is a named storage place whose value can change while the program runs. Its **data type** fixes its possible values, its size and the operations allowed. A **constant** (`const` / `Const`) is a named value that cannot change.
:::

C# writes the type first (`int qty = 3;`). VB.NET writes `Dim` and `As` (`Dim qty As Integer = 3`). Constants: `const int Max = 100;` and `Const Max As Integer = 100`.

| C# / VB.NET | Size | Holds |
|---|---|---|
| `int` / `Integer` | 4 bytes | about ±2.1 billion |
| `long` / `Long` | 8 bytes | very large whole numbers |
| `double` / `Double` | 8 bytes | 15–16 significant digits, base 2 |
| `decimal` / `Decimal` | 16 bytes | 28–29 significant digits, base 10 |
| `char` / `Char` | 2 bytes | one UTF-16 (Unicode) unit: `'A'` / `"A"c` |
| `bool` / `Boolean` | — | true or false |
| `string` / `String` | varies | text |

Unlike C, sizes are the same on every machine, and `bool` is not a number, so `if (1)` does not compile in C#. All these types except `string` are value types: `b = a` copies their *data*. A reference type copies only the *reference*.

### Starting values and type inference
C# does not compile code that reads an unassigned local variable. VB.NET gives it a default: `0`, `False` or `Nothing` (VB.NET's `null`). In `var total = 5;` or `Dim total = 5`, the compiler *infers* `int`.

### Type conversion
::: definition
**Type conversion** changes a value from one type to another. An **implicit** (widening) conversion is automatic, such as `int` to `long`. An **explicit** (narrowing) conversion may lose data, so you must ask for it, such as `double` to `int`.
:::

For narrowing, C# demands a cast such as `(int)x`. VB.NET by default converts silently; `Option Strict On` makes it demand a conversion function such as `CInt`, so always use it.

::: {.example title="Money and conversion"}
```csharp
// Listing 2.1
double a = 0.1, b = 0.2;
Console.WriteLine(a + b == 0.3);
decimal x = 0.1m, y = 0.2m;       // m marks a decimal literal
Console.WriteLine(x + y == 0.3m);
decimal price = 45.50m;
Console.WriteLine(price * 3);
Console.WriteLine((int)66.7);               // cast cuts off the fraction
Console.WriteLine(Convert.ToInt32(66.7));   // rounds
```

```text
False
True
136.50
66
67
```

```vb
' Listing 2.1
Dim price As Decimal = 45.50D     ' D marks a Decimal
Console.WriteLine(Fix(66.7))      ' Fix cuts off the fraction
Console.WriteLine(CInt(66.7))     ' CInt rounds
```

```text
66
67
```

1. `double` works in base 2, where 0.1 has no exact form, so a tiny error remains. It becomes visible when you compare or cut: `0.29 * 100` is slightly below 29, so `(int)` gives 28.
2. `decimal` works in base 10, so 0.1 is exact and `(int)(0.29m * 100)` gives 29. It is slower, but right for money: $45.50 \times 3 = 136.50$.
3. The cast truncates; `Convert.ToInt32` and `CInt` round. An exact half goes to the *even* neighbour: 2.5 gives 2, 3.5 gives 4.
:::

::: misconception
**"`var` (or `Dim` without a type) makes a variable that can hold anything, as in Python."** After `var n = 5;`, the line `n = "five";` does not compile.
:::

::: keyidea
Use `int` to count, `double` to measure and `decimal` for money, and make every narrowing conversion visible.
:::

::: check
1. Choose a type for (a) a student's fee, (b) the number of students, (c) a measured distance in kilometres. Give reasons.
2. What do `(int)9.99` in C# and `CInt(9.99)` in VB.NET give, and why are they different?
:::

## 2.2 String and String Builder
You call `city.ToUpper()`, print `city`, and it is still in small letters. Is `ToUpper` broken?

::: definition
A **string** is a sequence of Unicode characters stored in an object of type `System.String`. A string is **immutable**: once created, its characters never change. A method that seems to change it returns a *new* string.

**StringBuilder** (namespace `System.Text`) is a class that holds **mutable** (changeable) text, which it edits in place.
:::

::: {.example title="Immutable string, mutable builder"}
```csharp
// Listing 2.2
string city = "pokhara";
city.ToUpper();            // result is lost
Console.WriteLine(city);
city = city.ToUpper();
Console.WriteLine(city);
Console.WriteLine(city == "POKHARA");   // compares text

StringBuilder sb = new StringBuilder("Roll 21");
sb.Append(", Ram");
sb.Replace("21", "22");
Console.WriteLine(sb.ToString());
Console.WriteLine(sb.Length);
```

```vb
' Listing 2.2
Dim city As String = "pokhara"
city.ToUpper()
Console.WriteLine(city)
city = city.ToUpper()
Console.WriteLine(city)
Console.WriteLine(city = "POKHARA")

Dim sb As New StringBuilder("Roll 21")
sb.Append(", Ram").Replace("21", "22")   ' calls can be chained
Console.WriteLine(sb.ToString())
Console.WriteLine(sb.Length)
```

Both print:

```text
pokhara
POKHARA
True
Roll 22, Ram
12
```

`==` on two C# strings compares the characters. In Java, `==` compares references and you need `equals`.
:::

Figure 2.2 shows why this matters in a loop: each `+=` makes a new string and copies all the old characters.

```mermaid
%% caption: Figure 2.2 — Joining text with string and StringBuilder
flowchart LR
  subgraph S["string: s += x"]
    A["A"] -->|copy| B["new object AB"] -->|copy| C["new object ABC"]
  end
  subgraph SB["StringBuilder: Append"]
    D["one object: A, then B, then C"]
  end
```

Add one character 1,000 times. The new strings have lengths 1, 2, …, 1000, so the program writes $1 + 2 + \dots + 1000 = 1000 \times 1001 / 2 = 500500$ characters. A `StringBuilder` writes about 1,000, plus one copy when `ToString()` builds the final string.

::: {.interactive file="string-stringbuilder.html"}
Build the text `KATHMANDU` one letter at a time. Predict how many characters `+=` writes in total, and how many a `StringBuilder` writes with its final copy. Then type the text and compare the two counts.
:::

| Criterion | `string` | `StringBuilder` |
|---|---|---|
| Can change? | No (immutable) | Yes (mutable) |
| Many changes | Slow | Fast |

### Writing strings
- C# joins text with `+`; in VB.NET prefer `&`. In both, `$"Total: {x}"` puts the value of `x` in the text.
- C# has escapes as in C (`"\n"`); `@"C:\notes"` switches them off. VB.NET has none; use `vbCrLf` for a new line.

::: misconception
**"`StringBuilder` is always faster, so never use `+`."** For two or three joins, `+` is clearer and just as good.
:::

::: keyidea
A string never changes, so keep the result of each string method; when a loop builds text, use `StringBuilder`.
:::

::: check
1. After `string s = "Ram "; s.Trim();`, does `s` still end with a space? Explain, and correct the code.
2. One program joins two names; another builds a 20,000-line report. Which needs `StringBuilder`, and why?
:::

## 2.3 Boxing and Unboxing
An `object` variable can store any value, even an `int`, because every type derives from `System.Object`. But it holds a *reference*, and an `int` is plain data. What does the reference point to?

::: definition
**Boxing** is the conversion of a value type to `object` (or to an interface type it implements). The CLR creates an object on the managed heap and copies the value into it. **Unboxing** is the explicit conversion back: the CLR checks the type in the box, then copies the value out.
:::

```mermaid
%% caption: Figure 2.3 — Boxing and unboxing an int
flowchart LR
  subgraph K["Stack (local variables)"]
    M["marks = 75"]
    B["box = reference"]
    U["back = 75"]
  end
  subgraph H["Managed heap"]
    O["Object: type Int32, value 75"]
  end
  M -->|"1 boxing: copy in"| O
  B -.->|refers to| O
  O -->|"2 unboxing: copy out"| U
```

Figure 2.3 shows two copies: one into the box, one out of it. In Listing 2.3, `try`/`catch` works as in Java (Section 2.8).

::: {.example title="A box holds its own copy"}
```csharp
// Listing 2.3
int marks = 75;
object box = marks;        // boxing (implicit)
marks = 80;                // the box does not change
Console.WriteLine(box);
int back = (int)box;       // unboxing (explicit cast)
Console.WriteLine(back + 5);
try
{
    long wrong = (long)box;    // the box holds an int, not a long
}
catch (InvalidCastException)
{
    Console.WriteLine("Wrong type");
}
```

```text
75
80
Wrong type
```

```vb
' Listing 2.3
Dim marks As Integer = 75
Dim box As Object = marks
marks = 80
Console.WriteLine(box)
Dim back As Integer = DirectCast(box, Integer)
Console.WriteLine(back + 5)
```

```text
75
80
```

1. Unboxing must name the exact type in the box. It does not convert, so unbox first, then widen: `(long)(int)box`.
2. VB.NET's `DirectCast` is equally strict, but `CLng(box)` would succeed, because it unboxes *and* converts.
:::

Each boxing creates a heap object for the garbage collector. One is cheap; a million are not. The old `ArrayList` class stores everything as `object`, so it boxes every `int`. `List<int>` (`List(Of Integer)`) stores plain `int` values, and the compiler stops you adding text by mistake.

::: {.interactive file="boxing-memory.html"}
In Listing 2.3, change `(long)box` to `(long)(int)box`. Predict the output and the number of unboxings. Then change the code on the page and watch each copy.
:::

::: misconception
**"The box and the variable are linked, so changing one changes the other."** Boxing *copies* the value, so they are independent.
:::

::: keyidea
Boxing copies a value into a new heap object; unboxing copies it back, only to the same type.
:::

::: check
1. Which lines box or unbox? (a) `object o = 3.5;` (b) `object s = "Ram";` (c) `double d = (double)o;`
2. Why is `List<int>` better than `ArrayList` for a million marks? Give two reasons.
:::

## 2.4 Operators
Hari writes `7 / 2` in both languages and gets two answers. Why?

::: definition
An **operator** is a symbol or keyword that performs an operation on one or more values, called **operands**. **Precedence** is the rule that decides which operator in an expression is applied first.
:::

| Kind | Operation | C# | VB.NET |
|---|---|---|---|
| Arithmetic | Add, subtract, multiply | `+` `-` `*` | `+` `-` `*` |
| | Divide, keep fraction | `/` with a `double` | `/` |
| | Divide, drop fraction | `/` with integers | `\` |
| | Remainder | `%` | `Mod` |
| | Power | `Math.Pow(2, 10)` | `2 ^ 10` |
| Relational | Equal, not equal | `==` `!=` | `=` `<>` |
| | Compare | `<` `>` `<=` `>=` | `<` `>` `<=` `>=` |
| Logical | And, or (short-circuit) | `&&` `\|\|` | `AndAlso` `OrElse` |
| | And, or (both sides) | `&` `\|` | `And` `Or` |
| | Not | `!` | `Not` |
| Assignment | Assign, add and assign | `=` `+=` | `=` `+=` |
| | Add one | `i++` | `i += 1` |
| Other | Join text | `+` | `&` |
| | Choose a value | `c ? a : b` | `If(c, a, b)` |
| | Default for null | `a ?? b` | `If(a, b)` |

**Short-circuit** means the right side is skipped when the left side already decides the answer. So `n != 0 && 10 / n > 1` is safe when `n` is 0.

::: {.example title="Same numbers, different answers"}
```csharp
// Listing 2.4
int max = int.MaxValue;
Console.WriteLine(7 / 2);
Console.WriteLine(7 / 2.0);
Console.WriteLine(-7 % 3);
Console.WriteLine(max + 1);       // wraps round silently
```

```text
3
3.5
-1
-2147483648
```

```vb
' Listing 2.4
Dim max As Integer = Integer.MaxValue
Console.WriteLine(7 / 2)
Console.WriteLine(7 \ 2)
Console.WriteLine(-7 Mod 3)
Try
    Console.WriteLine(max + 1)
Catch ex As OverflowException
    Console.WriteLine("Overflow")
End Try
```

```text
3.5
3
-1
Overflow
```

1. The remainder takes the sign of the left operand, as in C.
2. By default C# ignores integer overflow and VB.NET raises an error. In C#, `checked(max + 1)` also raises `OverflowException`.
:::

### Precedence
In C#, `*`, `/` and `%` share one level and run left to right. VB.NET has separate levels: `^` first, then `*` and `/`, then `\`, then `Mod`, then `+` and `-`.

::: try
Work out C# `7 % 3 * 2` and VB.NET `7 Mod 3 * 2` by hand. First step for C#: equal precedence, so start on the left with `7 % 3`. For VB.NET: `*` comes before `Mod`, so start with `3 * 2`. How would you make both agree?
:::

::: misconception
**"`if (x = 5)` compiles and is always true, as in C."** In C# it is a compile error: `x = 5` is an `int`, and `if` needs a `bool`. In VB.NET, `If x = 5 Then` is a correct comparison.
:::

::: keyidea
C# chooses the kind of division by the operand *types*; VB.NET chooses by the *operator*, `/` or `\`.
:::

::: check
1. `total` and `count` are `int` variables with values 13 and 2. Write a C# expression that gives 6.5.
2. In VB.NET, `If n <> 0 And 10 \ n > 1 Then` fails when `n` is 0. Why? Correct it.
:::

## 2.5 Control statements
A result program must choose a grade, repeat for each student and skip the absent ones. What changes from C?

::: definition
A **control statement** changes the order in which statements run. **Selection** chooses a path (`if`, `switch`). **Iteration** repeats (`for`, `foreach`, `while`, `do`). **Jump** statements move control elsewhere (`break`, `continue`, `return`).
:::

| Purpose | C# | VB.NET |
|---|---|---|
| Choose by condition | `if … else if … else` | `If … Then … ElseIf … Else … End If` |
| Choose by value | `switch` / `case` / `default` | `Select Case` / `Case` / `Case Else` |
| Counted loop | `for (int i = 1; i <= 5; i++)` | `For i As Integer = 1 To 5 … Next` |
| Each item | `foreach (int m in marks)` | `For Each m As Integer In marks … Next` |
| Test first | `while (c)` | `While c … End While` |
| Test last | `do { … } while (c);` | `Do … Loop While c` |
| Leave; next round | `break;` `continue;` | `Exit For`, `Continue For` |

- A C# `case` with statements must not fall into the next one. Forgetting `break` is a compile error, not a hidden bug. Empty cases may be stacked.
- `Select Case` needs no `break`, and a `Case` can be a range: `Case 60 To 79` or `Case Is >= 80`.
- The end value in `For i = 1 To 5` is *included*. Use `Step -1` to count down.

::: {.example title="Grading a class"}
```csharp
// Listing 2.5
int[] marks = { 82, -1, 45, 67 };     // -1 means absent
foreach (int m in marks)
{
    if (m < 0) continue;              // skip this student
    switch (m / 10)                   // 82 / 10 is 8
    {
        case 10:
        case 9:
        case 8:
            Console.WriteLine(m + " A");
            break;
        case 7:
        case 6:
            Console.WriteLine(m + " B");
            break;
        default:
            Console.WriteLine(m + " C");
            break;
    }
}
```

```vb
' Listing 2.5
Dim marks() As Integer = {82, -1, 45, 67}
For Each m As Integer In marks
    If m < 0 Then Continue For
    Select Case m
        Case Is >= 80
            Console.WriteLine(m & " A")
        Case 60 To 79
            Console.WriteLine(m & " B")
        Case Else
            Console.WriteLine(m & " C")
    End Select
Next
```

Both print:

```text
82 A
45 C
67 B
```

1. In C#, integer division turns 80–89 into 8. VB.NET tests ranges directly.
2. `break` leaves only the `switch`; the `foreach` goes on.
:::

Figure 2.4 helps you choose a loop.

```mermaid
%% caption: Figure 2.4 — Choosing a loop
flowchart TB
  A{"Visit every item, no index?"} -->|Yes| B["foreach"]
  A -->|No| C{"Number of rounds known?"}
  C -->|Yes| D["for"]
  C -->|No| E{"Must run at least once?"}
  E -->|Yes| F["do while"]
  E -->|No| G["while"]
```

::: misconception
**"I can change array elements through the `foreach` variable."** In C# `m = 0;` inside `foreach (int m in marks)` is a compile error. In VB.NET it changes only a copy. Use a `for` loop and `marks[i] = 0;`.
:::

::: keyidea
C# forbids `case` fall-through, and the end value of a VB.NET `To` is included.
:::

::: check
1. Which loop fits each task, and why? (a) Ask for a password until it is correct. (b) Print every name in a list. (c) Print the 7 times table to 70.
2. How many times does the body of `For i = 0 To 10` run? And `for (int i = 0; i < 10; i++)`?
:::

## 2.6 Arrays and Strings
Hari stores three prices in VB.NET with `Dim a(3) As Integer`, and his program prints a fourth price, 0. Where does it come from?

::: definition
An **array** is an object that stores a fixed number of elements of the same type, reached by an **index** that starts at 0. An array is a reference type.
:::

C# declares the *number of elements*; VB.NET declares the *last index*.

| Task | C# | VB.NET |
|---|---|---|
| Three elements, all 0 | `int[] a = new int[3];` | `Dim a(2) As Integer` |
| With values | `int[] a = { 5, 9, 2 };` | `Dim a() As Integer = {5, 9, 2}` |
| Bigger copy, keep data | `Array.Resize(ref a, 5);` | `ReDim Preserve a(4)` |
| 2 rows, 3 columns | `int[,] t = new int[2, 3];` | `Dim t(1, 2) As Integer` |
| Two rows, any lengths | `int[][] j = new int[2][];` | `Dim j(1)() As Integer` |

A **rectangular array** (`int[,]`) has rows of equal length. A **jagged array** (`int[][]`) is an array of arrays, so each row can have its own length. Create each row before use: `j[0] = new int[3];`. `Resize` and `ReDim Preserve` make a *new* array and copy the old elements.

Unlike in C, an array knows its size (`a.Length`), and the CLR checks every index: `a[3]` on three elements raises an `IndexOutOfRangeException`.

### Strings as characters
`s[0]` (VB.NET `s(0)`) reads one character, but you cannot assign to it. These work the same in both languages:

| Member | Result for `s = "Kathmandu"` |
|---|---|
| `s.Length` | `9` |
| `s.Substring(0, 3)` (start, length) | `Kat` |
| `s.IndexOf("man")` | `4` (`-1` if not found) |
| `s.Replace("K", "k")` | `kathmandu` |

::: {.example title="Arrays and strings together"}
```csharp
// Listing 2.6
int[] a = new int[3];
int[,] t = new int[2, 3];
Console.WriteLine(a.Length + " " + t.Length);

string[] names = "Sita,Ram,Hari".Split(',');   // string to array
Array.Sort(names);
Console.WriteLine(String.Join(" ", names));    // array to string

char[] letters = names[0].ToCharArray();
Array.Reverse(letters);
Console.WriteLine(new string(letters));
```

```text
3 6
Hari Ram Sita
iraH
```

```vb
' Listing 2.6
Dim a(3) As Integer             ' 3 is the last index
Dim t(1, 2) As Integer
Console.WriteLine(a.Length & " " & t.Length)

Dim names() As String = "Sita,Ram,Hari".Split(","c)
Array.Sort(names)
Console.WriteLine(names(0))
```

```text
4 6
Hari
```

1. `t` has $2 \times 3 = 6$ elements in both.
2. `Split` cuts text at each comma, `Sort` orders the array in place, and `Join` glues it together.
3. To reverse a string, reverse its `char` array.
:::

::: try
Test in C# whether `string w = "level"` is a palindrome (reads the same backwards). First steps: `char[] c = w.ToCharArray();` then `Array.Reverse(c);`. Finish it so that it prints `True` or `False`.
:::

::: misconception
**"`int[] b = a;` makes a second array."** `b` and `a` refer to the *same* array, so `b[0] = 99;` also changes `a[0]`. For a copy use `(int[])a.Clone()`.
:::

::: keyidea
`new int[3]` means three elements; `Dim a(3)` means last index 3, so four elements.
:::

::: check
1. A VB.NET program needs exactly 48 marks. Write the declaration and a loop header that visits them all.
2. Choose a rectangular or a jagged array: (a) a chess board; (b) the marks of students who took different numbers of tests.
:::

## 2.7 Procedure and Functions
You pass `marks` to a method that adds 5, but `marks` stays unchanged. In C you would pass a pointer. And here?

::: definition
A **procedure** is a named block of code that does a task and returns no value: a `void` method in C#, a `Sub` in VB.NET. A **function** returns a value: a method with a return type in C#, a `Function` in VB.NET. A **parameter** is a variable in the definition; an **argument** is the value passed in the call.
:::

In C# both are called *methods* and live inside a class. Both avoid repeated code: write once, call many times.

### Passing arguments
| Way | C# | VB.NET | What the method gets |
|---|---|---|---|
| By value (default) | `int m` | `ByVal m As Integer` (`ByVal` is optional) | A copy |
| By reference | `ref int m` | `ByRef m As Integer` | The caller's own variable |
| Output | `out int q` | `ByRef` (no separate keyword) | The caller's variable, to be filled |
| Any number | `params int[] m` | `ParamArray m() As Integer` | An array of the arguments |

- `ref`: the caller must assign the variable *before* the call.
- `out`: the caller need not assign it, but the method *must*. It suits several results.
- C# repeats `ref` or `out` in the call; VB.NET shows nothing there.

::: {.example title="Four ways to pass"}
```csharp
// Listing 2.7
using System;

class Program
{
    static void AddCopy(int m) { m = m + 5; }
    static void AddReal(ref int m) { m = m + 5; }

    static void Divide(int a, int b, out int q, out int r)
    {
        q = a / b;
        r = a % b;
    }

    static int Total(params int[] list)       // a function
    {
        int sum = 0;
        foreach (int m in list) sum += m;
        return sum;
    }

    static void Main()
    {
        int marks = 60;
        AddCopy(marks);
        Console.WriteLine(marks);
        AddReal(ref marks);
        Console.WriteLine(marks);
        Divide(17, 5, out int q, out int r);
        Console.WriteLine(q + " " + r);
        Console.WriteLine(Total(60, 70, 80));
    }
}
```

```text
60
65
3 2
210
```

```vb
' Listing 2.7
Imports System

Module Module1
    Sub AddReal(ByRef m As Integer)
        m = m + 5
    End Sub

    Function Total(ParamArray list() As Integer) As Integer
        Dim sum As Integer = 0
        For Each m As Integer In list
            sum += m
        Next
        Return sum
    End Function

    Sub Main()
        Dim marks As Integer = 60
        AddReal(marks)
        Console.WriteLine(marks)
        Console.WriteLine(Total(60, 70, 80))
    End Sub
End Module
```

```text
65
210
```

1. `AddCopy` changed its own copy, so `marks` stays 60. `AddReal` worked on the caller's variable (Figure 2.5).
2. `Divide` gives two results: $17 = 5 \times 3 + 2$.
:::

```mermaid
%% caption: Figure 2.5 — Passing by value and by reference
flowchart LR
  subgraph V["By value"]
    A["marks = 60"] -->|copy| B["m: 60, then 65"]
  end
  subgraph R["By reference"]
    C["marks: 60, then 65"] <-->|"same variable"| D["m"]
  end
```

A useful library method works this way: `int.TryParse("45", out int n)` returns `true` and puts 45 in `n`. For `"abc"` it returns `false` and does not crash.

::: misconception
**"An array is a reference type, so it is passed by reference."** By default the *reference* is passed by value. The method can change the elements, because both references lead to one array. But the caller does not see a *new* array assigned to the parameter, unless you use `ref`.
:::

::: keyidea
By value passes a copy; `ref`/`ByRef` passes the variable itself.
:::

::: check
1. Would you use `ref`, `out` or a return value for (a) swapping two numbers, (b) finding the area of a circle, (c) getting both the highest and the lowest mark? Explain.
2. A method contains `void Clear(int[] a) { a[0] = 0; }`. After `Clear(marks)`, is `marks[0]` changed? Why?
:::

## 2.8 Exception Handling
A shopkeeper types "abc" as a quantity and the program closes, losing the bill. How can it survive?

::: definition
An **exception** is an object that describes an error or unexpected event that happens while a program runs. **Exception handling** is dealing with exceptions so that the program can recover or stop cleanly.
:::

- `try` holds the code that may fail; after an error, the rest of it is skipped.
- `catch` runs only if a matching exception occurs; there may be several.
- `finally` runs with or without an exception, so close files and connections there.
- `throw` raises an exception yourself (Listing 2.9).

Every exception class derives from `System.Exception`. Figure 2.6 shows common ones.

```mermaid
%% caption: Figure 2.6 — Part of the exception hierarchy
flowchart LR
  E["Exception"] --> S["SystemException"]
  S --> AR["ArithmeticException"]
  AR --> D["DivideByZeroException"]
  AR --> OV["OverflowException"]
  S --> F["FormatException"]
  S --> I["IndexOutOfRangeException"]
  S --> N["NullReferenceException"]
  S --> AG["ArgumentException"]
```

::: {.example title="Three inputs, three endings"}
```csharp
// Listing 2.8
string[] inputs = { "8", "0", "abc" };
foreach (string text in inputs)
{
    try
    {
        int n = int.Parse(text);
        Console.WriteLine(100 / n);
    }
    catch (DivideByZeroException ex)
    {
        Console.WriteLine(ex.Message);
    }
    catch (FormatException)
    {
        Console.WriteLine("Not a number");
    }
    finally
    {
        Console.WriteLine("Checked " + text);
    }
}
```

```vb
' Listing 2.8
Dim inputs() As String = {"8", "0", "abc"}
For Each text As String In inputs
    Try
        Dim n As Integer = Integer.Parse(text)
        Console.WriteLine(100 \ n)
    Catch ex As DivideByZeroException
        Console.WriteLine(ex.Message)
    Catch ex As FormatException
        Console.WriteLine("Not a number")
    Finally
        Console.WriteLine("Checked " & text)
    End Try
Next
```

Both print:

```text
12
Checked 8
Attempted to divide by zero.
Checked 0
Not a number
Checked abc
```

1. "0": the division throws, and the matching `catch` runs. Every exception has a `Message`.
2. VB.NET needs `\` here: with `/`, dividing by zero gives the `Double` value infinity and no exception.
:::

### Rules and good habits
- **Specific first.** `catch` blocks are tested top to bottom. Putting `catch (Exception)` before a specific type is a compile error in C#.
- **No match?** The CLR looks in the calling method, then its caller, and so on. If nobody catches the exception, the program ends.
- **No checked exceptions.** Java makes you catch some exceptions or declare them with `throws`. C# and VB.NET do not, and the compiler never reminds you.
- **Prevent the expected.** Wrong typing is normal, so test it with `int.TryParse`.

::: misconception
**"An empty `catch { }` makes the program safe."** It only hides the error: the program continues with wrong data. Catch what you can deal with, and report it.
:::

::: keyidea
Catch specific exceptions first, clean up in `finally`, and never hide an error.
:::

::: check
1. A method opens a database connection and then a query fails. Where should the closing code go, and why?
2. What goes wrong if the only handler is `catch (Exception) { }` in a fee program?
:::

## 2.9 Encapsulation, Static Members
If every part of a program can write `student.marks = 500`, sooner or later one will. How can an object protect its data?

::: definition
**Encapsulation** is keeping data and its methods together in one class, and hiding the data so that outside code reaches it only through controlled public members.

A **field** is a variable declared in a class. A **property** is used like a field but runs code: `get` when it is read and `set` when it is written.
:::

A property does the job of Java's `getMarks()` and `setMarks()`, but the caller writes `s.Marks = 85`. Short form when no check is needed: `public string Name { get; set; }`.

| Access modifier (C# / VB.NET) | Who can use the member |
|---|---|
| `private` / `Private` | Only the same class |
| `protected` / `Protected` | The class and classes derived from it |
| `internal` / `Friend` | Any code in the same assembly |
| `public` / `Public` | Any code |

### Static members
::: definition
A **static member** (`static` in C#, `Shared` in VB.NET) belongs to the class itself, not to any object. There is one copy, and you use it through the class name. An **instance member** belongs to each object separately.
:::

You have used static members since Unit 1: `Console.WriteLine`, `Math.Sqrt` and `Main`. A static method has no current object, so it cannot use instance members directly.

::: {.example title="A student who refuses bad marks"}
```csharp
// Listing 2.9
using System;

class Student
{
    private int marks;
    public static int Count { get; private set; }   // one for all students

    public Student() { Count++; }

    public int Marks
    {
        get { return marks; }
        set
        {
            if (value < 0 || value > 100)
                throw new ArgumentException("Marks must be 0 to 100");
            marks = value;
        }
    }
}

class Program
{
    static void Main()
    {
        Student s1 = new Student();
        Student s2 = new Student();
        s1.Marks = 85;
        try { s2.Marks = 500; }
        catch (ArgumentException ex) { Console.WriteLine(ex.Message); }
        Console.WriteLine(s1.Marks + " " + s2.Marks);
        Console.WriteLine(Student.Count);
    }
}
```

```vb
' Listing 2.9
Imports System

Class Student
    Private _marks As Integer          ' "marks" would clash with Marks
    Private Shared _count As Integer     ' one for all students

    Public Sub New()
        _count += 1
    End Sub

    Public Shared ReadOnly Property Count As Integer
        Get
            Return _count
        End Get
    End Property

    Public Property Marks As Integer
        Get
            Return _marks
        End Get
        Set(value As Integer)
            If value < 0 OrElse value > 100 Then
                Throw New ArgumentException("Marks must be 0 to 100")
            End If
            _marks = value
        End Set
    End Property
End Class

Module Module1
    Sub Main()
        Dim s1 As New Student(), s2 As New Student()
        s1.Marks = 85
        Try
            s2.Marks = 500
        Catch ex As ArgumentException
            Console.WriteLine(ex.Message)
        End Try
        Console.WriteLine(s1.Marks & " " & s2.Marks)
        Console.WriteLine(Student.Count)
    End Sub
End Module
```

Both print:

```text
Marks must be 0 to 100
85 0
2
```

1. `marks` is private, so the only way in is the `Marks` property. `value` is the number being assigned.
2. 500 fails the test, so `s2` keeps its default, 0.
3. Each object has its own `marks`, but all share one `Count`, which outside code can read but not change.
:::

::: misconception
**"Making every field private and adding an empty `get`/`set` is encapsulation."** If `set` accepts anything, outside code still controls the data. The class must check, or offer no `set`.
:::

::: keyidea
Keep fields private behind properties; use static for what belongs to the whole class.
:::

::: check
1. A `BankAccount` class has `public decimal Balance;`. What can go wrong? Suggest a better design.
2. Static or instance, and why? (a) a student's name; (b) the college name shared by all students; (c) a method `Square(int n)`.
:::

## Connections
The value and reference types of Unit 1 explain boxing, array copying and parameter passing here. Unit 3 uses control statements, arrays and methods in complete console programs. Unit 4 builds on Section 2.9. In Units 5 and 6, `TryParse`, `try` and `finally` protect forms and database connections.

## Summary
- `decimal` is exact for money; `double` is not. Narrowing conversions should be explicit.
- Strings are immutable; `StringBuilder` suits text built in loops.
- Boxing copies a value type into a heap object; unboxing copies it out to the exact type.
- C# `/` on integers drops the fraction; VB.NET uses `\`. `AndAlso` and `OrElse` short-circuit.
- C# forbids `case` fall-through; `Select Case` accepts ranges; `For … To` includes the end value.
- `new int[3]` has 3 elements; `Dim a(3)` has 4. The CLR checks every index.
- A `Sub` returns nothing; a `Function` returns a value. Arguments go by value unless you use `ref`, `out` or `ByRef`.
- `try`, `catch`, `finally` and `throw` handle errors. .NET has no checked exceptions.
- Encapsulation hides fields behind checked properties. Static (`Shared`) members belong to the class.

## Key terms
| Term | Meaning |
|---|---|
| Type conversion | Changing a value to another type, implicitly or explicitly |
| String | Immutable sequence of Unicode characters |
| StringBuilder | Class holding text that can be changed in place |
| Boxing | Copying a value type into a new object on the heap |
| Unboxing | Copying the value out of the box, to the exact type |
| Short-circuit | Skipping the right operand when the left decides |
| Array | Fixed-size, zero-based object of same-type elements |
| Jagged array | Array of arrays with rows of different lengths |
| Procedure | Code block that returns no value (`Sub`, `void`) |
| Function | Code block that returns a value |
| Exception | Object describing a run-time error |
| Encapsulation | Hiding data in a class behind controlled members |
| Property | Member used like a field that runs `get`/`set` code |
| Static member | Member belonging to the class, not to an object (`Shared`) |

## Practice questions

### Short answer
**Q1.** Differentiate between value types and reference types with one example of each. *[2 marks · Understand]* *(links Unit 1)*

**Q2.** What are boxing and unboxing? *[2 marks · Remember]*

**Q3.** Write the output of C# `Console.WriteLine(9 / 4);` and VB.NET `Console.WriteLine(9 / 4)`. Give the reason. *[2 marks · Apply]*

**Q4.** Differentiate between a `Sub` and a `Function` in VB.NET. *[2 marks · Understand]*

**Q5.** How many elements do `Dim a(5) As Integer` and `int[] a = new int[5];` create? What is the last valid index of each? *[2 marks · Apply]*

**Q6.** Write two differences between `ref` and `out` parameters. *[2 marks · Understand]*

### Medium answer
**Q7.** Compare `String` and `StringBuilder` with code. When should each be used? *[5 marks · Analyse]*

**Q8.** Write a C# program with a function that checks whether a word is a palindrome. Explain how it works. *[5 marks · Apply]*

**Q9.** Explain exception handling in C# with `try`, `catch`, `finally` and `throw`. *[5 marks · Understand]*

**Q10.** A C# library has the method `public static int Half(int n) { return n / 2; }`. A VB.NET program calls `Half(7)`. Later it is rewritten in VB.NET as `Return n / 2`. Analyse what each version gives for 7, and why the first gives the same result from every language. *[5 marks · Analyse]* *(links Unit 1)*

### Long answer
**Q11.** What are procedures and functions? Explain passing arguments by value, by reference and with `out`, with a C# program. State the VB.NET equivalents. *[10 marks · Understand]*

**Q12.** Explain encapsulation and static members. Write a C# class `Account` that protects its balance and counts the accounts opened. Show its use. *[10 marks · Create]*

**Q13.** *Case study.* A store in Butwal has a C# billing program. (a) Prices are `double` and are changed to whole paisa with `(int)(price * 100)`; daily totals are wrong by some paisa. (b) Quantities are read with `int.Parse`, and the program closes when a cashier types "two". (c) A 30,000-line report is built with `report += line` and is very slow. (d) Quantities are kept in an `ArrayList`. (e) The bill total is a public field, and one screen makes it negative by mistake. Evaluate each problem and justify a correction. *[10 marks · Evaluate]*

## Answers

### Before you start
1. `System.Int32`, a 32-bit signed integer.
2. A value-type variable holds the data itself. A reference-type variable holds a reference to an object on the managed heap.
3. The garbage collector.

### 2.1 Variables and Data Types
1. (a) `decimal`, because money must be exact in base 10. (b) `int`, because it is a whole number well inside ±2.1 billion. (c) `double`, because it is a measurement, where a tiny rounding error does not matter.
2. `(int)9.99` gives 9 because a C# cast cuts off the fraction. `CInt(9.99)` gives 10 because it rounds to the nearest whole number.

### 2.2 String and String Builder
1. Yes. `Trim()` returns a new string and the code throws it away; `s` itself cannot change. Correct: `s = s.Trim();`.
2. The report. Each `+=` in a loop would copy all the text written so far into a new string, 20,000 times. A `StringBuilder` adds to the same object. Joining two names once makes only one new string, so `+` is fine.

### 2.3 Boxing and Unboxing
1. (a) Boxing: a `double` goes into an `object`. (b) Neither: a string is already a reference type, so only the reference is copied. (c) Unboxing: the value is copied back to a `double`, the exact type in the box.
2. It does no boxing, so there are not a million extra heap objects for the garbage collector. It is also type-safe: the compiler rejects anything that is not an `int`, and you need no cast when you read.

### 2.4 Operators
1. `(double)total / count` or `total / 2.0`. At least one operand must be a `double` *before* the division. `(double)(total / count)` is wrong: it gives 6.
2. `And` evaluates both sides, so `10 \ n` runs with `n = 0` and raises `DivideByZeroException`. Use `AndAlso`: `If n <> 0 AndAlso 10 \ n > 1 Then`.

**Your turn:** C#: `7 % 3 = 1`, then `1 * 2 = 2`, so the result is 2. VB.NET: `3 * 2 = 6`, then `7 Mod 6 = 1`, so the result is 1. Brackets make them agree: `(7 % 3) * 2` and `(7 Mod 3) * 2` both give 2.

### 2.5 Control statements
1. (a) `do … while`: you must ask at least once, and you do not know how many tries are needed. (b) `foreach`: every item, no index needed. (c) `for`: exactly 10 rounds are known.
2. `For i = 0 To 10` runs 11 times, because 10 is included. The C# loop runs 10 times (0 to 9), because the test is `i < 10`.

### 2.6 Arrays and Strings
1. `Dim marks(47) As Integer`, then `For i As Integer = 0 To 47` (or `0 To marks.Length - 1`). The last index is 47 because counting starts at 0.
2. (a) Rectangular (`char[,]` with 8 rows and 8 columns), since all rows are equal. (b) Jagged (`int[][]`), since each student's row has its own length.

**Your turn:** build a new string from the reversed characters and compare the text.

```csharp
// Listing A1
string w = "level";
char[] c = w.ToCharArray();
Array.Reverse(c);
string back = new string(c);
Console.WriteLine(w == back);
```

```text
True
```

### 2.7 Procedure and Functions
1. (a) `ref`: both variables have values before the call and both must change. (b) A return value: there is one result. (c) `out` for both: two results, and the caller has no starting values to give.
2. Yes. The method gets a copy of the *reference*, which leads to the same array, so `a[0] = 0` changes the caller's element.

### 2.8 Exception Handling
1. In `finally`. It runs whether the query succeeds or fails, so the connection does not stay open.
2. Every error disappears without a message. A fee might not be saved, the clerk believes it was, and the programmer has no clue what happened.

### 2.9 Encapsulation, Static Members
1. Any code can set `Balance` to a negative or wrong amount. Make the field private, give `Balance` a `get` only, and change it only through methods such as `Deposit` and `Withdraw` that check the amount.
2. (a) Instance: each student has a different name. (b) Static: one value is shared by the whole class. (c) Static: it uses only its parameter and needs no object.

### Practice questions
**Q1.** A value-type variable holds its data directly, and assigning it to another variable copies the data; for example `int` (`System.Int32`). A reference-type variable holds a reference to an object on the managed heap, and assignment copies only the reference, so two variables can refer to one object; for example `string` or an array. The CTS defines both groups for every .NET language.

**Q2.** Boxing is the conversion of a value type to `object`: the CLR creates an object on the heap and copies the value into it, as in `object o = 75;`. Unboxing is the explicit conversion back, which copies the value out, as in `int n = (int)o;`. Unboxing must name the exact type in the box, or an `InvalidCastException` occurs.

**Q3.** C# prints `2`. Both operands are `int`, so `/` performs integer division and the fraction is dropped. VB.NET prints `2.25`, because its `/` operator always keeps the fraction, even when both operands are whole numbers. To get 2 in VB.NET, use the integer division operator: `9 \ 4`. To get 2.25 in C#, make one operand a `double`: `9 / 4.0`.

**Q4.** A `Sub` is a procedure: it does a task and returns no value, for example `Sub PrintBill()`. It is called as a statement. A `Function` returns a value of a declared type with `Return`, for example `Function Total(a As Integer, b As Integer) As Integer`. It can be used inside an expression, such as `x = Total(2, 3) * 2`. In C# a `Sub` is a `void` method.

**Q5.** `Dim a(5) As Integer` creates 6 elements, because the number in a VB.NET declaration is the last index; the last valid index is 5. `new int[5]` creates 5 elements, because C# gives the number of elements; the last valid index is 4. In both languages the first index is 0, and using an index outside the range raises an `IndexOutOfRangeException`.

**Q6.** (1) The caller must assign a `ref` variable before the call; an `out` variable need not be assigned first. (2) A method may leave a `ref` parameter unchanged, but it must assign every `out` parameter before it returns. So `ref` suits changing an existing value, such as swapping, and `out` suits returning extra results, as in `int.TryParse`.

**Q7.** Marking points:

- `String` immutable, `StringBuilder` mutable (1 mark)
- What happens in memory when text is joined repeatedly (1 mark)
- Namespace and typical methods (1 mark)
- When to use each (1 mark)
- Correct code (1 mark)

Model answer: A `String` object is **immutable**: after it is created, its characters never change. A method such as `ToUpper()` or the operator `+=` creates a *new* string, copies the characters into it and leaves the old object for the garbage collector. A `StringBuilder`, from the namespace `System.Text`, is **mutable**. Methods such as `Append` and `Replace` change that same object. `ToString()` gives the finished string.

```csharp
// Listing A2
string s = "Bill";
s.ToUpper();                     // result lost: s is unchanged
Console.WriteLine(s);

StringBuilder sb = new StringBuilder();
for (int i = 1; i <= 3; i++)
{
    sb.Append("Item ").Append(i).Append("; ");
}
Console.WriteLine(sb.ToString());
```

```text
Bill
Item 1; Item 2; Item 3; 
```

The first line shows that the string did not change. In the loop, one builder object is changed nine times.

The difference matters when there are many changes. If a loop adds one character 1,000 times with `+=`, the program writes 1 + 2 + … + 1000 = 500,500 characters and creates about 1,000 strings. The builder writes about 1,000 characters, plus one copy when `ToString()` builds the final string.

Use `String` for text that is fixed, compared or joined only a few times, such as a first name and a surname. It is simpler, and equally good there. Use `StringBuilder` when a loop builds or edits text many times, such as a long report. It would be wrong to say that `StringBuilder` is always better: for two or three joins the plain `+` is clearer.

**Q8.** Marking points:

- Function with a `string` parameter and `bool` return type (1 mark)
- Correct reversal or comparison from both ends (2 marks)
- `Main` that tests the function (1 mark)
- Explanation (1 mark)

Model answer:

```csharp
// Listing A3
using System;

class Program
{
    static bool IsPalindrome(string word)
    {
        string w = word.ToLower();      // ignore capital letters
        int left = 0;
        int right = w.Length - 1;       // last valid index
        while (left < right)
        {
            if (w[left] != w[right])
                return false;           // a pair differs
            left++;
            right--;
        }
        return true;                    // all pairs matched
    }

    static void Main()
    {
        Console.WriteLine(IsPalindrome("Madam"));
        Console.WriteLine(IsPalindrome("Nepal"));
    }
}
```

```text
True
False
```

A palindrome reads the same forwards and backwards. `IsPalindrome` is a function because it returns a value, here `true` or `false`. It is static because it needs no object.

First, `ToLower()` creates a new string in small letters, so that `M` and `m` count as equal. The result must be assigned, because strings are immutable. Then two index variables are used. `left` starts at 0, the first character, and `right` starts at `Length - 1`, the last one. The `while` loop compares the two characters. If they differ, the word is not a palindrome and `return false` ends the function at once. If they match, both indexes move one step towards the middle. The loop stops when they meet or cross; every pair has matched, so the function returns `true`.

For "Madam" the pairs are m–m and a–a, so the result is `True`. For "Nepal" the first pair is n–l, so the result is `False` after one comparison. Another method is to copy the word to a `char` array, call `Array.Reverse` and compare the new string with the old one. The two-index method needs no second array.

**Q9.** Marking points:

- Meaning of exception and exception handling (1 mark)
- `try` and `catch`, with order of `catch` blocks (1 mark)
- `finally` (1 mark)
- `throw` (1 mark)
- Correct example (1 mark)

Model answer: An **exception** is an object that describes an error or unexpected event while a program runs, such as division by zero. All exception classes derive from `System.Exception`. **Exception handling** means dealing with such errors so that the program can recover or stop cleanly. C# uses four keywords.

- **`try`** holds the statements that may fail. When one fails, the rest of the block is skipped.
- **`catch`** handles an exception of the named type. There can be several blocks. They are tested from top to bottom, so specific types must come before general ones such as `Exception`.
- **`finally`** runs whether or not there was an exception. It is used to close files and database connections.
- **`throw`** raises an exception, usually because a method received bad data.

```csharp
// Listing A4
using System;

class Program
{
    static int Share(int total, int people)
    {
        if (total < 0)
            throw new ArgumentException("Total is negative");
        return total / people;
    }

    static void Main()
    {
        try
        {
            Console.WriteLine(Share(900, 3));
            Console.WriteLine(Share(900, 0));
        }
        catch (DivideByZeroException)
        {
            Console.WriteLine("No people");
        }
        catch (ArgumentException ex)
        {
            Console.WriteLine(ex.Message);
        }
        finally
        {
            Console.WriteLine("Finished");
        }
    }
}
```

```text
300
No people
Finished
```

The first call works. The second divides by zero inside `Share`, which has no handler, so the CLR looks in the caller, `Main`, and finds a matching `catch`. Then `finally` runs. A negative total would be reported by `throw` and the second `catch`. If no method caught the exception, the program would end. Unlike Java, C# has no checked exceptions, so the compiler does not force the caller to write `try`.

**Q10.** Marking points:

- C# version gives 3, with reason (1 mark)
- The division is fixed when the C# compiler produces MSIL (1 mark)
- `int` and `Integer` are one CTS type, so the call needs no conversion (1 mark)
- VB.NET `/` gives 3.5; result with `Option Strict` On and Off (1 mark)
- Correction with `\` (1 mark)

Model answer: **First version.** `Half(7)` gives 3. In C#, `n` and `2` are both `int`, so `/` is integer division and the fraction is dropped.

The VB.NET caller also gets 3, although VB.NET's own `/` behaves differently. The reason is in Unit 1. The C# compiler has already translated the method into MSIL, and the instruction it chose is an integer division. The calling language does not compile the method again; it only calls the finished code in the assembly, which the JIT compiler turns into native code. The call itself needs no conversion, because `Integer` in VB.NET and `int` in C# are the same CTS type, `System.Int32`. So the method gives the same result from every .NET language.

**Second version.** Now the VB.NET compiler translates `n / 2`. In VB.NET the `/` operator always keeps the fraction, so the expression is the `Double` value 3.5. But the function must return an `Integer`, which is a narrowing conversion.

- With `Option Strict On`, the compiler reports an error, because narrowing must be written explicitly. This is helpful: the programmer sees the problem at once.
- With `Option Strict Off` (the default), VB.NET converts silently and rounds. A half goes to the even neighbour, so 3.5 becomes 4. The program now gives 4 where it used to give 3, with no warning.

**Correction.** Write `Return n \ 2`. The `\` operator is integer division in VB.NET, so 7 gives 3 again. The lesson is that operators belong to the *language*, while types and compiled code belong to the *platform*. Keep `Option Strict On` so that such changes are noticed.

**Q11.** Marking points:

- Definitions of procedure and function, with C# and VB.NET forms (2 marks)
- By value (1 mark)
- By reference (2 marks)
- `out`, and how it differs from `ref` (2 marks)
- Correct program with output (2 marks)
- VB.NET equivalents (1 mark)

Model answer: A **procedure** is a named block of code that does a task and returns no value. In C# it is a `void` method; in VB.NET it is a `Sub`. A **function** returns a value. In C# it is a method with a return type such as `int`; in VB.NET it is a `Function … As Integer`. Both avoid repeated code: you write the code once and call it many times. The variables in the definition are **parameters**; the values in the call are **arguments**. C# has several ways to pass them.

**1. By value.** This is the default. The method receives a *copy* of the argument. Changes to the parameter do not affect the caller's variable. It is the safest way and suits input data. For an array or other reference type, the *reference* is copied, so the method can still change the elements of the caller's array.

**2. By reference (`ref`).** The parameter is another name for the caller's own variable, so a change in the method is a change in the caller. The variable must have a value before the call. The word `ref` is written both in the definition and in the call, which warns the reader. A typical use is swapping two values. In C you would use pointers for this.

**3. Output (`out`).** This also works on the caller's variable, but it is meant for *results*. The caller need not give a value first, and the method must assign the parameter before it returns. It suits methods with more than one result. A well-known example is `int.TryParse(text, out int n)`, which returns `true` or `false` and puts the number in `n`.

```csharp
// Listing A5
using System;

class Program
{
    static void TryChange(int x) { x = 100; }        // by value

    static void Swap(ref int a, ref int b)           // by reference
    {
        int temp = a;
        a = b;
        b = temp;
    }

    static void MinMax(int[] m, out int min, out int max)   // output
    {
        min = m[0];
        max = m[0];
        foreach (int v in m)
        {
            if (v < min) min = v;
            if (v > max) max = v;
        }
    }

    static int Square(int n) { return n * n; }       // function

    static void Main()
    {
        int p = 5, q = 8;
        TryChange(p);
        Console.WriteLine(p);
        Swap(ref p, ref q);
        Console.WriteLine(p + " " + q);
        MinMax(new int[] { 67, 45, 82 }, out int low, out int high);
        Console.WriteLine(low + " " + high);
        Console.WriteLine(Square(9));
    }
}
```

```text
5
8 5
45 82
81
```

`TryChange` sets only its copy to 100, so `p` is still 5. `Swap` exchanges the real variables. `MinMax` returns two results through `out`. `Square` is a function: it returns one value, which is used directly in `WriteLine`.

**VB.NET equivalents.** By value is `ByVal`, the default, and the word may be left out. By reference is `ByRef`, and nothing extra is written in the call. VB.NET has no `out` keyword, so `ByRef` is used for output parameters too. A variable number of arguments is `params` in C# and `ParamArray` in VB.NET.

| Point | By value | `ref` | `out` |
|---|---|---|---|
| Method receives | A copy | The caller's variable | The caller's variable |
| Value needed before the call | Yes | Yes | No |
| Method must assign it | No | No | Yes |

As a rule, pass by value and return one result. Use `ref` or `out` only when the method must change or produce more than one value.

**Q12.** Marking points:

- Encapsulation defined, with its purpose (2 marks)
- Private fields, properties and access modifiers (2 marks)
- Static members and difference from instance members (2 marks)
- Correct `Account` class and test program (3 marks)
- Explanation of the output (1 mark)

Model answer: **Encapsulation** means keeping data and the methods that work on it together in one class, and hiding the data so that outside code can reach it only through controlled public members. It has two benefits. First, the object stays correct, because every change passes a check. Second, the class decides what outside code may do: some data can be read but not changed, and some cannot be seen at all.

In C#, hiding is done with **access modifiers**. A `private` member can be used only inside its own class. A `protected` member can also be used in derived classes, an `internal` member in the same assembly, and a `public` member everywhere. The usual pattern is a private **field** and a public **property**. A property is used like a field, but its `get` part runs when the value is read and its `set` part when it is written. If `set` is private or missing, outside code can read the value but not change it.

A **static member** belongs to the class, not to an object. There is one copy, used through the class name, such as `Account.Opened`. An **instance member**, such as `Balance`, exists separately in each object. A static method has no current object, so it cannot use instance members directly. `Main` and `Math.Sqrt` are static. In VB.NET the keyword is `Shared`.

```csharp
// Listing A6
using System;

class Account
{
    private decimal balance;                        // hidden data
    public static int Opened { get; private set; }  // one for the class

    public Account(decimal first)
    {
        Deposit(first);
        Opened++;
    }

    public decimal Balance                          // read only
    {
        get { return balance; }
    }

    public void Deposit(decimal amount)
    {
        if (amount <= 0)
            throw new ArgumentException("Amount must be positive");
        balance += amount;
    }

    public bool Withdraw(decimal amount)
    {
        if (amount <= 0 || amount > balance) return false;
        balance -= amount;
        return true;
    }
}

class Program
{
    static void Main()
    {
        Account sita = new Account(1000m);
        Account ram = new Account(500m);
        Console.WriteLine(sita.Withdraw(300m));
        Console.WriteLine(ram.Withdraw(900m));
        Console.WriteLine(sita.Balance + " " + ram.Balance);
        Console.WriteLine(Account.Opened);
        try
        {
            ram.Deposit(-50m);
        }
        catch (ArgumentException ex)
        {
            Console.WriteLine(ex.Message);
        }
    }
}
```

```text
True
False
700 500
2
Amount must be positive
```

**How it works.** `balance` is private, so a line such as `ram.balance = 99999;` in `Main` does not compile. `Balance` has only `get`, so it cannot be assigned either. Money moves only through `Deposit` and `Withdraw`, and both check the amount. Sita's withdrawal of 300 succeeds and leaves 700. Ram asks for 900 but has 500, so `Withdraw` returns `false` and his balance does not change. A negative deposit throws an exception before the balance is touched.

Each object has its own `balance`, but `Opened` is static. The constructor adds 1 to the same counter each time, so after two accounts `Account.Opened` is 2. Its `set` is private, so no other class can change the count.

The type `decimal` is used because money must be exact.

**Q13.** Marking points (2 marks for each problem: 1 for the cause, 1 for a justified correction):

- (a) `double` cannot hold 0.29 exactly and the cast truncates; use `decimal`
- (b) `FormatException` from `int.Parse`; use `int.TryParse`
- (c) Strings are immutable; use `StringBuilder`
- (d) `ArrayList` boxes; use `List<int>`
- (e) No encapsulation; use a private field and a checked property

Model answer: The program works in simple tests, but each part has a design fault that shows in daily use.

**(a) Wrong totals.** `double` stores numbers in base 2, and amounts such as 0.29 have no exact form in base 2. The error is tiny, but the cast makes it visible: `0.29 * 100` is slightly below 29, and `(int)` cuts off the fraction, so the result is 28. One whole paisa is lost on each such price. *Correction:* use `decimal` for every price and total, with literals such as `45.50m`. `decimal` works in base 10, so paisa are exact and `(int)(0.29m * 100)` gives 29. It is slower than `double`, but a billing program does not do enough arithmetic for that to matter. Changing only the total is not enough: the prices must be `decimal` too.

**(b) Crash on "two".** `int.Parse` throws a `FormatException` when the text is not a number. Nobody catches it, so the program ends and the bill is lost. *Correction:* use `int.TryParse`, which returns `false` instead of throwing:

```csharp
// Listing A7
string typed = "two";
if (int.TryParse(typed, out int qty) && qty > 0)
{
    Console.WriteLine("Quantity " + qty);
}
else
{
    Console.WriteLine("Please type a whole number above 0");
}
```

```text
Please type a whole number above 0
```

A `try`/`catch` for `FormatException` would also stop the crash. `TryParse` is better here, because wrong typing is normal, not exceptional. The extra test `qty > 0` also stops zero and negative quantities. An empty `catch` would be the worst choice, because it hides the error.

**(c) Slow report.** A string is immutable, so `report += line` creates a new string and copies all the earlier lines each time. With 30,000 lines the same text is copied again and again, and the garbage collector must remove thousands of large strings. *Correction:* create one `StringBuilder`, call `Append` for each line, and call `ToString()` once at the end. The builder adds to the same object, so the old lines are not copied each time.

**(d) `ArrayList`.** It stores every item as `object`. Each `int` quantity is boxed: a new heap object is created and the value copied in. Reading needs a cast that unboxes it. This wastes memory and time. It is also unsafe, since somebody could add text, and the mistake would appear only at run time as an `InvalidCastException`. *Correction:* use `List<int>`. It holds `int` values without boxing, and the compiler rejects any other type.

**(e) Negative total.** A public field can be changed by any screen without any check. This breaks encapsulation. *Correction:* make the field private and offer a `Total` property. The best design has only a `get`: the total changes only when an `AddItem` method adds a price multiplied by a checked quantity. If a `set` is really needed, it should throw an `ArgumentException` for a negative value. Then the faulty screen is found at once, instead of damaging the accounts.

**Priority.** I would correct (a), (b) and (e) first, because they cause wrong money or lost bills. Then (c), because staff wait for it every day. Problem (d) comes last: its effect is small at this size, but the change is easy and makes the code safer.

## Further reading
- Jose Mojica, *C# & VB.NET Conversion Pocket Reference* (O'Reilly Media): side-by-side syntax for types, operators, control statements, arrays, parameters and exceptions (all sections of this unit).
- Evangelos Petroutsos, *Mastering Visual Basic .NET* (BPB Publications): variables, arrays, procedures and strings from the VB.NET side (Sections 2.1, 2.2, 2.5 to 2.7).
