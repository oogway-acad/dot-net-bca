# Unit 4: Essentials of Object-Oriented Programming — Teacher Guide

## At a glance
**Hours:** 6 (six 60-minute sessions). All sessions need a projector with Visual Studio. Sessions 3, 5 and 6 work best in the lab.

**Learning objectives**
1. Write a class with fields, properties, methods and chained constructors, and draw its objects in memory.
2. Distinguish identity, state and behaviour; predict `==`, `Equals` and `ReferenceEquals`.
3. Choose between a class and a struct.
4. Protect data with access modifiers and properties.
5. Build a hierarchy with `base`, `virtual`, `override`, `new`, `abstract` and `sealed`.
6. Compare abstract class with interface, and overloading with overriding.
7. Design a program with run-time polymorphism through an interface.

**Hardest ideas**
- **A variable is not the object.** Two variables may share one object (4.1, Figure 4.2).
- **Same name does not mean override.** Java habits are strong here (4.4, Figure 4.5).
- **An interface has no code, so why have it?** Students see the point only when a new class is added and `Checkout` stays unchanged (4.4, Figure 4.6).

The students know OOP from C++ or Java. Do not teach it again from zero; spend the time on what C# does differently.

## Session plan

### Session 1 (60 min): Classes, constructors and memory (4.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 3 questions in "Before you start" | Before you start |
| 5-10 | The canteen problem: what must change when a new way to pay arrives? | The big picture, Figure 4.1 |
| 10-25 | Mini-lecture: members table, `this`, chaining, object initialiser. Build Listing 4.1 live; students predict the first three output lines | 4.1 |
| 25-37 | Board work: draw Figure 4.2 one line of `Main` at a time, students calling out each arrow | 4.1, Figure 4.2 |
| 37-45 | ConcepTest 1: vote, pair discussion, re-vote | 4.1 |
| 45-55 | Pairs start "Your turn" (`Book`); finish at home | 4.1 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min): Identity, state, behaviour; struct (4.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.1 "Check yourself" Q1-Q3 | 4.1 |
| 5-13 | Two Rs. 100 notes: "Are they the same?" Then the three aspects, using the library book | 4.2, Figure 4.3 |
| 13-28 | Listing 4.2: cover the output; students write True or False for each line, then run it | 4.2 |
| 28-36 | ConcepTest 2: vote, pair discussion, re-vote | 4.2 misconception |
| 36-48 | Listing 4.3, then the struct and class table. Cover the `class` column and let students fill it | 4.2 |
| 48-55 | 4.2 "Check yourself" Q3, in pairs, with reasons | 4.2 |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min): Encapsulation (4.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.2 "Check yourself" Q1 and Q2 | 4.2 |
| 5-20 | Mini-lecture: invariant, Figure 4.4, Listing 4.4. Type the three forbidden statements and read the errors | 4.3, Figure 4.4 |
| 20-32 | Access modifiers: hide the Yes/No cells; pairs fill the rows for the two long names | 4.3, access table |
| 32-38 | Kinds of property: match each row of the table to a line in Listing 4.4 | 4.3 |
| 38-50 | "Your turn" (`WaterTank`) in the lab | 4.3 |
| 50-55 | 4.3 "Check yourself" Q1 and Q2 | 4.3 |
| 55-60 | Exit ticket, Session 3 | |

### Session 4 (60 min): Inheritance, override and new (4.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.3 "Check yourself" Q3, and "Name the six access modifiers" | 4.3 |
| 5-20 | Mini-lecture: "is a", `base`, constructor order. Run Listing 4.5; then remove `: base(name)` and read the error | 4.4, "Deriving a class" |
| 20-32 | Listing 4.6: predict, run, then trace each call on Figure 4.5; check with the interactive page "Which method runs? virtual, override and new" | 4.4, Figure 4.5 |
| 32-40 | ConcepTest 3: vote, pair discussion, re-vote | 4.4 misconception |
| 40-45 | `sealed`: try to derive from `Intern` | 4.4 |
| 45-55 | Pairs answer Practice Q6 on paper and mark each other's reason | Practice questions |
| 55-60 | Exit ticket, Session 4 | |

### Session 5 (60 min): Abstract classes, interfaces, polymorphism (4.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.4 "Check yourself" Q1 and Q2 | 4.4 |
| 5-17 | Mini-lecture: abstract class, interface, then explicit implementation with Listing 4.7 | 4.4 |
| 17-32 | Listing 4.8: draw Figure 4.6 first, then read the code from `Checkout` upwards; step through the interactive page "One checkout, many payments" | 4.4, Figure 4.6 |
| 32-50 | In-class activity: "Two new payments, no edits" | 4.4 |
| 50-55 | 4.4 "Check yourself" Q3 | 4.4 |
| 55-60 | Exit ticket, Session 5 | |

### Session 6 (60 min): Overloading, type tests and review (4.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: "What is the difference between an abstract method and an interface method?" | 4.4 |
| 5-13 | Overloading and overriding table; cover the last column | 4.4 |
| 13-21 | ConcepTest 4: vote, pair discussion, re-vote | 4.4, Listing 4.9 |
| 21-32 | `is`, `as`, casts and patterns: run Listing 4.9, then swap the two `int` cases (Check yourself Q4) | 4.4 |
| 32-37 | VB.NET box: students match keywords with Listing 4.8 | 4.4, Listing 4.10 |
| 37-55 | Groups of four: design the case study, Practice Q15, one part each, then join the parts | Practice questions |
| 55-60 | Exit ticket, Session 6 | |

If time is short, leave the VB.NET box and the `IFare` "Your turn" for homework. Keep the activity in Session 5.

## ConcepTests
The outputs of all four were checked by running the code.

**ConcepTest 1.** `Student` is the class of Listing 4.1. What is `a.Semester` at the end?

```csharp
Student a = new Student("Asha", 1) { Semester = 3 };
Student b = a;
b.Semester = 5;
```

A. 1  B. 3  C. 5  D. 0
**Answer: C.** A: the constructor has the last word. B: `b = a` makes a second object. D: the braces create a new, empty object.

**ConcepTest 2.** `Book` is the class of Listing 4.2. What do `x == y` and `x.Equals(y)` give for `Book x = new Book("7"), y = new Book("7");`?
A. True, True  B. False, True  C. False, False  D. True, False
**Answer: B.** A: overriding `Equals` also changes `==`. C: `Equals` always compares references. D: `==` compares data and `Equals` compares identity.

**ConcepTest 3.** What does this print?

```csharp
class A { public virtual string F() { return "A"; } public string G() { return "a"; } }
class B : A { public override string F() { return "B"; } public new string G() { return "b"; } }
// in Main:
A x = new B();
Console.WriteLine(x.F() + x.G());
```

A. `Bb`  B. `Aa`  C. `Ba`  D. `Ab`
**Answer: C.** A: every method follows the object, as in Java. B: every method follows the variable. D: the roles of `override` and `new` are exchanged.

**ConcepTest 4.** What does this print?

```csharp
static void Show(object o) { Console.Write("object "); }
static void Show(string s) { Console.Write("string "); }
// in Main:
object x = "tea";
Show(x);
Show("tea");
```

A. `string string`  B. `object string`  C. `object object`  D. It does not compile
**Answer: B.** A: overloads are chosen from the object at run time. C: `object` is always preferred because it fits everything. D: two possible methods are always an error.

## In-class activity
**"Two new payments, no edits"** (18 min, Session 5, pairs)

Start from Listing 4.8. The rule: `Checkout` and the existing classes may **not** change.

1. (3 min) On paper, add two classes to Figure 4.6: `ChequePayment`, with no charge and no refund, and `TransferPayment`, which costs 1% extra and can be refunded.
2. (9 min) Write both classes and add one object of each to the array.
3. (3 min) Exchange code with another pair. Check: which base class or interface was chosen, and was anything else edited?
4. (3 min) Whole class: why does `ChequePayment` not inherit from `OnlinePayment`?

**Expected output:** the four lines of Listing 4.8, and then:

```text
Cheque: Rs. 1500
Transfer: Rs. 1515
Transfer refund: Rs. 100
```

**Expected answer to step 4:** a cheque has no charge and shares no code with online payments, so it implements `IPayment` directly, like cash. `TransferPayment` inherits from `OnlinePayment` and implements `IRefundable`.

## Exit ticket
**Session 1**
1. Which runs first, the constructor or the object initialiser? *(the constructor)*
2. `Student t = s;` How many objects are created? *(none; the reference is copied)*

**Session 2**
1. Which method must you override together with `Equals`? *(`GetHashCode`)*
2. `PointS b = a; b.X = 9;` Does `a.X` change? *(no; a struct is copied)*

**Session 3**
1. Which is narrower, `protected internal` or `private protected`? *(`private protected`)*
2. Who can set `{ get; private set; }`? *(only the class itself)*

**Session 4**
1. Whose constructor body runs first? *(the base class's)*
2. Which two keywords are needed for overriding? *(`virtual` in the base class, or `abstract`; `override` in the derived class)*

**Session 5**
1. How many interfaces can one class implement? *(many)*
2. In `Checkout`, who decides which `Pay` runs? *(the CLR, from the object)*

**Session 6**
1. What does `o as string` give if `o` holds an `int`? *(`null`)*
2. Who chooses an overload, and when? *(the compiler, at compile time)*

## Common sticking points
- **"I changed `b`, why did `a` change?"** Use a key and a room. Copying a reference copies the key, not the room. A struct is different: it copies the whole room.
- **`Equals` without `GetHashCode`.** Think of a library with shelves numbered by hash code. If two equal books get different shelf numbers, nobody ever compares them.
- **`protected internal`.** Read it aloud as "protected *or* internal", and `private protected` as "protected *and* internal".
- **`new` in two roles.** `new Phone()` creates an object; `public new string Kind()` hides a method. Only the position is different.
- **"Why not just use `if` on the type?"** Ask how many places must be edited for a fifth payment: every `if` chain, against one new class.
- **`override` without `virtual`.** `Intern` overrides a method that `Student` marked only `override`. An override stays virtual until it is sealed.

## Assignment idea
**Hostel billing** (one week, individual). Write a console program with an interface `IBillable` (`int Bill()`) and an abstract class `Resident` with a validated name, a get-only room number and a room rent of Rs. 5000. `FullBoard` adds Rs. 4500 for meals. `PayPerMeal` adds Rs. 100 for each meal taken and refuses a negative count. Two residents are equal if their room numbers are equal, and the program keeps them in a `HashSet<Resident>`. Print each bill and the total, without testing types.

Test values: full board → Rs. 9500; pay per meal with 20 meals → Rs. 7000; both → total Rs. 16500. A second resident with a used room number is not added.

| Criterion | Marks |
|---|---|
| Interface, abstract class and `override` used correctly | 3 |
| Data protected: validated and get-only properties | 2 |
| `Equals` and `GetHashCode` overridden together | 2 |
| Total found by polymorphism, with no type tests | 2 |
| Correct output for the test values | 1 |
