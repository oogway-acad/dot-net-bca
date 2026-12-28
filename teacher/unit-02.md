# Unit 2: Language Basics — Teacher Guide

## At a glance
**Hours:** 4 (four 60-minute sessions). All sessions need a projector with Visual Studio. Sessions 2 and 4 work best in the lab.

**Learning objectives**
1. Choose data types and convert between them safely.
2. Compare `string` with `StringBuilder`.
3. Explain boxing and unboxing with a memory diagram.
4. Predict C# and VB.NET expressions.
5. Write programs with control statements, arrays and strings.
6. Pass arguments by value, `ref` and `out`.
7. Handle run-time errors with exceptions.
8. Design a small class with private data, properties and static members.

**Hardest ideas**
- **The same line can mean different things.** `7 / 2` and the `3` in an array declaration depend on the language (2.4, 2.6).
- **A reference can be passed by value.** Students mix up "reference type" and "by reference" (2.7).
- **Tiny `double` errors matter only when you cut or compare.** They do not add up to lost paisa (2.1).

Nine topics in four hours is tight. The students know loops, functions and classes, so do not teach these again from zero. Spend the time on the differences, and leave syntax tables for reading.

**Before Session 1, check on a lab PC**
- Keep one C# and one VB.NET console project open, side by side.
- Note the module name in a new VB.NET project. The notes say it is usually `Module1` [verify].
- Add `Option Strict On` as the first line of the VB.NET file.

## Session plan

### Session 1 (60 min): Types and strings (2.1, 2.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 3 questions in "Before you start" | Before you start |
| 5-10 | Hari's four surprises: students guess a reason for each; do not answer yet | The big picture, Figure 2.1 |
| 10-25 | Mini-lecture: the types table, `decimal` for money, conversion. Run Listing 2.1; students predict each line first | 2.1 |
| 25-31 | 2.1 "Check yourself" Q1 and Q2, in pairs | 2.1 |
| 31-38 | ConcepTest 1: vote, pair discussion, re-vote | 2.2 |
| 38-50 | Run Listing 2.2. Draw Figure 2.2 and let the class add 1 + 2 + … + 1000; check with the interactive page "String and StringBuilder in memory" | 2.2, Figure 2.2 |
| 50-55 | 2.2 "Check yourself" Q2: which program needs `StringBuilder`? | 2.2 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min): Boxing, operators, control statements (2.3, 2.4, 2.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.2 "Check yourself" Q1; then "Why `decimal` for money?" | 2.1, 2.2 |
| 5-17 | Draw Figure 2.3 one line of Listing 2.3 at a time; students say what each copy holds; replay it on the interactive page "Boxing and unboxing in memory" | 2.3, Figure 2.3 |
| 17-27 | Mini-lecture: only the rows of the operator table that differ; short-circuit; precedence | 2.4 |
| 27-34 | ConcepTest 2: vote, pair discussion, re-vote | 2.4 |
| 34-46 | In-class activity: "Same line, two languages" | 2.4, 2.5 |
| 46-55 | Compare the two versions of Listing 2.5: `case` against `Case 60 To 79`. Choose loops with Figure 2.4 | 2.5, Figure 2.4 |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min): Arrays and methods (2.6, 2.7)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.5 "Check yourself" Q1 and Q2 | 2.5 |
| 5-18 | Mini-lecture: number of elements against last index; rectangular and jagged arrays; Listing 2.6 | 2.6 |
| 18-27 | "Your turn" in pairs: the palindrome test | 2.6 |
| 27-42 | Live: run `AddCopy`, then `AddReal`, then `Divide` from Listing 2.7; students predict each output | 2.7, Figure 2.5 |
| 42-50 | ConcepTest 3: vote, pair discussion, re-vote | 2.7 misconception |
| 50-55 | 2.7 "Check yourself" Q1: `ref`, `out` or a return value? | 2.7 |
| 55-60 | Exit ticket, Session 3 | |

### Session 4 (60 min): Exceptions and encapsulation (2.8, 2.9)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.7 "Check yourself" Q2; then "How many elements has `Dim a(5) As Integer`?" | 2.6, 2.7 |
| 5-19 | Mini-lecture: `try`, `catch`, `finally`, `throw`; Figure 2.6. Trace Listing 2.8 for "8", "0" and "abc" | 2.8, Figure 2.6 |
| 19-26 | ConcepTest 4: vote, pair discussion, re-vote | 2.8 |
| 26-41 | Build Listing 2.9 in three steps: public field, private field with property, static `Count`. Try `s2.Marks = 500` at each step where it is possible | 2.9 |
| 41-55 | Groups: Practice Q13, one part (a) to (e) per group; each gives the cause and the correction in one minute | Practice questions |
| 55-60 | Exit ticket, Session 4 | |

If time is short, set the palindrome and Listing 2.6 as homework. Keep the activity and all four ConcepTests.

## ConcepTests
After each answer, the wrong options are listed with the false belief that leads to each one. All four outputs were checked by running the code.

**ConcepTest 1.** What does this print?

```csharp
string s = "Nepal";
s.Replace("N", "T");
s.ToUpper();
Console.WriteLine(s);
```

A. `Nepal`  B. `Tepal`  C. `TEPAL`  D. `NEPAL`
**Answer: A.** B: `Replace` changes the string but `ToUpper` does not. C: every string method changes the object. D: only the last call counts.

**ConcepTest 2.** In C#: `double avg = 5 / 2; Console.WriteLine(avg);` What is printed?
A. `2.5`  B. `2`  C. `3`  D. Nothing: it does not compile
**Answer: B.** A: the type on the left decides how the division is done. C: integer division rounds. D: an `int` cannot go into a `double` without a cast.

**ConcepTest 3.** What does this print?

```csharp
static void Change(int[] a)
{
    a[0] = 9;
    a = new int[] { 5, 5 };
}

static void Main()
{
    int[] m = { 1, 2 };
    Change(m);
    Console.WriteLine(m[0]);
}
```

A. `1`  B. `5`  C. `9`  D. `0`
**Answer: C.** A: the whole array is copied in the call. B: arrays are passed by reference, so `m` becomes the new array. D: the new array clears the old one.

**ConcepTest 4.** What does this print?

```csharp
try
{
    Console.Write("A ");
    int n = int.Parse("x");
    Console.Write("B ");
}
catch (FormatException) { Console.Write("C "); }
finally { Console.Write("D "); }
```

A. `A C`  B. `A B C D`  C. `A C D`  D. `C D`
**Answer: C.** A: `finally` is skipped after a `catch`. B: the program returns to the `try` block and continues. D: an error cancels everything that `try` already did.

## In-class activity
**"Same line, two languages"** (12 min, Session 2, pairs)

One student is "C#", the other is "VB.NET". Each writes a prediction for their own column without talking (4 min). Pairs then compare and explain every row where the answers differ (4 min). Run the lines on the projector and correct (4 min).

| Task | C# line | C# | VB.NET line | VB.NET |
|---|---|---|---|---|
| 1. Divide | `9 / 2` | 4 | `9 / 2` | 4.5 |
| 2. Precedence | `9 % 4 * 2` | 2 | `9 Mod 4 * 2` | 1 |
| 3. Convert 3.5 | `(int)3.5` | 3 | `CInt(3.5)` | 4 |
| 4. Convert 4.5 | `(int)4.5` | 4 | `CInt(4.5)` | 4 |
| 5. Rounds of the loop | `for (int i = 1; i < 5; i++)` | 4 | `For i = 1 To 5` | 5 |

Hide the two result columns until the end.

**Expected output:** a filled table, and one sentence of explanation for rows 1, 2, 3 and 5. Row 4 is a trap: the answers agree, but for different reasons. C# cuts off the fraction; VB.NET rounds the half to the even neighbour.

## Exit ticket
**Session 1**
1. Which type would you use for a fee, and why? *(`decimal`; it is exact in base 10)*
2. Correct this line so that `s` changes: `s.Trim();` *(`s = s.Trim();`)*

**Session 2**
1. `object o = 5;` Why does `(long)o` fail? *(the box holds an `int`; unboxing needs the exact type)*
2. Write the VB.NET expression for integer division of 9 by 2. *(`9 \ 2`)*

**Session 3**
1. Declare a VB.NET array of exactly 10 integers. *(`Dim a(9) As Integer`)*
2. Which must be assigned before the call: a `ref` or an `out` variable? *(`ref`)*

**Session 4**
1. When does `finally` run? *(with or without an exception)*
2. Two `Student` objects exist. How many copies of `marks`, and how many of `Count`? *(two; one)*

## Common sticking points
- **"`double` loses money when you add."** It does not, in practice: the error is far smaller than one paisa. Show the real cause: `(int)(0.29 * 100)` gives 28.
- **Reference type against by reference.** Give a student a paper with a room number. A *copy* of the paper still leads to the same room, so the furniture can be moved. Writing a new number on the copy does not change your paper. With `ref`, the student writes on *your* paper.
- **Boxing.** It is a photocopy in an envelope. Changing the original does not change the photocopy.
- **`Dim a(3)`.** Read it aloud as "a, up to index 3".
- **Where is `throws`?** Java students look for it. There is none, so nobody reminds them to catch.
- **Property or field?** Put a breakpoint in `set` and run `s1.Marks = 85`. The debugger stops there, so code does run.

## Assignment idea
**Shop bill** (one week, individual). Write a C# console program with a class `Bill`. It keeps the total in a private field, offers a read-only property `Total`, and has a method `AddItem(decimal price, int qty)` that throws an `ArgumentException` for a price or quantity that is not above 0. A static property counts the bills. `Main` reads quantities with `int.TryParse`, builds the printed bill with a `StringBuilder`, and adds 13% VAT. Print money with `ToString("F2")`, which shows two decimal places. Then rewrite only the class `Bill` in VB.NET.

Test values: 3 items at Rs. 45.50 and 2 items at Rs. 120.25 → total 377.00, VAT 49.01, to pay 426.01. A quantity of "two" must give a message, not a crash.

| Criterion | Marks |
|---|---|
| Correct amounts for the test values, using `decimal` | 3 |
| Private total, read-only property, checks in `AddItem` | 3 |
| Wrong input handled with `TryParse` and a clear message | 2 |
| `StringBuilder` and the static counter used correctly | 1 |
| VB.NET class compiles with `Option Strict On` | 1 |
