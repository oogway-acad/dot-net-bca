# Unit 4: Essentials of Object-Oriented Programming — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 4.1 Classes, constructors and memory | 60 min | Medium | a variable is not the object | `Book` with chained constructors |
| 4.2 Identity, state, behaviour | 60 min | Hard | `==` vs `Equals`; forgetting `GetHashCode` | Explain the three comparisons |
| 4.3 Encapsulation | 60 min | Medium | public `get`/`set` for everything | `WaterTank` that guards its rules |
| 4.4a Inheritance, override and new | 60 min | Hard | same name taken as override | Trace `override` vs `new` |
| 4.4b Abstract classes and interfaces | 60 min | Hard | why an interface with no code? | Two new payments, no edits |
| 4.4c Overloading, is and as | 60 min | Medium | overloads chosen at run time | Overloading vs overriding |

**Needs from before:** OOP in C++ or Java; Unit 1 (value and reference types, heap); Unit 2 (properties, access, static members); Unit 3 (console projects). **Sets up:** Unit 5 (`Form1 : Form`, overriding `OnPaint`), Unit 6 (`SqlConnection` implements `IDbConnection`), Unit 7 (pages derive from `Page`).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.1 Classes, constructors and memory

*60 min · Session 1 · Medium*

::: keyidea
A class is the plan; `new` builds an object on the heap, a constructor makes it valid, and the variable holds only a reference to it.
:::

**Open with.** Names in one array, semesters in a second, attendance in a third. Sort one and Asha gets Bikash's attendance. A class keeps one student's data together, with its code. Students know OOP: spend the time on what C# does differently.

**Board example.** Build Listing 4.1 live: `Student(name, semester)` and `Student(name) : this(name, 1)`. Students predict the first three lines: `Created Asha`, `Created Bikash`, `New admission`. `s3 = s1` creates nothing; two `MarkPresent()` calls give Asha `present 2`. Draw Figure 4.2 one line at a time: `s1` and `s3` point to one object.

**Ask the class.**

1. "`Student a = new Student("Asha", 1) { Semester = 3 }; Student b = a; b.Semester = 5;` What is `a.Semester`?" → **5**. 3 means they think `b = a` makes a second object; 1 means the constructor has the last word.
2. "Which runs first, the constructor or the object initialiser?" → **the constructor**.
3. "`Student` has two constructors. Does `new Student()` compile?" → **no**: the default constructor is added only when you write none.

::: misconception
"I changed `b`, why did `a` change?" Use a key and a room: copying a reference copies the key, not the room. In C#, `Student s;` makes no object, unlike C++.
:::

**Check before moving on.** "`Student t = s;` How many objects are created?" (none; the reference is copied)

**Assign.**

- **Easy:** Practice Q1, Q2.
- **Core:** "Your turn" `Book`: private `title`, property `Copies`, two chained constructors, `Describe()`. Predict, then print `new Book("DBMS", 2) { Copies = 5 }`. *Rubric: chaining with `: this` (2), correct prediction `DBMS: 5 copies` with reason (2), compiles and runs (1).*
- **Stretch:** 4.1 Check yourself question 3: after `s1 = null;`, can Asha's object be freed? Answer with Figure 4.2.

**Use.** Notes 4.1, Figure 4.2, members table · Exam: Q1, Q2, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.2 Identity, state, behaviour

*60 min · Session 2 · Hard*

::: keyidea
Identity is *which* object, state is *what* it holds, behaviour is what it *does*. For a class, `==` and `Equals` mean identity until you give them another meaning.
:::

**Open with.** Two Rs. 100 notes: same tea, different serial numbers. "Are they the same?" has two meanings. Then Figure 4.3: `Issue()` moves a book copy from Available to Issued, and refuses if already issued; it stays the same copy.

**Board example.** Listing 4.2 with the output covered; students write True/False per line. `PlainBook`: `== False, Equals False`. `Book` (overrides `Equals` on ISBN): `== False, Equals True`. Set sizes `2 and 1`. Strings: `== True`, one object `False`. Then Listing 4.3: struct copy leaves `a.X = 1`; class copy gives `c.X = 9`.

**Ask the class.**

1. "`Book x = new Book("7"), y = new Book("7");` `x == y` and `x.Equals(y)`?" → **False, True**. True/True means they think overriding `Equals` changes `==`.
2. "Which method must you override with `Equals`?" → **`GetHashCode`**.
3. "`PointS b = a; b.X = 9;` Does `a.X` change?" → **no; a struct is copied**.

::: misconception
"Two objects with the same data are `==`." It works for `int` and `string`, not for your class. For `GetHashCode`, picture a library with shelves numbered by hash code: if two equal books get different shelf numbers, nobody ever compares them.
:::

**Check before moving on.** "`b1.Equals(b2)` is true. If `b1` is lent, is `b2` lent?" (no: equal state, different identity)

**Assign.**

- **Easy:** Practice Q3, Q7.
- **Core:** Practice Q12: `==`, `Equals` and `ReferenceEquals` for a class, and why `GetHashCode` goes with `Equals`. *Rubric: identity and state (1), three comparisons (2), hash rule and reason (1), example (1).*
- **Stretch:** 4.2 Check yourself question 3: struct or class for a map position and a bank account, with reasons.

**Use.** Notes 4.2, Figure 4.3, struct vs class table · Exam: Q3, Q7, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.3 Encapsulation

*60 min · Session 3 · Medium*

::: keyidea
Keep data private and offer operations that check their input; then an object, once valid, stays valid.
:::

**Open with.** A cooperative's `public decimal balance;`. One screen checks before a withdrawal, one written in a hurry does not. Month end: Rs. −4,000, and the bug could be in any of 200 places.

**Board example.** Figure 4.4, then Listing 4.4. `BankAccount("S-101", " Sunita ")`, deposit 2000, withdraw 1700 → `True`, withdraw 500 → `False` (only 300 left), owner trimmed, `acc.Owner = ""` → `Owner name is required`. Type the three forbidden lines and read the errors: `acc.balance` CS0122, `acc.Balance =` CS0200, `acc.Deposits =` CS0272.

**Ask the class.**

1. "Which is narrower, `protected internal` or `private protected`?" → **`private protected`**. Read them aloud as "protected *or* internal" and "protected *and* internal".
2. "Who can set `{ get; private set; }`?" → **only the class itself**.
3. "Why does the constructor write `Owner = owner;`, not `this.owner = owner;`?" → **so a new account passes the same check**; otherwise a blank owner gets in.

::: misconception
"Private fields with public `get` and `set` for everything is encapsulation." A `set` that accepts anything is as open as a public field. Offer operations with rules (`Deposit`, `Withdraw`).
:::

**Check before moving on.** "Name the six access modifiers." (`public`, `protected internal`, `internal`, `protected`, `private protected`, `private`)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** "Your turn" `WaterTank(1000)`: fill 600, 500, 400; print results, litres and `IsFull` (`True`, `False`, `True`, `1000 litres, full: True`). *Rubric: get-only `Capacity` and private-set `Litres` (2), constructor refuses ≤ 0 (1), `Fill` guard (1), correct output (1).*
- **Stretch:** Practice Q8 (`Product` with validated, get-only and computed properties).

**Use.** Notes 4.3, Figure 4.4, access table, kinds of property table · Exam: Q4, Q8, Q15.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.4a Inheritance, override and new

*60 min · Session 4 · Hard*

::: keyidea
Overriding needs consent on both sides: `virtual` in the base, `override` in the derived class. Without it, a same-name method only **hides**, and the variable's type decides.
:::

**Open with.** Wallet and card payments share code; cash shares none. Inheritance shares code. Test it with "is a": a student *is a* person, but *has* an address.

**Board example.** Run Listing 4.5: `Person p = new Intern(...)` prints constructors 1, 2, 3, then `Asha, roll 21, at Koshi Software`. Remove `: base(name)` and read the error. Then Listing 4.6: through `SmartPhone`, `Plays a song / Smart phone`; through `Phone`, `Plays a song / Basic phone`. Trace each call on Figure 4.5.

**Ask the class.**

1. "`A x = new B();` `F` is virtual and overridden, `G` hidden with `new`. `x.F() + x.G()`?" → **`Ba`**. `Bb` is the Java habit (everything follows the object); `Ab` swaps the roles of `override` and `new`.
2. "Whose constructor body runs first?" → **the base class's**.
3. "Which keywords are needed for overriding?" → **`virtual` (or `abstract`) in the base, `override` in the derived class**.

::: misconception
"Same name means override." In C#, without `virtual`/`override` the method is hidden; read warnings CS0108 and CS0114. `new` has two roles: `new Phone()` creates, `public new string Kind()` hides. Only the position differs.
:::

**Check before moving on.** "`Phone p = new SmartPhone();` What does `p.Kind()` return?" ("Basic phone"; make it `virtual` and `override` to get "Smart phone")

**Assign.**

- **Easy:** Practice Q5, Q6 (pairs mark each other's reason).
- **Core:** Practice Q13: inheritance with `base`, constructor order, overriding and `sealed`, with a program. *Rubric (10): definition (2), `base` (2), order (1), `virtual`/`override` vs `new` (2), `sealed` (1), program and output (2).*
- **Stretch:** Try to derive from `sealed class Intern`; then seal only `Describe` with `sealed override` in `Student` and report what still compiles.

**Use.** Notes 4.4, Figure 4.5 · Interactive: Which method runs? virtual, override and new · Exam: Q5, Q6, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.4b Abstract classes and interfaces

*60 min · Session 5 · Hard*

::: keyidea
Write code against an interface and let each object bring its own behaviour. An abstract class shares code among close relatives; an interface is a promise any class can make.
:::

**Open with.** "Why have an interface with no code?" Leave the question open until a new class is added and `Checkout` stays unchanged.

**Board example.** Draw Figure 4.6 first, then read Listing 4.8 from `Checkout` upwards. `OnlinePayment` writes `Pay` once and leaves `Charge` abstract. Output for 1500: `Cash: Rs. 1500`, `Wallet: Rs. 1510`, `Wallet refund: Rs. 100`, `Card: Rs. 1530` (1500 × 2 / 100 = 30). Briefly show Listing 4.7: explicit `IEmail.Send()` and `ISms.Send()`.

**Ask the class.**

1. "How many interfaces can one class implement?" → **many** (one base class).
2. "In `Checkout`, who decides which `Pay` runs?" → **the CLR, from the object**. "The compiler" means overloading and overriding are mixed up.
3. "Why use `payment is IRefundable r`?" → **refunding is an optional ability**; only the wallet has it.

::: misconception
"Why not just use `if` on the type?" Ask how many places change for a fifth payment: every `if` chain, against one new class.
:::

**In-class activity (18 min, pairs, "Two new payments, no edits").** Without touching `Checkout` or existing classes, add `ChequePayment` (no charge, no refund) and `TransferPayment` (1% extra, refundable). Expected extra lines: `Cheque: Rs. 1500`, `Transfer: Rs. 1515`, `Transfer refund: Rs. 100`. Ask why `ChequePayment` does not inherit from `OnlinePayment` (*no charge, no shared code: it implements `IPayment` directly*).

**Check before moving on.** "`Printer` and `Student` must both export to a file: abstract class or interface?" (interface: they share an ability, not code)

**Assign.**

- **Easy:** "Your turn" `IFare`: `Bus` Rs. 4/km, `Taxi` Rs. 50 + 40/km; for 10 km: 40, 450, total 490.
- **Core:** Practice Q14 (polymorphism, compile time and run time, program through an interface). *Rubric (10): definition (1), overloading (2), run-time rules (2), program and output (4), advantage (1).*
- **Stretch:** Teacher guide *Hostel billing* (`IBillable`, abstract `Resident`, `HashSet`; totals 9500, 7000, 16500).

**Use.** Notes 4.4, Figure 4.6 · Interactive: One checkout, many payments · Exam: Q10, Q14, Q15.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.4c Overloading, is and as

*60 min · Session 6 · Medium*

::: keyidea
Overloads are chosen by the compiler from argument types; overrides are chosen at run time from the object. `as` gives `null` on failure, a cast throws, `is T x` tests and converts in one step.
:::

**Open with.** "You have used overloading since Unit 1": `Console.WriteLine` has separate versions for text, `int`, `decimal`. Cover the last column of the overloading/overriding table and let students fill it.

**Board example.** Run Listing 4.9. `Show(5)` → `int version`; `Show(boxed)` → `object version`, though the box holds an `int`. `boxed as string` → `null`, so `True`; `boxed is int k` → 6. `Kind`: `negative number, number 8, text of 3 letters`, then `nothing, some Double`. Swap the two `int` cases and read the compiler error.

**Ask the class.**

1. "`Show(object)` and `Show(string)`; `object x = "tea"; Show(x); Show("tea");` Output?" → **`object string`**. `string string` means they think overloads follow the object at run time.
2. "`o as string` when `o` holds an `int`?" → **`null`**.
3. "May two overloads differ only in return type?" → **no**: the arguments would not tell the compiler which to use.

::: misconception
"The object decides every call." Only virtual and interface calls follow the object. Overloads are fixed before the program runs, from the variable's type. Use `is` for optional abilities, not a long `switch` on types.
:::

**Check before moving on.** "Who chooses an overload, and when?" (the compiler, at compile time)

**Assign.**

- **Easy:** Match the VB.NET keywords in Listing 4.10 with Listing 4.8 (`MustInherit`, `MustOverride`, `Overrides`, `Implements`).
- **Core:** Practice Q9 (overloading vs overriding with examples). *Rubric: definitions (1), three differences (2), example of each (2).*
- **Stretch:** Practice Q15 in groups of four, one part each (a-d), then join the parts.

**Use.** Notes 4.4, overloading table, `is`/`as` table, abstract class vs interface table · Exam: Q9, Q10, Q15.
