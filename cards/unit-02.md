# Unit 2: Language Basics — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 2.1 Variables, types, conversion | 30 min | Medium | `double` for money; cast vs round | Choose types for a bill and justify |
| 2.2 String and StringBuilder | 30 min | Medium | "`ToUpper` changes the string" | Practice Q7: compare with code |
| 2.3 Boxing and unboxing | 15 min | Medium | "the box is linked to the variable" | Draw the memory for a boxing listing |
| 2.4–2.5 Operators and control statements | 40 min | Medium | `/` differs by language; `To` includes the end | Practice Q10: `Half(7)` in two languages |
| 2.6 Arrays and strings | 25 min | Medium | `Dim a(3)` has four elements | Practice Q8: palindrome function |
| 2.7 Procedures and functions | 30 min | Hard | reference type vs passing by reference | Practice Q11: value, `ref`, `out` |
| 2.8 Exception handling | 30 min | Medium | "empty `catch` makes it safe" | Practice Q9 with a traced listing |
| 2.9 Encapsulation, static members | 40 min | Medium | empty `get`/`set` called encapsulation | Shop bill class with VAT |

**Needs from before:** Unit 1 (CTS value and reference types, `Main`); loops, functions and classes from C, C++ or Java. **Sets up:** Unit 3 (console programs with control statements, arrays, methods); Unit 4 builds on 2.9; Units 5–6 use `TryParse`, `try` and `finally`.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.1 Variables, types, conversion

*30 min · Session 1 · Medium*

::: keyidea
Use `int` to count, `double` to measure and `decimal` for money. Make every narrowing conversion visible: a cast in C#, `Option Strict On` with `CInt` in VB.NET.
:::

**Open with.** Hari's four surprises: `0.1 + 0.2` is not `0.3`; `7 / 2` gives two answers; an array of `3` has four elements in VB.NET; typing "abc" stops the program. Students guess reasons; do not answer yet (Figure 2.1).

**Board example.** Run Listing 2.1; students predict each line first: `False`, `True`, `136.50`, `66`, `67`. Explain: `double` is base 2, so 0.1 is not exact; `0.29 * 100` is slightly below 29 and `(int)` gives 28. `decimal` is base 10: `(int)(0.29m * 100)` gives 29. The cast truncates; `Convert.ToInt32` and `CInt` round, a half to the even neighbour (2.5 → 2, 3.5 → 4).

**Ask the class.**

1. "`(int)9.99` in C# and `CInt(9.99)` in VB.NET?" → **9 and 10: the cast cuts, `CInt` rounds**. "10 and 10" means they think every conversion rounds.
2. "Type for a fee, a number of students, a measured distance?" → **`decimal`, `int`, `double`**.
3. "After `var n = 5;`, does `n = "five";` compile?" → **No**. "Yes" means they think `var` works like Python.

::: misconception
"`double` loses money every time you add." In practice the error is far smaller than one paisa. The real cause is cutting or comparing: show `(int)(0.29 * 100)` giving 28.
:::

**Check before moving on.** "Which type for a fee, and why?" (`decimal`; it is exact in base 10)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** List the fields of a shop bill (item name, price, quantity, VAT rate, total). Give a C# and VB.NET declaration for each, with a one-line reason for the type. *Rubric: right type (1 each), both syntaxes (1 each), money as `decimal` justified (2).*
- **Stretch:** Practice Q13 part (a): explain the lost paisa and correct it.

**Use.** Notes 2.1, Listing 2.1, types table · Exam: Q1, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.2 String and StringBuilder

*30 min · Session 1 · Medium*

::: keyidea
A **string** is immutable: a method that seems to change it returns a *new* string, so keep the result. When a loop builds text, use **StringBuilder** (`System.Text`), which edits in place.
:::

**Open with.** "You call `city.ToUpper()`, print `city`, and it is still small letters. Is `ToUpper` broken?"

**Board example.** Run Listing 2.2: `pokhara`, `POKHARA`, `True`, `Roll 22, Ram`, `12`. Then Figure 2.2: adding one character 1,000 times with `+=` writes 1 + 2 + … + 1000 = 500500 characters; a `StringBuilder` writes about 1,000 plus one final copy. Let the class do the sum, then check on the interactive page. Note: `==` on C# strings compares text, unlike Java.

**Ask the class.**

1. ConcepTest 1: "`s = "Nepal"; s.Replace("N","T"); s.ToUpper();` What prints?" → **`Nepal`**. `Tepal` means they think only some methods change the object; `TEPAL` means all do; `NEPAL` means only the last call counts.
2. "Joining two names, or a 20,000-line report: which needs `StringBuilder`?" → **the report**. Picking both means they missed the misconception below.
3. "C# joins with `+`. What does VB.NET prefer?" → **`&`**.

::: misconception
"`StringBuilder` is always faster, so never use `+`." For two or three joins, `+` is clearer and just as good. The cost shows only when a loop copies the growing text again and again.
:::

**Check before moving on.** "Correct this so `s` changes: `s.Trim();`" (`s = s.Trim();`)

**Assign.**

- **Easy:** Count the characters written when `ABCDE` is built one letter at a time with `+=`. (1 + 2 + 3 + 4 + 5 = 15)
- **Core:** Practice Q7: compare `String` and `StringBuilder` with code, and say when to use each. *Rubric: immutability explained (1), code for both (2), loop cost shown (1), when to use each (1).*
- **Stretch:** Practice Q13 part (c): the slow 30,000-line report.

**Use.** Notes 2.2, Listing 2.2, Figure 2.2 · Interactive: String and StringBuilder in memory · Exam: Q7, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.3 Boxing and unboxing

*15 min · Session 2 · Medium*

::: keyidea
**Boxing** copies a value into a new object on the heap. **Unboxing** copies it back out, and only to the **exact** type that is in the box.
:::

**Open with.** "An `object` variable holds a *reference*; an `int` is plain data. What does the reference point to?" Boxing is a photocopy in an envelope: changing the original does not change the photocopy.

**Board example.** Draw Figure 2.3 one line of Listing 2.3 at a time; students say what each copy holds. `object box = marks;` (copy in) → `marks = 80;` (box still 75) → `(int)box` (copy out) → `back + 5` is 80 → `(long)box` throws `InvalidCastException`. The fix: unbox first, then widen, `(long)(int)box`. Replay on the interactive page.

**Ask the class.**

1. "Which box or unbox: `object o = 3.5;` · `object s = "Ram";` · `double d = (double)o;`?" → **first boxes, second does neither (string is a reference type), third unboxes**. Saying the second boxes shows they think everything put in `object` is boxed.
2. "`object o = 5;` Why does `(long)o` fail?" → **the box holds an `int`; unboxing needs the exact type**.
3. "VB.NET: `DirectCast(box, Long)` or `CLng(box)`, which succeeds?" → **`CLng`: it unboxes and converts**.

::: misconception
"The box and the variable are linked." Boxing *copies*, so they are independent. Ask for the output of `Console.WriteLine(box)` after `marks = 80;` before running it.
:::

**Check before moving on.** "Two reasons `List<int>` beats `ArrayList` for a million marks." (no boxing, so no million heap objects; the compiler stops you adding text)

**Assign.**

- **Easy:** Practice Q2.
- **Core:** Draw the stack and heap for `int a = 10; object o = a; a = 20; int b = (int)o + 1;` and give the final values. (`o` holds 10, `a` is 20, `b` is 11) *Rubric: two copies drawn (2), values correct (2), boxing and unboxing labelled (1).*
- **Stretch:** Practice Q13 part (d): the `ArrayList` of quantities.

**Use.** Notes 2.3, Listing 2.3, Figure 2.3 · Interactive: Boxing and unboxing in memory · Exam: Q2, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.4–2.5 Operators and control statements

*40 min · Session 2 · Medium (merged: known syntax; teach only the differences)*

::: keyidea
C# chooses the kind of division by the operand **types**; VB.NET by the **operator** (`/` or `\`). C# forbids `case` fall-through, and the end value of a VB.NET `For … To` is **included**.
:::

**Open with.** "Hari writes `7 / 2` in both languages and gets two answers. Why?" Show only the operator rows that differ.

**Board example.** Listing 2.4: C# `7 / 2` → 3, `7 / 2.0` → 3.5, `max + 1` wraps silently; VB.NET `7 / 2` → 3.5, `7 \ 2` → 3, `max + 1` → `OverflowException`. Short-circuit: `n != 0 && 10 / n > 1` is safe. Then Listing 2.5: C# `switch (m / 10)` with stacked cases against VB.NET `Case Is >= 80`, `Case 60 To 79`. Figure 2.4 picks a loop.

**Ask the class.**

1. ConcepTest 2: "`double avg = 5 / 2;` prints?" → **`2`**. `2.5` means they think the left-hand type decides; `3` means integer division rounds.
2. "VB.NET `If n <> 0 And 10 \ n > 1` fails for `n = 0`. Why?" → **`And` evaluates both sides; use `AndAlso`**.
3. "Rounds of `For i = 0 To 10` and `for (int i = 0; i < 10; i++)`?" → **11; 10**.

::: misconception
"`if (x = 5)` compiles and is always true, as in C." In C# it is a compile error: `if` needs a `bool`. In VB.NET `If x = 5 Then` is a correct comparison.
:::

**In-class activity (12 min, pairs).** "Same line, two languages": one student is C#, one is VB.NET; predict alone, compare, then run. `9 / 2` (4; 4.5) · `9 % 4 * 2` (2; 1) · `(int)3.5` / `CInt(3.5)` (3; 4) · `(int)4.5` / `CInt(4.5)` (4; 4, a trap: same answer, different reasons) · loop rounds `i < 5` / `To 5` (4; 5).

**Check before moving on.** "VB.NET integer division of 9 by 2?" (`9 \ 2`)

**Assign.**

- **Easy:** Practice Q3.
- **Core:** Practice Q10: `Half(7)` in C# and rewritten in VB.NET. *Rubric (5): C# gives 3 with reason (1), division fixed in MSIL (1), one CTS type (1), VB.NET 3.5 with `Option Strict` On/Off (1), fix with `\` (1).*
- **Stretch:** Rewrite Listing 2.5 with a `for` loop that sets absent marks to 0.

**Use.** Notes 2.4 and 2.5, Listings 2.4 and 2.5, Figure 2.4 · Exam: Q3, Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.6 Arrays and strings

*25 min · Session 3 · Medium*

::: keyidea
`new int[3]` means **three elements**; `Dim a(3)` means **last index 3**, so four elements. An array is a reference type that knows its `Length`, and the CLR checks every index.
:::

**Open with.** Hari stores three prices with `Dim a(3) As Integer`, and his program prints a fourth price, 0. Where does it come from? Read it aloud as "a, up to index 3".

**Board example.** The arrays table: three elements, with values, `Array.Resize` / `ReDim Preserve` (both make a new array and copy), rectangular `int[2, 3]` / `Dim t(1, 2)`, jagged `int[2][]`. Run Listing 2.6: C# prints `3 6`, `Hari Ram Sita`, `iraH`; VB.NET prints `4 6`. Show `Split`, `Sort`, `Join`, and reversing via `ToCharArray`.

**Ask the class.**

1. "Declare a VB.NET array of exactly 10 integers." → **`Dim a(9) As Integer`**. `Dim a(10)` means they carried the C# meaning over.
2. "`int[] b = a; b[0] = 99;` What is `a[0]`?" → **99: same array**. For a copy use `(int[])a.Clone()`.
3. "Chess board, or marks of students with different numbers of tests?" → **rectangular; jagged**.

::: misconception
"`int[] b = a;` makes a second array." Draw two arrows from `a` and `b` to one row of boxes. Assignment copies the reference, not the elements.
:::

**Check before moving on.** "`"Kathmandu".IndexOf("man")`?" (`4`; `-1` if not found)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** Practice Q8: a C# function that tests whether a word is a palindrome, using `ToCharArray` and `Array.Reverse`. *Rubric (5): function with `bool` result (2), correct reversal and comparison (2), tested on `level` and one non-palindrome (1).*
- **Stretch:** Write a jagged array of three students' test marks with different lengths and print each student's average.

**Use.** Notes 2.6, Listing 2.6, arrays and string-member tables · Exam: Q5, Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.7 Procedures and functions

*30 min · Session 3 · Hard*

::: keyidea
By value passes a **copy**; `ref`/`ByRef` passes the **caller's variable**; `out` is a variable the method **must** fill. An array passed by value still lets the method change its elements.
:::

**Open with.** "You pass `marks` to a method that adds 5, but `marks` stays 60. In C you would pass a pointer. And here?" Sub returns nothing; Function returns a value; C# calls both methods.

**Board example.** Live Listing 2.7; students predict each line: `AddCopy` → `60`, `AddReal(ref marks)` → `65`, `Divide(17, 5, out q, out r)` → `3 2`, `Total(60, 70, 80)` → `210`. Draw Figure 2.5. Mention `int.TryParse("abc", out int n)` returns `false` and does not crash.

**Ask the class.**

1. ConcepTest 3: "`Change(int[] a) { a[0] = 9; a = new int[]{5,5}; }`, then `m[0]`?" → **9**. `1` means they think the array is copied; `5` means "passed by reference"; `0` means the new array clears the old.
2. "Which must be assigned before the call: `ref` or `out`?" → **`ref`**.
3. "`ref`, `out` or return value: swapping two numbers; area of a circle; highest and lowest mark?" → **`ref`; return value; `out`**.

::: misconception
"An array is a reference type, so it is passed by reference." Use the room-number paper: a copy of the paper still leads to the same room, so furniture can move; writing a new number on the copy does not change yours. With `ref`, the method writes on *your* paper.
:::

**Check before moving on.** "After `void Clear(int[] a) { a[0] = 0; }` and `Clear(marks)`, is `marks[0]` changed?" (yes: both references lead to one array)

**Assign.**

- **Easy:** Practice Q4, Q6.
- **Core:** Practice Q11: procedures and functions; by value, `ref` and `out` with one C# program and the VB.NET equivalents. *Rubric (10): definitions (2), program runs (3), output explained for each way (3), VB.NET keywords (2).*
- **Stretch:** Write `MinMax(int[] list, out int min, out int max)` and call it with three marks; then the VB.NET version with `ByRef`.

**Use.** Notes 2.7, Listing 2.7, Figure 2.5, passing table · Exam: Q4, Q6, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.8 Exception handling

*30 min · Session 4 · Medium*

::: keyidea
Put risky code in `try`, catch **specific** exceptions first, clean up in `finally` (it runs with or without an error), and never hide an error with an empty `catch`.
:::

**Open with.** "A shopkeeper types "abc" as a quantity and the program closes, losing the bill. How can it survive?"

**Board example.** Figure 2.6, the hierarchy from `Exception`. Trace Listing 2.8 for `"8"`, `"0"`, `"abc"`: `12 / Checked 8`, `Attempted to divide by zero. / Checked 0`, `Not a number / Checked abc`. Point out: VB.NET needs `\` here, since `/` by zero gives infinity, not an exception. Rules: specific `catch` first (else a C# compile error); no match → the caller is searched; no checked exceptions, so no `throws` and no reminder.

**Ask the class.**

1. ConcepTest 4: "`A`, then `int.Parse("x")`, `B`; `catch (FormatException)` writes `C`; `finally` writes `D`?" → **`A C D`**. `A C` means `finally` is skipped after a catch; `A B C D` means control returns to `try`; `C D` means the error cancels what `try` did.
2. "A query fails after a connection is opened. Where does the closing code go?" → **`finally`**.
3. "What goes wrong if the only handler is `catch (Exception) { }` in a fee program?" → **the error is hidden and the program continues with wrong data**.

::: misconception
"An empty `catch { }` makes the program safe." It only hides the error. For input that is often wrong, prevent the exception with `int.TryParse` instead of catching it.
:::

**Check before moving on.** "When does `finally` run?" (with or without an exception)

**Assign.**

- **Easy:** Practice Q13 part (b): the crash on "two".
- **Core:** Practice Q9: `try`, `catch`, `finally` and `throw`, with a traced program. *Rubric (5): role of each keyword (2), program with two specific catches (2), traced output (1).*
- **Stretch:** Rewrite Listing 2.8 so that `"abc"` is handled with `int.TryParse` and no `FormatException` is thrown; keep the `finally` line.

**Use.** Notes 2.8, Listing 2.8, Figure 2.6 · Lab: Error handling · Exam: Q9, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.9 Encapsulation, static members

*40 min · Session 4 · Medium*

::: keyidea
Keep fields **private** behind properties that **check** values. A **static** (`Shared`) member belongs to the class: one copy, used through the class name.
:::

**Open with.** "If every part of a program can write `student.marks = 500`, sooner or later one will. How can an object protect its data?"

**Board example.** Build Listing 2.9 in three steps: public field (`s2.Marks = 500` works); private field with a `Marks` property whose `set` throws `ArgumentException` (500 is refused); static `Count` with `private set`. Output: `Marks must be 0 to 100`, `85 0`, `2`. Put a breakpoint in `set`: the debugger stops at `s1.Marks = 85`, so code does run.

**Ask the class.**

1. "Two `Student` objects: how many `marks`, how many `Count`?" → **two; one**.
2. "Static or instance: a student's name; the college name; `Square(int n)`?" → **instance; static; static**.
3. "`public decimal Balance;` in `BankAccount`. What can go wrong?" → **any code can set it negative; use a private field and a checked property or method**.

::: misconception
"Private fields with an empty `get`/`set` is encapsulation." If `set` accepts anything, outside code still controls the data. The class must check, or offer no `set`.
:::

**Check before moving on.** "Why can a static method not use `marks` directly?" (it has no current object)

**Assign.**

- **Easy:** Practice Q13 part (e): the negative bill total.
- **Core:** *Shop bill.* Class `Bill`: private total, read-only `Total`, `AddItem(decimal price, int qty)` throwing `ArgumentException` for values not above 0, static bill count; `Main` uses `int.TryParse`, a `StringBuilder` and 13% VAT, printed with `ToString("F2")`. Test: 3 × 45.50 and 2 × 120.25 → 377.00, VAT 49.01, pay 426.01. Then the class in VB.NET. *Rubric (10): amounts with `decimal` (3), private total and checks (3), `TryParse` message (2), `StringBuilder` and counter (1), VB.NET with `Option Strict On` (1).*
- **Stretch:** Practice Q12: class `Account`.

**Use.** Notes 2.9, Listing 2.9, access-modifier table · Exam: Q12, Q13.
