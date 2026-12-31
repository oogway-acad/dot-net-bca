# Unit 4: Essentials of Object-Oriented Programming

## Session 1: Classes, constructors and memory (4.1)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A {{class}} is a type you define: the data its objects hold and the operations they offer. An {{object}} is one thing created from it with the operator {{new}}. A {{constructor}} runs at creation; it has the name of the class and no {{return type}}.

**2.** Finish constructor B of `Student`, which chains to constructor A with semester 1:

```csharp
public Student(string name) : {{this(name, 1)}}
{
    Console.WriteLine("New admission");
}
```

**3.** Complete the output of Listing 4.1.

| Statement in `Main` | Output |
|------------------------------------------------|------------------------------|
| `new Student("Asha", 8)` | `Created Asha` |
| `new Student("Bikash") { Semester = 3 }` | {{Created Bikash}}, then {{New admission}} |
| `Console.WriteLine(s1.Describe());` | `Asha, semester 8, present` {{2}} |
| `Console.WriteLine(s2.Describe());` | `Bikash, semester` {{3}}`, present 0` |

**4.** The {{stack}} holds the local variables of running methods; objects live on the {{heap}}. `Student s3 = s1;` creates {{no}} object. The compiler adds a default constructor only when you write {{no}} constructor at all.

**5.** `Student a = new Student("Asha", 1) { Semester = 3 }; Student b = a; b.Semester = 5;` What is `a.Semester` now, and why?

::: answer 3
5. `b = a` copies only the reference, so `a` and `b` lead to one object, and `b.Semester = 5` changes it.
:::

## Session 2: Identity, state, behaviour; struct (4.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** {{Identity}} is which object it is; {{state}} is the data it holds now; {{behaviour}} is what it can do through its methods. In C#, identity is seen through the object's {{reference}}.

**2.** For a class, `object.ReferenceEquals(a, b)` always compares {{identity}}. `a.Equals(b)` compares identity until the class {{overrides}} it. If you override `Equals`, also override {{GetHashCode}}: equal objects must have equal hash codes.

**3.** Complete the output of Listing 4.2 (`Book` overrides `Equals` on the ISBN; `PlainBook` does not).

| Line of `Main` prints | Output |
|------------------------------------------|------------------------------|
| `PlainBook: ==, Equals` | `False, False` |
| `Book: ==, Equals` | {{False, True}} |
| `b1, b3 one object` (`b3 = b1`) | {{True}} |
| `Set sizes: plain, books` | {{2}} and {{1}} |

**4.** Complete the comparison.

| Criterion | `struct` | `class` |
|------------------------------|------------------------------|------------------------------|
| Kind of type | {{Value type}} | Reference type |
| Assignment copies | All the data | {{The reference}} |
| `==` by default | {{Does not compile}} | Compares identity |

**5.** In Listing 4.3, `PointS b = a; b.X = 9;` leaves `a.X` = {{1}}. With the class, `PointC d = c; d.X = 9;` makes `c.X` = {{9}}.

**6.** Would you make a bank account a struct or a class? Give a reason.

::: answer 3
A class. An account has identity and changing state. As a struct, each assignment would make a separate copy, and a deposit to the copy would not reach the original.
:::

## Session 3: Encapsulation (4.3)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** {{Encapsulation}} is combining data with the methods that work on it in one class and {{hiding}} the data. A rule that must always be true for an object is an {{invariant}}.

**2.** In Listing 4.4, `acc.balance = 9000m;` gives error CS0122 because the field is {{private}}; `acc.Balance = 9000m;` fails because the property has no {{set}}. The constructor sets `Owner`, not `owner`, so a new account is {{checked}} too.

**3.** After `Deposit(2000m)`, `Withdraw(1700m)` returns {{True}} and `Withdraw(500m)` returns {{False}}, because only {{300}} is left.

**4.** Complete the two long names (asm. = assembly).

| Modifier | Same class | Derived, same asm. | Other, same asm. | Derived, other asm. | Other, other asm. |
|--------------------------|----------|----------|----------|----------|----------|
| `protected internal` | Yes | {{Yes}} | {{Yes}} | {{Yes}} | {{No}} |
| `private protected` | Yes | {{Yes}} | {{No}} | {{No}} | No |

`protected internal` means protected {{or}} internal; `private protected` means protected {{and}} internal.

**5.** Match the property kind.

| Code | Kind |
|------------------------------------------------|------------------------------|
| `public int Deposits { get; private set; }` | {{Private set}} |
| `public string Number { get; }` | {{Get-only}} |
| `public bool IsLow => balance < 500m;` | {{Computed}} |

**6.** Why is `Deposits { get; private set; }` better here than `Deposits { get; set; }`?

::: answer 3
The count must agree with the deposits really made. With a public `set`, any code could change it to a false number; with `private set`, only `Deposit` changes it.
:::

## Session 4: Inheritance, override and new (4.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** `class Student : Person` means a Student {{is a}} Person. A C# class has exactly {{one}} direct base class. Constructors are not {{inherited}}; a derived constructor calls one with {{: base(…)}}.

**2.** Complete the output of Listing 4.5 for `Person p = new Intern("Asha", 21, "Koshi Software");`.

| Order | Output |
|----------|------------------------------------------|
| 1 | `1. Person constructor` |
| 2 | {{2. Student constructor}} |
| 3 | {{3. Intern constructor}} |
| 4 | {{Asha, roll 21, at Koshi Software}} |

**3.** To override, the base class marks the method {{virtual}} (or abstract) and the derived class marks it {{override}}. The keyword {{new}} only hides the base method.

**4.** Complete the output of Listing 4.6 (`Ring` is virtual and overridden; `Kind` is hidden with `new`).

| Call through | `Ring()` | `Kind()` |
|------------------------|------------------------|------------------------|
| `SmartPhone s` | `Plays a song` | `Smart phone` |
| `Phone p` | {{Plays a song}} | {{Basic phone}} |

**5.** For a non-virtual method the {{compiler}} decides from the type of the {{variable}}; for a virtual method the CLR decides at run time from the type of the {{object}}. A {{sealed}} class cannot have derived classes.

**6.** Practice Q6: `Bird b = new Penguin();` prints `b.Name() + " " + b.Move()`. Write the output and the reason.

::: answer 4
`Bird swims`. `Name()` is not virtual; `new` in `Penguin` only hides it, so the compiler chooses `Bird.Name()` from the variable's type. `Move()` is virtual and overridden, so at run time the CLR runs `Penguin.Move()`.
:::

## Session 5: Abstract classes, interfaces, polymorphism (4.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** You cannot create objects from an {{abstract}} class. An abstract method has no {{body}}, and a non-abstract derived class must {{override}} it.

**2.** An {{interface}} is a named list of members without code. In C# 7.3 its members are {{public}} automatically. A class may have one base class and {{many}} interfaces, with the base class {{first}}.

**3.** In Listing 4.7, `void IEmail.Send()` is an {{explicit}} implementation; it can be called only through a reference of the {{interface}} type.

**4.** Complete the output of Listing 4.8 (`Checkout(p, 1500)` for cash, wallet, card).

| Output | Which code ran |
|------------------------------|------------------------------------------|
| `Cash: Rs. 1500` | `CashPayment.Pay` |
| {{Wallet: Rs. 1510}} | `OnlinePayment.Pay`, wallet `Charge` = 10 |
| {{Wallet refund: Rs. 100}} | `WalletPayment.Refund` |
| `Card: Rs.` {{1530}} | card `Charge` = 1500 × 2 / 100 = {{30}} |

**5.** Finish `Checkout`:

```csharp
static void Checkout(IPayment payment, int amount)
{
    payment.{{Pay(amount)}};
    if (payment is {{IRefundable r}})
        r.Refund(100);
}
```

**6.** In the activity, why does `ChequePayment` not inherit from `OnlinePayment`?

::: answer 3
A cheque has no charge and shares no code with online payments, so it implements `IPayment` directly, like cash. `Checkout` and the old classes do not change.
:::

## Session 6: Overloading, type tests and review (4.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** {{Overloading}} gives several methods the same name but different parameter lists; it is {{compile-time}} polymorphism. Overriding is {{run-time}} polymorphism.

**2.** Complete the table.

| Criterion | Overloading | Overriding |
|------------------------|------------------------------------|------------------------------------|
| Parameters | Must differ | {{Must be the same}} |
| Keywords | {{None}} | `virtual` or `abstract`, with `override` |
| Chosen by | {{The compiler}}, from argument types | The CLR, from the {{object's type}} |

**3.** If the object is not of that type, `(CardPayment)p` throws {{InvalidCastException}}, `p as CardPayment` gives {{null}}, and `p is CardPayment c` gives {{false}}.

**4.** Complete the output of Listing 4.9.

| Statement | Output |
|------------------------------------------|------------------------------|
| `Show(5);` | `int version` |
| `Show(boxed);` (`object boxed = 5;`) | {{object version}} |
| `Console.WriteLine(text == null);` | {{True}} |
| `Kind(-3) + ", " + Kind(8)` | {{negative number}}, `number 8` |

**5.** In a `switch` on types, cases are tried from {{top to bottom}}, so the more {{specific}} case goes first. In VB.NET, `abstract class` is {{MustInherit}} and `override` is {{Overrides}}.

**6.** ConcepTest 4: `object x = "tea"; Show(x);` prints `object`, not `string`. Why?

::: answer 3
Overloads are chosen by the compiler before the program runs, from the type of the argument. The variable `x` has the type `object`, so `Show(object)` is chosen, even though the object is a string.
:::
