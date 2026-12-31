# Unit 2: Language Basics

## Session 1: Types and strings (2.1, 2.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Use `int` to count, `double` to {{measure}} and {{decimal}} for money. `double` works in base {{2}}, so 0.1 has no exact form; `decimal` works in base {{10}}.

**2.** An {{implicit}} (widening) conversion is automatic, such as `int` to `long`. An {{explicit}} (narrowing) conversion may lose data. In VB.NET, `Option Strict On` makes you write a function such as {{CInt}}.

**3.** Complete the output of Listing 2.1.

| Line | Prints | Why |
|------------------------------|----------|------------------------------------------|
| `a + b == 0.3` (double) | `False` | 0.1 has no exact form in base 2 |
| `x + y == 0.3m` (decimal) | {{True}} | decimal is exact in base 10 |
| `price * 3` (45.50m) | {{136.50}} | exact money |
| `(int)66.7` | {{66}} | the cast {{cuts off}} the fraction |
| `Convert.ToInt32(66.7)` | {{67}} | it {{rounds}} |

**4.** A string is {{immutable}}: a method such as `ToUpper()` returns a {{new}} string. So `city.ToUpper();` alone changes nothing; write {{city = city.ToUpper();}}. A `StringBuilder` (namespace {{System.Text}}) is mutable and edits text in place.

**5.** Adding one character 1,000 times with `+=` writes 1 + 2 + … + 1000 = {{500,500}} characters. A `StringBuilder` writes about {{1,000}}, plus one copy at `ToString()`.

**6.** Why does a program that builds a 20,000-line report need `StringBuilder`, while joining two names does not?

::: answer 3
Each `+=` in a loop copies all the text so far into a new string, 20,000 times. A `StringBuilder` adds to the same object. Joining two names makes only one new string, so `+` is clear and just as good.
:::

## Session 2: Boxing, operators, control statements (2.3, 2.4, 2.5)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** {{Boxing}} copies a value type into a new object on the managed {{heap}}. {{Unboxing}} copies it back, and only to the {{exact}} type in the box.

**2.** Trace Listing 2.3. Start: `int marks = 75;`

| Line | marks | box holds | Result |
|------------------------------|------------|------------|------------------------------|
| `object box = marks;` | 75 | 75 | boxing: copy in |
| `marks = 80;` then print `box` | {{80}} | {{75}} | prints {{75}} |
| `int back = (int)box;` | 80 | 75 | `back + 5` prints {{80}} |
| `long wrong = (long)box;` | 80 | 75 | {{InvalidCastException}} |

**3.** C# chooses the kind of division by the operand {{types}}; VB.NET chooses by the operator: `/` keeps the fraction, {{\\}} drops it. The C# remainder `%` is {{Mod}} in VB.NET. The short-circuit "and" is `&&` in C# and {{AndAlso}} in VB.NET.

**4.** Same line, two languages:

| Task | C# line | C# | VB.NET line | VB.NET |
|--------------|------------------|------------|--------------------|------------|
| Divide | `9 / 2` | {{4}} | `9 / 2` | {{4.5}} |
| Precedence | `9 % 4 * 2` | {{2}} | `9 Mod 4 * 2` | {{1}} |
| Convert | `(int)3.5` | {{3}} | `CInt(3.5)` | {{4}} |
| Convert | `(int)4.5` | {{4}} | `CInt(4.5)` | {{4}} |
| Loop rounds | `i = 1; i < 5` | {{4}} | `For i = 1 To 5` | {{5}} |

**5.** A C# `case` must not fall through, so each needs {{break}}. A VB.NET `Case` can be a range: {{Case 60 To 79}}.

**6.** Row 4 of the table gives the same answer in both languages. Explain why the reasons differ.

::: answer 2
C# `(int)4.5` cuts off the fraction, giving 4. VB.NET `CInt(4.5)` rounds, and an exact half goes to the even neighbour, which is also 4.
:::

## Session 3: Arrays and methods (2.6, 2.7)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** C# declares the number of {{elements}}; VB.NET declares the last {{index}}. So `new int[3]` has {{3}} elements and `Dim a(3) As Integer` has {{4}}.

**2.** A {{rectangular}} array (`int[,]`) has rows of equal length; a {{jagged}} array (`int[][]`) is an array of arrays.

**3.** After `int[] b = a;`, `b` and `a` refer to the {{same}} array. For a real copy write `int[] b = (int[])a.Clone();`.

**4.** Finish the palindrome test:

```csharp
string w = "level";
char[] c = w.ToCharArray();
Array.Reverse(c);
string back = {{new string(c)}};
Console.WriteLine({{w == back}});
```

**5.** Listing 2.7 starts with `marks = 60`. Complete the output.

| Call | Prints | Why |
|------------------------------|------------|--------------------------------|
| `AddCopy(marks)` | 60 | the method changed its own copy |
| `AddReal(ref marks)` | {{65}} | it used the caller's {{variable}} |
| `Divide(17, 5, out q, out r)` | {{3 2}} | 17 = 5 × 3 + 2 |

**6.** A {{ref}} variable must be assigned before the call. An {{out}} parameter must be assigned by the method. VB.NET uses {{ByRef}} for both.

**7.** `Change(int[] a)` sets `a[0] = 9`, then `a = new int[] { 5, 5 };`. Why does the caller's array keep 9 and not become `{ 5, 5 }`?

::: answer 3
The reference is passed by value. Both references lead to one array, so `a[0] = 9` changes it. The new array is stored only in the method's copy `a`, so the caller does not see it.
:::

## Session 4: Exceptions and encapsulation (2.8, 2.9)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** `try` holds code that may fail; after an error, the rest of it is {{skipped}}. `catch` runs only for a {{matching}} exception. {{finally}} runs with or without an exception. {{throw}} raises an exception yourself.

**2.** Trace Listing 2.8.

| Input | In try | catch prints | finally prints |
|--------|----------------------|------------------------------|------------------|
| `"8"` | `100 / 8` prints 12 | — | Checked 8 |
| `"0"` | `100 / 0` throws | {{Attempted to divide by zero.}} | {{Checked 0}} |
| `"abc"` | {{int.Parse}} throws | {{Not a number}} | {{Checked abc}} |

**3.** `catch` blocks are tested top to bottom, so put {{specific}} types first. An empty `catch { }` {{hides}} the error.

**4.** Encapsulation keeps the field {{private}} and lets outside code in through a {{property}}. Its `set` part checks `value` and throws an {{ArgumentException}} for marks outside 0 to 100.

**5.** A {{static}} member (`Shared` in VB.NET) belongs to the class: there is {{one}} copy, used through the class name.

**6.** A store's bill total is a public field, and one screen makes it negative. Give the cause and a correction.

::: answer 3
There is no encapsulation: any code can change a public field without a check. Make the field private and offer a `Total` property with only a `get`, changed through a checked `AddItem` method (or a `set` that throws for a negative value).
:::
