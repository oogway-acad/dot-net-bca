# Unit 4: Essentials of Object-Oriented Programming

## Learning objectives
By the end of this unit you will be able to:

1. Write a C# class with fields, properties, methods and chained constructors, and draw how its objects sit in memory. *(Apply)*
2. Distinguish the identity, state and behaviour of an object, and predict the result of `==`, `Equals` and `ReferenceEquals`. *(Analyse)*
3. Choose between a class and a struct for a given kind of data. *(Evaluate)*
4. Protect the data of a class with access modifiers and validated or read-only properties. *(Apply)*
5. Build an inheritance hierarchy with `base`, `virtual`, `override`, `new`, `abstract` and `sealed`. *(Apply)*
6. Compare abstract classes with interfaces, and overloading with overriding. *(Analyse)*
7. Design a small program that uses run-time polymorphism through an interface. *(Create)*

## Before you start
- Classes, objects, inheritance and polymorphism in C++ or Java (OOP course). Here you learn how C# does them.
- Value types, reference types and the managed heap (Unit 1, Section 1.5).
- Exceptions, properties, `private`, `public` and static members (Unit 2, Sections 2.8 and 2.9); console projects (Unit 3).

::: check
1. `int b = a;` and `Student t = s;` are both assignments. What is copied in each case?
2. What is the difference between an instance member and a static member?
3. In Unit 3, why should `Main` return 1 and not 0 when the arguments are wrong?
:::

## The big picture
A canteen in Biratnagar accepts cash. Its billing program works well. Then the owner adds a mobile wallet, then bank cards, and each has its own rules. If the rules are scattered through one long `Main`, every new way to pay means editing old, tested code, and any line can change the bill total by mistake.

Object-oriented programming gives two cures. First, put data and the code that guards it into one class. Second, let the billing code talk to *any* payment through a small agreed list of methods, so that new kinds fit in without changes. Every button, form, database connection and web page in Units 5 to 7 is an object built on these ideas. Figure 4.1 shows the topics.

```mermaid
%% caption: Figure 4.1 — Concept map of Unit 4
mindmap
  root((OOP in C#))
    4.1 Class and object
      Members
      Constructors
      Memory
    4.2 Three aspects
      Identity
      State
      Behaviour
      Struct or class
    4.3 Encapsulation
      Access modifiers
      Properties
    4.4 Inheritance
      virtual and override
      Abstract class
      Interface
      Polymorphism
```

## 4.1 Object and Class definition working
A C program could keep student names in one array, semesters in a second and attendance in a third. Sort one array and forget the others, and Asha gets Bikash's attendance. How can one student's data stay together, with the code that uses it?

::: definition
A **class** is a type that you define. It describes the data its objects hold and the operations they offer. An **object** (or **instance**) is one thing created from a class with the operator `new`. The parts of a class are its **members**.

A **constructor** is a special member that runs when an object is created and gives it a valid starting state. It has the name of the class and no return type.
:::

### The members of a class

| Member | Job | C# form | Coming from C++ or Java |
|---|---|---|---|
| Field | Stores data | `private string name;` | The same idea |
| Property | Reads or writes data through code | `public int Semester { get; set; }` | Replaces `getX()` and `setX()` |
| Method | Does work | `public void MarkPresent() { … }` | Names start with a capital letter by convention |
| Constructor | Sets up a new object | `public Student(string name) { … }` | The same idea |

The short property form in the table is an **auto-property**: the compiler creates the hidden field for you. Three more differences matter. A member with no access modifier is `private`. No semicolon is needed after the closing brace of a class. And every class inherits from `object` (`System.Object`), so every object already has methods such as `ToString()` and `Equals()`.

### this and constructor chaining
Inside an instance member, **`this`** is a reference to the current object. You need it when a parameter hides a field of the same name: `this.name = name;`.

**Constructor chaining** means that one constructor calls another one first, so the set-up code is written once. C# writes the call before the body: `: this(name, 1)`. (Java writes `this(name, 1);` as the first statement.)

An **object initialiser** sets accessible properties or fields in braces at the point of creation, as in `new Student("Bikash") { Semester = 3 }`. The constructor runs *first*, and then the values in braces are assigned.

::: {.example title="A Student class at work"}
In Visual Studio, make a Console App (.NET Framework). You can type all the classes in `Program.cs`, or choose **Project > Add Class** to give each class its own file.

```csharp
// Listing 4.1
using System;

namespace ClassDemo
{
    class Student
    {
        private string name;                         // fields
        private int daysPresent;

        public int Semester { get; set; }            // property

        public Student(string name, int semester)    // constructor A
        {
            this.name = name;                        // field = parameter
            Semester = semester;
            Console.WriteLine("Created " + name);
        }

        public Student(string name) : this(name, 1)  // B calls A first
        {
            Console.WriteLine("New admission");
        }

        public void MarkPresent() { daysPresent++; }

        public string Describe()
        {
            return $"{name}, semester {Semester}, present {daysPresent}";
        }
    }

    class Program
    {
        static void Main()
        {
            Student s1 = new Student("Asha", 8);
            Student s2 = new Student("Bikash") { Semester = 3 };
            Student s3 = s1;                // copies the reference only

            s1.MarkPresent();
            s3.MarkPresent();
            Console.WriteLine(s1.Describe());
            Console.WriteLine(s2.Describe());
        }
    }
}
```

```text
Created Asha
Created Bikash
New admission
Asha, semester 8, present 2
Bikash, semester 3, present 0
```

1. **`s1`** uses constructor A. `daysPresent` is never set by hand: fields start at zero, `false` or `null`.
2. **`s2`** uses constructor B. Its `: this(name, 1)` runs A first, so "Created Bikash" comes before "New admission". Then the initialiser changes the semester from 1 to 3.
3. **`s3 = s1`** creates no object, so no constructor message appears.
4. **`MarkPresent()`** is called once through `s1` and once through `s3`, but both calls reach Asha's object. Its count is 2.
5. The `$"…"` strings put the value of each `{…}` into the text.
:::

### What new does in memory
The **stack** is memory that holds the local variables of the methods now running. The heap holds objects. When the CLR executes `new Student("Asha", 8)` it:

1. reserves space for the object on the heap and clears its fields to zero;
2. runs the constructor;
3. gives back a reference, which is stored in `s1`.

Figure 4.2 shows the memory at the end of Listing 4.1.

```mermaid
%% caption: Figure 4.2 — References on the stack, objects on the heap
flowchart LR
  subgraph ST["Stack: locals of Main"]
    A["s1"]
    C["s3"]
    B["s2"]
  end
  subgraph HP["Managed heap"]
    O1["Student object<br/>name: Asha<br/>Semester: 8<br/>daysPresent: 2"]
    O2["Student object<br/>name: Bikash<br/>Semester: 3<br/>daysPresent: 0"]
  end
  A --> O1
  C --> O1
  B --> O2
```

`Semester` is an `int`, but it is a field, so it is stored inside the object on the heap. Value types are not always on the stack. The picture is slightly simplified: each `name` is itself a reference to a string object on the heap. In C++, `Student s;` creates an object. In C#, it only declares a variable that can hold a reference. Using a member through a reference that is `null` throws a `NullReferenceException`. You do not write `delete`: when no reference leads to an object any more, the garbage collector may free it.

::: misconception
**"Every class has a constructor without parameters."** The compiler adds one (the **default constructor**) only when you write *no* constructor at all. `Student` has two constructors, so `new Student()` does not compile. If you want it, write it yourself.
:::

::: try
Write a class `Book` with a private field `title` and a property `Copies`. One constructor takes a title and a number of copies. A second takes only the title and chains to the first with 1 copy. `Describe()` returns text such as `C Basics: 1 copies`. In `Main`, create `new Book("C Basics")` and `new Book("DBMS", 2) { Copies = 5 }` and print both. Before you run it, predict the second line. Start like this:

```text
class Book
    private string title; public int Copies { get; set; }
    public Book(string title, int copies) { ... }
    public Book(string title) : ...
```
:::

::: keyidea
A class is the plan; `new` builds an object on the heap, a constructor makes it valid, and the variable holds only a reference to it.
:::

::: check
1. What would Listing 4.1 print if `Semester = semester;` were removed from constructor A?
2. Why does `s2` have semester 3 and not 1?
3. Suppose `s1 = null;` is added just before `s3.MarkPresent();`. Can the garbage collector free Asha's object at that point? Explain with Figure 4.2.
:::

## 4.2 Understanding Identity, State and Behavior
Two Rs. 100 notes in your pocket buy the same tea, yet they are two notes with different serial numbers. Are they "the same"? The question has two meanings, and a program must know which one you are asking.

::: definition
**Identity** is what makes one object different from every other object, even from one with equal data. **State** is the data an object holds at a given moment. **Behaviour** is what an object can do: its methods, which may read or change its state.
:::

| Aspect | Question | In C# | Can it change? |
|---|---|---|---|
| Identity | *Which* object is it? | Its reference | No, not during the object's life |
| State | *What* does it hold now? | Values of fields | Yes, unless the class prevents it |
| Behaviour | What can it *do*? | Methods and properties | The code is fixed by the class; the result may depend on state |

The three work together. Figure 4.3 shows one copy of a library book. The method `Issue()` (behaviour) changes the state from Available to Issued. If the book is already issued, the same method must refuse. Through all of this it remains the same copy (identity).

```mermaid
%% caption: Figure 4.3 — States of one library book copy
stateDiagram-v2
  [*] --> Available : new
  Available --> Issued : Issue()
  Issued --> Available : Return()
  Issued --> Issued : Issue() refused
  Available --> [*] : removed
```

### Three ways to compare objects
- `object.ReferenceEquals(a, b)` asks about identity: do both references lead to one object? Its parameters have the type `object`.
- `a == b` also compares identity for a class, *unless* the class defines its own `==`. `string` does: for two `string` variables, `==` compares the text. (In Java, `==` on strings compares references.)
- `a.Equals(b)` compares identity too, until the class replaces it with a comparison of state. Replacing an inherited method is called *overriding* and uses the keyword `override`; Section 4.4 explains it.

If you override `Equals`, also override **`GetHashCode`**. This method returns an `int`, the **hash code**. A collection such as `HashSet<T>`, which keeps no duplicates, uses the hash code to decide where to look, and only then calls `Equals`. The rule is: *objects that are equal must have equal hash codes*. The reverse is not required.

::: {.example title="When are two books equal?"}
A library owns two copies with one ISBN. `PlainBook` keeps the inherited methods. `Book` says "same ISBN means equal".

```csharp
// Listing 4.2
using System;
using System.Collections.Generic;

namespace EqualityDemo
{
    class PlainBook
    {
        public string Isbn { get; }            // can be set only in the constructor
        public PlainBook(string isbn) { Isbn = isbn; }
    }

    class Book
    {
        public string Isbn { get; }
        public Book(string isbn)
        {
            if (isbn == null) throw new ArgumentNullException("isbn");
            Isbn = isbn;
        }

        public override bool Equals(object obj)
        {
            Book other = obj as Book;          // null if obj is not a Book
            return other != null && Isbn == other.Isbn;
        }

        public override int GetHashCode() { return Isbn.GetHashCode(); }
    }

    class Program
    {
        static void Main()
        {
            PlainBook p1 = new PlainBook("111"), p2 = new PlainBook("111");
            Book b1 = new Book("111"), b2 = new Book("111"), b3 = b1;

            Console.WriteLine($"PlainBook: == {p1 == p2}, Equals {p1.Equals(p2)}");
            Console.WriteLine($"Book: == {b1 == b2}, Equals {b1.Equals(b2)}");
            Console.WriteLine($"b1, b2 one object: {object.ReferenceEquals(b1, b2)}");
            Console.WriteLine($"b1, b3 one object: {object.ReferenceEquals(b1, b3)}");

            var plain = new HashSet<PlainBook> { p1, p2 };   // add both
            var books = new HashSet<Book> { b1, b2 };
            Console.WriteLine($"Set sizes: {plain.Count} and {books.Count}");

            string x = "KTM", y = new string(new[] { 'K', 'T', 'M' });
            Console.WriteLine($"Strings: == {x == y}, one object: {object.ReferenceEquals(x, y)}");
        }
    }
}
```

```text
PlainBook: == False, Equals False
Book: == False, Equals True
b1, b2 one object: False
b1, b3 one object: True
Set sizes: 2 and 1
Strings: == True, one object: False
```

1. `p1` and `p2` have equal state but different identity. The inherited `Equals` sees only identity.
2. `Book.Equals` compares ISBNs, so it is true. `==` is still false, because `Book` does not define `==`.
3. `b3` holds the same reference as `b1`: one object, two names.
4. The set of `Book` finds equal hash codes, then `Equals` says true, so the second copy is refused.
5. `x` and `y` are two string objects with the same text, so `==` is true.
:::

`Isbn` has no `set`, and this is deliberate. If a value used in the hash code changed while the object was in a `HashSet`, the set would look in the wrong place and might not find it.

### struct: a type without a separate identity
::: definition
A **struct** is a value type that you define with the keyword `struct`. A variable of a struct type holds the data itself, not a reference, and assignment copies all the fields.
:::

`int`, `decimal` and `DateTime` are structs. In C++, `struct` and `class` are almost the same; in C# they are very different.

```csharp
// Listing 4.3
using System;

namespace StructDemo
{
    struct PointS { public int X; }
    class PointC { public int X; }

    class Program
    {
        static void Main()
        {
            PointS a = new PointS { X = 1 };
            PointS b = a;                       // copies the data
            Console.WriteLine($"Struct Equals: {a.Equals(b)}");
            b.X = 9;
            Console.WriteLine($"Struct: a.X = {a.X}, b.X = {b.X}");

            PointC c = new PointC { X = 1 };
            PointC d = c;                       // copies the reference
            d.X = 9;
            Console.WriteLine($"Class: c.X = {c.X}, d.X = {d.X}");
        }
    }
}
```

```text
Struct Equals: True
Struct: a.X = 1, b.X = 9
Class: c.X = 9, d.X = 9
```

| Criterion | `struct` | `class` |
|---|---|---|
| Kind of type | Value type | Reference type |
| Assignment copies | All the data | The reference |
| Can be `null` | No | Yes |
| Inheritance | Cannot have a base class or derived types; can implement interfaces | One base class; any number of interfaces |
| Constructor without parameters | Always exists and clears all fields; you cannot write your own in C# 7.3 | You may write it |
| `Equals` if you do nothing | Compares the field values | Compares identity |
| `==` if you do nothing | Does not compile | Compares identity |
| Good for | Small values that do not change: a point, a date, an amount | Things with identity or changing state: a student, an account |

::: misconception
**"Two objects with the same data are `==`."** It is tempting because it works for `int` and `string`. For your own class, `==` asks "is it the same object?" until you define something else. Use `Equals`, and override it.
:::

::: keyidea
Identity is which object, state is what it holds, behaviour is what it does; for a class, `==` and `Equals` mean identity until you give them another meaning.
:::

::: check
1. `b1.Equals(b2)` is true. If the library lends out `b1`, is `b2` also lent? Use the words *identity* and *state*.
2. A student overrides `Equals` in `Book` but forgets `GetHashCode`. The compiler warns. What may go wrong in a `HashSet<Book>`?
3. Would you make (a) a map position and (b) a bank account a struct or a class? Give a reason for each.
:::

## 4.3 Using encapsulation to combine methods and data in a single class
A cooperative's program has `public decimal balance;`. One screen checks before a withdrawal; another, written in a hurry, does not. At the end of the month one account shows Rs. −4,000. The bug could be in any of 200 places. How do you make it impossible?

::: definition
**Encapsulation** is combining data and the methods that work on it in one class, and hiding the data so that other code can use it only through the members the class offers. A rule that must always be true for an object, such as "the balance is never negative", is an **invariant**.
:::

So encapsulation has two halves. *Combining* puts `balance` and `Withdraw` in the same class. *Hiding* makes `balance` private. Together they leave one place where the invariant can be broken, so there is only one place to check. Figure 4.4 shows the idea.

```mermaid
%% caption: Figure 4.4 — Public members guard private data
flowchart LR
  U["Other classes"] --> D["Deposit()"]
  U --> W["Withdraw()"]
  U --> P["Balance (read only)"]
  subgraph BA["BankAccount"]
    D -- "checks amount" --> F[("private balance")]
    W -- "checks amount" --> F
    F --> P
  end
  U -. "blocked by compiler" .-x F
```

### Access modifiers
An **access modifier** says which code may use a type or a member. Unit 2 named four. C# 7.3 has six. Remember that an assembly is one `.exe` or `.dll`, normally one Visual Studio project.

| Modifier | Same class | Derived class, same assembly | Other class, same assembly | Derived class, other assembly | Other class, other assembly |
|---|---|---|---|---|---|
| `public` | Yes | Yes | Yes | Yes | Yes |
| `protected internal` | Yes | Yes | Yes | Yes | No |
| `internal` | Yes | Yes | Yes | No | No |
| `protected` | Yes | Yes | No | Yes | No |
| `private protected` | Yes | Yes | No | No | No |
| `private` | Yes | No | No | No | No |

The two long names are easy to mix up. `protected internal` means protected **or** internal: one of the two is enough. `private protected` (added in C# 7.2) means protected **and** internal: the code must be in a derived class *and* in the same assembly.

If you write no modifier, a member is `private`. A class declared directly in a namespace is `internal`, and can only be `internal` or `public`. Java's `protected` also admits the same package, so it is closer to C#'s `protected internal`.

**Rule of thumb:** start with `private`, and open a member only when another class really needs it. Use `public` for the promises of a library, and `internal` for helpers that only your own project should see.

### Kinds of property

| Kind | Code | Who can set it |
|---|---|---|
| Auto-property | `public int Semester { get; set; }` | Anyone |
| Validated | `get { … } set { check; store; }` | Anyone, if the value is valid |
| Private set | `public int Deposits { get; private set; }` | Only the class itself |
| Get-only | `public string Number { get; }` | Only a constructor (or an initial value) |
| Computed | `public bool IsLow => balance < 500m;` | Nobody; it is worked out at each read |

In a `set`, the keyword `value` is what the caller assigned. The arrow `=>` in the last row is short for a `get` with a single `return`; a method with a single expression can be written in the same way. A *field* marked `readonly` is like a get-only property: only a constructor or an initial value can set it.

::: {.example title="An account that cannot go negative"}
```csharp
// Listing 4.4
using System;

namespace BankDemo
{
    class BankAccount
    {
        private decimal balance;                  // hidden state
        private string owner;

        public string Number { get; }
        public int Deposits { get; private set; }
        public decimal Balance { get { return balance; } }
        public bool IsLow => balance < 500m;

        public string Owner                       // validated property
        {
            get { return owner; }
            set
            {
                if (string.IsNullOrWhiteSpace(value))   // null, empty or only spaces
                    throw new ArgumentException("Owner name is required");
                owner = value.Trim();
            }
        }

        public BankAccount(string number, string owner)
        {
            Number = number;
            Owner = owner;                        // the property checks it
        }

        public void Deposit(decimal amount)
        {
            if (amount <= 0)
                throw new ArgumentException("Deposit must be more than 0");
            balance += amount;
            Deposits++;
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
            BankAccount acc = new BankAccount("S-101", " Sunita ");
            acc.Deposit(2000m);
            Console.WriteLine($"Withdraw 1700: {acc.Withdraw(1700m)}");
            Console.WriteLine($"Withdraw 500: {acc.Withdraw(500m)}");
            Console.WriteLine($"{acc.Owner}: {acc.Balance}, low: {acc.IsLow}");
            try
            {
                acc.Owner = "";
            }
            catch (ArgumentException ex)
            {
                Console.WriteLine(ex.Message);
            }
        }
    }
}
```

```text
Withdraw 1700: True
Withdraw 500: False
Sunita: 300, low: True
Owner name is required
```

1. **State the invariants.** The balance is never negative, and the owner is never blank.
2. **Hide the data.** `balance` and `owner` are private.
3. **Guard every entrance.** `Withdraw(500)` is refused because $2000 - 1700 = 300$ and 500 is more than 300.
4. **Reuse the check.** The constructor sets `Owner`, not `owner`, so a new account is checked too.
5. **Choose how to refuse.** A shortage of money is normal, so `Withdraw` returns `false`. A blank name is a mistake in the calling code, so `Owner` throws an exception.
:::

If `Main` tries to go around the guards, the program does not compile:

| Statement in `Main` | Compiler error | Reason |
|---|---|---|
| `acc.balance = 9000m;` | CS0122 | The field is private |
| `acc.Balance = 9000m;` | CS0200 | The property has no `set` |
| `acc.Deposits = 5;` | CS0272 | The `set` is private |

Hiding has a second benefit. Later, `BankAccount` may store its balance as a list of transactions. As long as `Deposit`, `Withdraw` and `Balance` keep the same meaning, no other class has to change.

::: misconception
**"Private fields with public `get` and `set` for everything is encapsulation."** If the `set` accepts any value, the field is as open as a public one. Encapsulation means offering *operations with rules* (`Deposit`, `Withdraw`), not a public `set` for each field.
:::

::: try
Write a class `WaterTank` with a get-only `Capacity`, a property `Litres` that only the class can set, and a computed property `IsFull`. The constructor refuses a capacity of 0 or less. `Fill(int litres)` returns `false` and changes nothing if the amount is not positive or would overflow the tank. For a tank of 1000 litres, fill 600, then 500, then 400. Print each result, and at the end the litres and `IsFull`. Start with the test in `Fill`:

```text
public bool Fill(int litres)
    if litres is 0 or less, or more than the free space: return false
    ...
```
:::

::: keyidea
Keep data private and offer operations that check their input; then an object, once valid, stays valid.
:::

::: check
1. In Listing 4.4, what goes wrong if the constructor writes `this.owner = owner;` instead of `Owner = owner;`?
2. A library class has a helper method that its own derived classes need, including derived classes in *other* projects, but ordinary classes in other projects must not see it. Name two modifiers that allow this, and say how they differ.
3. Why is `Deposits { get; private set; }` better here than `Deposits { get; set; }`?
:::

## 4.4 Inheritance and Polymorphism with interface
The canteen now takes cash, a wallet and cards. Wallet and card payments share some code; cash shares none. The billing screen should not care which one it has. Inheritance shares the code, and an interface removes the "which one?" question.

::: definition
**Inheritance** builds a new class, the **derived class**, from an existing one, the **base class**. The derived class has the members of the base class and can add or change some.

**Polymorphism** ("many forms") means that one call can run different code, depending on the types involved.

An **interface** is a named list of members, such as methods and properties, *without* code. A class that **implements** it promises to supply them.
:::

### Deriving a class
C# uses a colon: `class Student : Person`. It means "a Student *is a* Person". If you cannot say "is a", do not inherit: a student *has* an address, so `Address` should be a property. A C# class has exactly one direct base class, as in Java and unlike C++.

Constructors are not inherited. A derived constructor calls one of the base class with **`: base(…)`**. If you leave it out, the compiler calls the base constructor without parameters, and reports an error if there is none. The base constructor body always runs before the derived one, so the base part is ready first.

A method can be replaced in a derived class only if both sides agree: the base class marks it **`virtual`**, and the derived class marks its version **`override`**. In Java, instance methods can normally be overridden without any keyword. In C# you must allow it. An `override` method stays virtual, so a class further down can override it again, as `Intern` does in Listing 4.5, unless it is sealed.

::: {.example title="Constructor order and base"}
```csharp
// Listing 4.5
using System;

namespace InheritDemo
{
    class Person
    {
        public string Name { get; }
        public Person(string name)
        {
            Name = name;
            Console.WriteLine("1. Person constructor");
        }
        public virtual string Describe() { return Name; }
    }

    class Student : Person
    {
        public int Roll { get; }
        public Student(string name, int roll) : base(name)
        {
            Roll = roll;
            Console.WriteLine("2. Student constructor");
        }
        public override string Describe()
        {
            return base.Describe() + ", roll " + Roll;   // reuse, then add
        }
    }

    sealed class Intern : Student                        // no class may derive from it
    {
        private string company;
        public Intern(string name, int roll, string company) : base(name, roll)
        {
            this.company = company;
            Console.WriteLine("3. Intern constructor");
        }
        public override string Describe()
        {
            return base.Describe() + ", at " + company;
        }
    }

    class Program
    {
        static void Main()
        {
            Person p = new Intern("Asha", 21, "Koshi Software");
            Console.WriteLine(p.Describe());
        }
    }
}
```

```text
1. Person constructor
2. Student constructor
3. Intern constructor
Asha, roll 21, at Koshi Software
```

1. `new Intern(…)` first passes `name` and `roll` up with `base(name, roll)`, and `Student` passes `name` up again. The bodies then run from the top down: 1, 2, 3.
2. A `Person` variable may hold an `Intern`, because an intern is a person. This is an **upcast**, and needs no cast operator.
3. `p.Describe()` runs the version of the *object*, `Intern`. Each `base.Describe()` adds the text of the class above.
:::

The keyword **`sealed`** stops inheritance. `sealed class Intern` cannot have derived classes. On a method, `public sealed override …` stops further overriding below that class. `string` is a sealed class. Seal a class when changing its behaviour would break its rules.

### override or new?
What if a derived class declares a method with the same signature (name and parameter types) but without `override`? It does not replace the base method; it **hides** it. The compiler warns you. The keyword `new` in front of the method says "I hide it on purpose" and removes the warning.

```csharp
// Listing 4.6
using System;

namespace HidingDemo
{
    class Phone
    {
        public virtual string Ring() { return "Ring ring"; }
        public string Kind() { return "Basic phone"; }
    }

    class SmartPhone : Phone
    {
        public override string Ring() { return "Plays a song"; }
        public new string Kind() { return "Smart phone"; }
    }

    class Program
    {
        static void Main()
        {
            SmartPhone s = new SmartPhone();
            Phone p = s;                          // same object, base-type variable
            Console.WriteLine($"Through SmartPhone: {s.Ring()} / {s.Kind()}");
            Console.WriteLine($"Through Phone: {p.Ring()} / {p.Kind()}");
        }
    }
}
```

```text
Through SmartPhone: Plays a song / Smart phone
Through Phone: Plays a song / Basic phone
```

There is one object, yet `Kind()` gives two answers. For a non-virtual method, the compiler decides from the type of the *variable*. For a virtual method, the CLR decides at run time from the type of the *object*, as Figure 4.5 shows.

```mermaid
%% caption: Figure 4.5 — How C# chooses the method for p.M()
flowchart TB
  A["Call p.M()"] --> B{"Is M virtual in<br/>the variable's type?"}
  B -- no --> C["Compile time:<br/>use variable's type"]
  B -- yes --> D["Run time:<br/>look at the object"]
  D --> E["Run most derived<br/>override of M"]
```

If the object's class has no override of its own, the nearest version above it runs.

::: {.interactive file="virtual-dispatch.html"}
Start from "Listing 4.5: Describe()" and change `override` to `new` in `Intern`. Keep an `Intern` object. Predict the output when the variable has the type `Person`, and then when it has the type `Intern`. Set both cases and check.
:::

Hiding is rarely what you want. Use `override` for normal design. `new` is mainly for the case where a later version of a library adds a method whose name you already use.

### Abstract classes
::: definition
An **abstract class** (keyword `abstract`) is a class from which you cannot create objects; it exists to be inherited. An **abstract method** has no body. A derived class that is not abstract must have an override for it.
:::

Use one when related classes share code but one step differs. The base class writes the common code and leaves the different step abstract. An abstract class can have fields, constructors and ordinary methods. C++ calls an abstract method a *pure virtual function*.

### Interfaces
By convention, interface names begin with `I`. In C# 7.3 the members of an interface have no access modifier and no body: they are public automatically. A class may have one base class and *many* interfaces, with the base class first: `class WalletPayment : OnlinePayment, IRefundable`. Implementing an interface method needs no `override`, but the method must be `public`. In Visual Studio, put the cursor on the interface name, press **Ctrl+.** and choose **Implement interface** to get the empty methods.

You already use interfaces from the class library. `foreach` works with collections that implement `IEnumerable`, and `List<T>.Sort()` can sort your own objects if they implement `IComparable<T>`.

**Explicit implementation.** Two interfaces may contain the same method with different meanings. Then write the interface name before the method and no access modifier. Such a method can be called only through a reference of that interface type.

```csharp
// Listing 4.7
using System;

namespace ExplicitDemo
{
    interface IEmail { void Send(); }
    interface ISms { void Send(); }

    class Notice : IEmail, ISms
    {
        void IEmail.Send() { Console.WriteLine("Long letter by email"); }
        void ISms.Send() { Console.WriteLine("Short text by SMS"); }
    }

    class Program
    {
        static void Main()
        {
            Notice n = new Notice();
            IEmail e = n;
            e.Send();
            ((ISms)n).Send();
            // n.Send();        // error CS1061: Notice has no public Send
        }
    }
}
```

```text
Long letter by email
Short text by SMS
```

With one ordinary `public void Send()`, the class would also compile, but both interfaces would share that one method.

### Run-time polymorphism through an interface
Now solve the canteen problem. Figure 4.6 is the design. Dashed arrows mean "implements"; solid arrows mean "inherits".

```mermaid
%% caption: Figure 4.6 — Payment classes behind one interface
classDiagram
  class IPayment {
    <<interface>>
    +Pay(amount)
  }
  class IRefundable {
    <<interface>>
    +Refund(amount)
  }
  class OnlinePayment {
    <<abstract>>
    +Pay(amount)
    #Charge(amount)* int
  }
  IPayment <|.. CashPayment
  IPayment <|.. OnlinePayment
  OnlinePayment <|-- WalletPayment
  OnlinePayment <|-- CardPayment
  IRefundable <|.. WalletPayment
```

::: {.example title="One checkout for every kind of payment"}
A wallet payment costs a fixed Rs. 10 extra, a card payment 2% extra, and cash nothing.

```csharp
// Listing 4.8
using System;

namespace CanteenPay
{
    interface IPayment { void Pay(int amount); }
    interface IRefundable { void Refund(int amount); }

    class CashPayment : IPayment
    {
        public void Pay(int amount)
        {
            Console.WriteLine($"Cash: Rs. {amount}");
        }
    }

    abstract class OnlinePayment : IPayment
    {
        private string name;
        protected OnlinePayment(string name) { this.name = name; }

        protected abstract int Charge(int amount);     // each kind decides

        public void Pay(int amount)                    // shared code
        {
            Console.WriteLine($"{name}: Rs. {amount + Charge(amount)}");
        }
    }

    class WalletPayment : OnlinePayment, IRefundable
    {
        public WalletPayment() : base("Wallet") { }
        protected override int Charge(int amount) { return 10; }
        public void Refund(int amount)
        {
            Console.WriteLine($"Wallet refund: Rs. {amount}");
        }
    }

    class CardPayment : OnlinePayment
    {
        public CardPayment() : base("Card") { }
        protected override int Charge(int amount) { return amount * 2 / 100; }
    }

    class Program
    {
        // Knows only the interface, not the classes behind it
        static void Checkout(IPayment payment, int amount)
        {
            payment.Pay(amount);
            if (payment is IRefundable r)              // can this one refund?
                r.Refund(100);
        }

        static void Main()
        {
            IPayment[] payments =
                { new CashPayment(), new WalletPayment(), new CardPayment() };
            foreach (IPayment p in payments)
                Checkout(p, 1500);
        }
    }
}
```

```text
Cash: Rs. 1500
Wallet: Rs. 1510
Wallet refund: Rs. 100
Card: Rs. 1530
```

1. **Interface.** `IPayment` contains the one thing that the checkout needs.
2. **Abstract class.** Wallet and card share `Pay` and the name. Only `Charge` differs. For the card, $1500 \times 2 / 100 = 30$, so the customer pays $1500 + 30 = 1530$.
3. **Independence.** `CashPayment` has no charge, so it implements `IPayment` directly.
4. **Polymorphism.** The line `payment.Pay(amount)` runs three times. The CLR looks at the object each time and runs its version.
5. **A second ability.** Only the wallet can refund. The test `payment is IRefundable r` is true only for an object whose class implements `IRefundable`; then `r` refers to it.
6. **Growth.** To add a cheque payment, write one new class and add it to the array. `Checkout` does not change.
:::

::: {.interactive file="interface-checkout.html"}
Empty the array, add a card and then a wallet, and set the amount to 2000. Predict the three output lines. Then start again with these values and watch which class each call enters.
:::

### Overloading: compile-time polymorphism
::: definition
**Overloading** is giving several methods in a class the same name but different parameter lists. The compiler chooses one from the types of the arguments. This is **compile-time polymorphism**. **Overriding** is replacing an inherited virtual method; the choice is made while the program runs, so it is **run-time polymorphism**.
:::

You have used overloading since Unit 1: `Console.WriteLine` has separate versions for text, `int`, `decimal` and other types.

| Criterion | Overloading | Overriding |
|---|---|---|
| Where | Usually in one class | Base and derived class |
| Parameters | Must differ in number, type or order | Must be the same |
| Return type | May differ, but a different return type alone is not enough | Must be the same in C# 7.3 |
| Keywords | None | `virtual` or `abstract`, with `override` |
| Chosen by | The compiler, from argument types | The CLR, from the object's type |

### Testing and converting types: is and as
Going from a base type back to a derived type is a **downcast**. It may fail, so C# offers several ways:

| Form | If the object is not of that type | Use it when |
|---|---|---|
| `(CardPayment)p` | Throws `InvalidCastException` | It *must* be that type; anything else is a bug |
| `p as CardPayment` | Gives `null` | You will test for `null`; not for plain value types such as `int` |
| `p is CardPayment` | Gives `false` | You need only yes or no |
| `p is CardPayment c` | Gives `false` | You want to test and use it in one step |

The last form is **pattern matching** (C# 7.0). `switch` understands type patterns too, and `when` adds a condition. Cases are tried from top to bottom, so put the more specific one first. Listing 4.9 shows overloading and patterns together.

```csharp
// Listing 4.9
using System;

namespace ChoosingDemo
{
    class Program
    {
        static void Show(int n) { Console.WriteLine("int version"); }
        static void Show(object o) { Console.WriteLine("object version"); }

        static string Kind(object item)
        {
            switch (item)
            {
                case null: return "nothing";
                case int n when n < 0: return "negative number";
                case int n: return "number " + n;
                case string s: return "text of " + s.Length + " letters";
                default: return "some " + item.GetType().Name;
            }
        }

        static void Main()
        {
            object boxed = 5;
            Show(5);
            Show(boxed);                        // the variable's type is object

            string text = boxed as string;      // not a string, so null
            Console.WriteLine(text == null);
            if (boxed is int k) Console.WriteLine(k + 1);

            Console.WriteLine(Kind(-3) + ", " + Kind(8) + ", " + Kind("tea"));
            Console.WriteLine(Kind(null) + ", " + Kind(2.5));
        }
    }
}
```

```text
int version
object version
True
6
negative number, number 8, text of 3 letters
nothing, some Double
```

`Show(boxed)` is the important line. The object contains an `int`, but the compiler knows only that `boxed` is an `object`. Overloads are chosen before the program runs.

Do not replace polymorphism with a long `switch` on types. If every class can do the job in its own way, put a method in the interface. Use `is` for an *optional* ability, such as refunding.

### Abstract class or interface?

| Criterion | Abstract class | Interface (C# 7.3) |
|---|---|---|
| Code in methods | Yes, along with abstract methods | None |
| Fields and constructors | Yes | No |
| Access modifiers on members | Any | Not allowed; always public |
| How many per class | One base class | Many |
| Can a struct use it? | No | Yes |
| Relation | "is a kind of" | "can do" |
| Adding a member later | A method with a body normally breaks nobody | Every implementing class must be changed |
| Choose it when | Close relatives share code or state | Unrelated classes must offer the same ability |

You may read online that interfaces can contain method bodies. Such *default interface methods* came with C# 8 and need modern .NET; the .NET Framework does not support them.

::: {.example title="Same thing in VB.NET"}
The abstract class and the card payment of Listing 4.8, shortened. VB.NET writes `Inherits` and `Implements` on their own lines, and each method names the interface member it implements.

```vb
' Listing 4.10
Imports System

Interface IPayment
    Sub Pay(amount As Integer)
End Interface

MustInherit Class OnlinePayment                  ' abstract class
    Implements IPayment
    Protected MustOverride Function Charge(amount As Integer) As Integer
    Public Sub Pay(amount As Integer) Implements IPayment.Pay
        Console.WriteLine($"Online: Rs. {amount + Charge(amount)}")
    End Sub
End Class

Class CardPayment
    Inherits OnlinePayment
    Protected Overrides Function Charge(amount As Integer) As Integer
        Return amount * 2 \ 100
    End Function
End Class

Module VbPay
    Sub Main()
        Dim p As IPayment = New CardPayment()
        p.Pay(1500)
    End Sub
End Module
```

```text
Online: Rs. 1530
```

Other pairs: `virtual` / `Overridable`, `new` (hiding) / `Shadows`, `sealed` / `NotInheritable`, `base` / `MyBase`, `this` / `Me`.
:::

::: try
Write an interface `IFare` with `int Fare(int km)`. `Bus` charges Rs. 4 per km. `Taxi` charges Rs. 50 plus Rs. 40 per km. In `Main`, put one of each in an `IFare[]`, print both fares for 10 km, and then the total. `Main` may not test any types. The first class:

```text
class Bus : IFare
    public int Fare(int km) { return 4 * km; }
```
:::

::: misconception
**"If the derived method has the same name, it overrides."** This is true in Java, so the habit is strong. In C#, without `virtual` and `override` the method is only hidden, and a call through a base variable runs the old one. Read the warnings: CS0108 and CS0114 report exactly this.
:::

::: keyidea
Write code against an interface, and let each object bring its own behaviour: overloads are chosen at compile time from argument types, overrides at run time from the object.
:::

::: check
1. In Listing 4.5, remove `: base(name)` from `Student`. Why does the program no longer compile?
2. `Phone p = new SmartPhone();` What does `p.Kind()` return, and what would you change so that it returns "Smart phone"?
3. A `Printer` class and a `Student` class must both be exportable to a file. Would you use an abstract class or an interface? Why?
4. What goes wrong if `case int n:` is placed above `case int n when n < 0:`?
:::

## Connections
Section 4.1 uses the reference types of Unit 1, and Section 4.3 extends Section 2.9. In Unit 5 every window is a class that inherits from `Form`: `public partial class Form1 : Form`. (`partial` means that one class is split over two files.) Your own controls will override the virtual method `OnPaint`. In Unit 6, `SqlConnection` implements the interface `IDbConnection`, and other database providers implement it too. In Unit 7, each web page is a class derived from `Page`. In industry, programming against interfaces lets a team test a billing class with a fake payment before the real bank connection exists.

## Summary
- A class defines fields, properties, methods and constructors; `new` creates an object on the heap and gives back a reference.
- Constructors are chained with `: this(…)` in the same class and `: base(…)` to the base class. An object initialiser runs after the constructor.
- Identity is which object, state is its data, and behaviour is its methods. For a class, `==` and `Equals` compare identity unless the class changes them.
- If you override `Equals`, override `GetHashCode` too: equal objects must have equal hash codes.
- A struct is a value type: assignment copies its data. It cannot inherit from a class, but it can implement interfaces.
- Encapsulation combines data with methods and hides the data, so that one class guards its invariants. C# 7.3 has six access levels; start with `private`.
- Overriding needs `virtual` (or `abstract`) and `override`. `new` only hides. `sealed` stops inheritance or further overriding.
- An abstract class shares code among relatives; an interface is a promise that any class can make, and a class can implement many.
- Overloads are chosen by the compiler; overrides are chosen at run time from the object.
- `as` gives `null` on failure, a cast throws, and `is T x` tests and converts in one step.

## Key terms
| Term | Meaning |
|---|---|
| Class | A type you define that describes the data and operations of its objects |
| Object (instance) | One thing created from a class with `new` |
| Constructor | Member that runs at creation and sets a valid starting state |
| Constructor chaining | One constructor calling another with `: this(…)` or `: base(…)` |
| Object initialiser | Values in braces assigned after the constructor has run |
| Identity | What distinguishes one object from every other |
| State | The data an object holds at a given moment |
| Behaviour | What an object can do through its methods |
| Hash code | An `int` that collections use to find an object quickly |
| Struct | A value type you define; assignment copies its data |
| Encapsulation | Combining data with methods and hiding the data |
| Invariant | A rule that must always be true for an object |
| Access modifier | Keyword that says which code may use a type or member |
| Inheritance | Building a derived class from a base class |
| Overriding / hiding | `override` replaces a virtual method; `new` only hides the base method |
| Abstract class | A class that cannot create objects and may have methods without bodies |
| Interface | A named list of members without code that a class promises to supply |
| Polymorphism | One call running different code: by overloading (compile time) or overriding (run time) |

## Practice questions

### Short answer
**Q1.** Define class and object with an example. *[2 marks · Remember]*

**Q2.** What is constructor chaining? Show how it is written in C#. *[2 marks · Understand]*

**Q3.** Differentiate between the identity and the state of an object. *[2 marks · Understand]*

**Q4.** What is the difference between `protected internal` and `private protected`? *[2 marks · Understand]*

**Q5.** What is the use of the keyword `sealed` with a class and with a method? *[2 marks · Remember]*

**Q6.** Write the output of this program and give the reason. *[2 marks · Apply]*

```csharp
// Question 6
using System;
class Bird
{
    public virtual string Move() { return "flies"; }
    public string Name() { return "Bird"; }
}
class Penguin : Bird
{
    public override string Move() { return "swims"; }
    public new string Name() { return "Penguin"; }
}
class Program
{
    static void Main()
    {
        Bird b = new Penguin();
        Console.WriteLine(b.Name() + " " + b.Move());
    }
}
```

**Q7.** `p` is a variable of a struct type. What does `object.ReferenceEquals(p, p)` return, and why? *[2 marks · Analyse]* *(links Unit 2)*

### Medium answer
**Q8.** What is a property? Explain validated, get-only and computed properties with a C# class `Product`. *[5 marks · Apply]*

**Q9.** Differentiate between method overloading and method overriding with examples. *[5 marks · Understand]*

**Q10.** Compare an abstract class with an interface in C# 7.3. When would you choose each? *[5 marks · Analyse]*

**Q11.** Write a console program that takes the length and breadth of a room as command-line arguments, checks them safely, and uses a class `Room` to print the area. Explain how the work is divided between `Main` and `Room`. *[5 marks · Apply]* *(links Unit 3)*

**Q12.** Explain the difference between `==`, `Equals` and `ReferenceEquals` for a class. Why must `GetHashCode` be overridden together with `Equals`? *[5 marks · Analyse]*

### Long answer
**Q13.** What is inheritance? Explain, with a C# program, the use of `base`, the order of constructor calls, method overriding and sealed classes. *[10 marks · Apply]*

**Q14.** What is polymorphism? Explain compile-time and run-time polymorphism. Write a C# program that shows run-time polymorphism through an interface. *[10 marks · Apply]*

**Q15.** *Case study.* A courier company in Itahari has a class `Parcel` with public fields `trackingNo`, `weight` and `type` ("bike" or "van"). (a) Some parcels were saved with a negative weight. (b) The delivery cost is calculated by the same `if (type == "bike") … else …` in three different screens, and a new type, "plane", is planned. (c) A parcel that is scanned twice appears twice in a `HashSet<Parcel>`. (d) A partner company wants to add its own delivery types from its own assembly. Evaluate each problem and design a better solution with C# code. *[10 marks · Create]*

## Answers

### Before you start
1. `int b = a;` copies the value itself. `Student t = s;` copies only the reference, so `s` and `t` lead to the same object.
2. An instance member belongs to each object separately and is used through an object. A static member belongs to the class, has one copy, and is used through the class name.
3. By convention 0 means success and any other number means failure. The batch file or program that started it can then see that something went wrong.

### 4.1 Object and Class definition working
1. The first description becomes `Asha, semester 0, present 2`, because an unset `int` starts at 0. Bikash's line is unchanged: the object initialiser still sets his semester to 3.
2. Constructor B chains to A with semester 1. After both constructors have finished, the object initialiser assigns 3.
3. No. `s3` still leads to the object and is about to be used. The object can be freed only when no reference in use leads to it.

**Your turn:**

```csharp
// Try 4.1
using System;

class Book
{
    private string title;
    public int Copies { get; set; }

    public Book(string title, int copies)
    {
        this.title = title;
        Copies = copies;
    }
    public Book(string title) : this(title, 1) { }

    public string Describe() { return $"{title}: {Copies} copies"; }
}

class Program
{
    static void Main()
    {
        Console.WriteLine(new Book("C Basics").Describe());
        Console.WriteLine(new Book("DBMS", 2) { Copies = 5 }.Describe());
    }
}
```

```text
C Basics: 1 copies
DBMS: 5 copies
```

The second line shows 5, not 2, because the initialiser runs after the constructor.

### 4.2 Understanding Identity, State and Behavior
1. No. `Equals` says only that the two have equal state (the ISBN). They are two copies with different identity, so lending one does not lend the other.
2. Two equal books will usually get different hash codes. The set then looks in different places, never calls `Equals` on the pair, and keeps both copies.
3. (a) A struct: a position is a small value, has no identity, and copying it is natural. (b) A class: an account has identity and changing state. If it were a struct, each assignment would make a separate copy, and a deposit to the copy would not reach the original.

### 4.3 Using encapsulation to combine methods and data in a single class
1. The field is set without the check in the property. `new BankAccount("S-102", "")` would succeed and create an account with a blank owner, so the invariant is broken from the start. The name would also not be trimmed.
2. `protected` and `protected internal`. With `protected`, only derived classes see the helper, in any assembly. With `protected internal`, all classes in the library's own assembly see it as well.
3. The count must agree with the deposits really made. With a public `set`, any code could change it to a false number. With `private set`, only `Deposit` changes it.

**Your turn:**

```csharp
// Try 4.3
using System;

class WaterTank
{
    public int Capacity { get; }
    public int Litres { get; private set; }
    public bool IsFull => Litres == Capacity;

    public WaterTank(int capacity)
    {
        if (capacity <= 0)
            throw new ArgumentException("Capacity must be more than 0");
        Capacity = capacity;
    }

    public bool Fill(int litres)
    {
        if (litres <= 0 || litres > Capacity - Litres) return false;
        Litres += litres;
        return true;
    }
}

class Program
{
    static void Main()
    {
        WaterTank tank = new WaterTank(1000);
        Console.WriteLine($"Fill 600: {tank.Fill(600)}");
        Console.WriteLine($"Fill 500: {tank.Fill(500)}");
        Console.WriteLine($"Fill 400: {tank.Fill(400)}");
        Console.WriteLine($"{tank.Litres} litres, full: {tank.IsFull}");
    }
}
```

```text
Fill 600: True
Fill 500: False
Fill 400: True
1000 litres, full: True
```

After the first call the free space is $1000 - 600 = 400$, so 500 is refused and 400 fits exactly.

### 4.4 Inheritance and Polymorphism with interface
1. Without `: base(name)`, the compiler tries to call `Person()` with no arguments. `Person` has written its own constructor, so no default constructor exists.
2. It returns "Basic phone", because `Kind` is not virtual and the variable's type is `Phone`. Mark `Kind` as `virtual` in `Phone` and replace `new` with `override` in `SmartPhone`.
3. An interface, for example `IExportable`. The two classes are not close relatives and share no code; they only share an ability. An interface also leaves each free to have its own base class.
4. The first case would accept every `int`, so the second could never run. The compiler reports an error.

**Your turn:**

```csharp
// Try 4.4
using System;

interface IFare { int Fare(int km); }

class Bus : IFare
{
    public int Fare(int km) { return 4 * km; }
}

class Taxi : IFare
{
    public int Fare(int km) { return 50 + 40 * km; }
}

class Program
{
    static void Main()
    {
        IFare[] rides = { new Bus(), new Taxi() };
        int total = 0;
        foreach (IFare ride in rides)
        {
            int fare = ride.Fare(10);
            Console.WriteLine($"Rs. {fare}");
            total += fare;
        }
        Console.WriteLine($"Total Rs. {total}");
    }
}
```

```text
Rs. 40
Rs. 450
Total Rs. 490
```

By hand: the bus costs $4 \times 10 = 40$, the taxi $50 + 40 \times 10 = 450$, and $40 + 450 = 490$.

### Practice questions
**Q1.** A class is a type defined by the programmer. It describes the data (fields) and the operations (methods and properties) of its objects. An object is one instance created from a class with `new`; it has its own copy of the instance fields. For example, `Student` is a class with a name and a semester, and `new Student("Asha", 8)` creates one object that stores Asha's data.

**Q2.** Constructor chaining means that one constructor calls another constructor before its own body runs. The set-up code is then written only once. In C#, `: this(…)` calls a constructor of the same class and `: base(…)` calls one of the base class. Example: `public Student(string name) : this(name, 1) { }` calls the constructor with two parameters and gives 1 as the semester.

**Q3.** Identity is what distinguishes one object from all others, even from an object with equal data. In C# it is seen through the reference and does not change during the object's life. State is the data the object holds at a given moment, and it can change. Two copies of one library book have equal state (the same ISBN) but different identity. `object.ReferenceEquals` compares identity.

**Q4.** Both combine `protected` and `internal`. `protected internal` means protected *or* internal: the member can be used by any code in the same assembly, and also by derived classes in other assemblies. `private protected` (C# 7.2 and later) means protected *and* internal: it can be used in its own class and only by derived classes that are in the same assembly. It is the narrower of the two.

**Q5.** A `sealed` class cannot be a base class, so nobody can change its behaviour by inheritance; `string` is an example. A method marked `sealed override` is an override that classes further down cannot override again. The class itself may still have derived classes. Sealing is used when a changed version of the class or method would break its rules, for example a class that checks payments.

**Q6.** Output: `Bird swims`. The variable `b` has the type `Bird`, and the object is a `Penguin`. `Name()` is not virtual; `new` in `Penguin` only hides it, so the compiler chooses `Bird.Name()` from the type of the variable. `Move()` is virtual and is overridden, so at run time the CLR looks at the object and runs `Penguin.Move()`.

**Q7.** It returns `False`. The parameters of `ReferenceEquals` have the type `object`, so a struct, which is a value type, must be boxed. Boxing copies the value into a new object on the heap. It happens once for each argument, so the method gets references to two different boxes, even though both came from `p`. For structs, compare the values with `Equals`.

**Q8.** Marking points:

- Definition of a property with `get` and `set` (1 mark)
- Validated property with the use of `value` (1 mark)
- Get-only and computed properties (1 mark)
- Correct class and its use (2 marks)

Model answer: A **property** is a member that is used like a field but runs code. Its `get` part runs when the property is read, and its `set` part runs when it is assigned. Inside `set`, the keyword `value` is the assigned value. A property lets a class keep its field private and still give controlled access to it.

- A **validated property** checks `value` and refuses a bad one, usually with an exception.
- A **get-only property**, `{ get; }`, can be assigned only in a constructor or with an initial value. It suits data that must not change, such as a code.
- A **computed property** stores nothing. It works out its result at each read, so it always agrees with the other data.

```csharp
// Answer 8
using System;

class Product
{
    private int price;

    public string Code { get; }                   // get-only
    public int Quantity { get; set; }             // auto-property
    public int Total => price * Quantity;         // computed

    public int Price                              // validated
    {
        get { return price; }
        set
        {
            if (value <= 0)
                throw new ArgumentException("Price must be more than 0");
            price = value;
        }
    }

    public Product(string code, int price)
    {
        Code = code;
        Price = price;
    }
}

class Program
{
    static void Main()
    {
        Product p = new Product("T-01", 25) { Quantity = 4 };
        Console.WriteLine($"{p.Code}: Rs. {p.Total}");
        try { p.Price = -5; }
        catch (ArgumentException ex) { Console.WriteLine(ex.Message); }
    }
}
```

```text
T-01: Rs. 100
Price must be more than 0
```

The total is $25 \times 4 = 100$. The price of −5 is refused, so the old price stays. `p.Code = "X"` would not compile. The constructor assigns `Price`, not `price`, so a new product is checked as well. The user of the class writes simple code, `p.Price = 30`, and the rule is still applied every time.

**Q9.** Marking points:

- Definition of each (1 mark)
- At least three differences (2 marks)
- Correct example of each (2 marks)

Model answer: **Overloading** means that several methods have the same name but different parameter lists. The compiler chooses one from the types of the arguments, so it is compile-time polymorphism. **Overriding** means that a derived class replaces a virtual method of its base class. The CLR chooses the version at run time from the type of the object, so it is run-time polymorphism.

| Criterion | Overloading | Overriding |
|---|---|---|
| Place | Usually the same class | Base and derived class |
| Parameters | Must differ | Must be the same |
| Keywords | None | `virtual` or `abstract`, and `override` |
| Decided | At compile time | At run time |

```csharp
// Answer 9
using System;

class Printer
{
    public void Print(int n) { Console.WriteLine("Number " + n); }
    public void Print(string s) { Console.WriteLine("Text " + s); }   // overload
    public virtual string Speed() { return "slow"; }
}

class LaserPrinter : Printer
{
    public override string Speed() { return "fast"; }                 // override
}

class Program
{
    static void Main()
    {
        Printer p = new LaserPrinter();
        p.Print(5);
        p.Print("bill");
        Console.WriteLine(p.Speed());
    }
}
```

```text
Number 5
Text bill
fast
```

The two `Print` calls differ in the argument type, and the compiler picks the matching method. In `p.Speed()` the variable has the type `Printer`, but the object is a `LaserPrinter`, so "fast" is printed.

Overloading gives the caller one easy name for similar work on different data; `Console.WriteLine` is overloaded in this way. Overriding lets a derived class change behaviour while the calling code stays the same. Two overloads may not differ only in return type, because the arguments would not tell the compiler which one to use. If `override` is left out, the method only hides the base method, and `p.Speed()` would print "slow".

**Q10.** Marking points:

- What each one is (1 mark)
- At least four differences (2 marks)
- When to choose each, with an example (2 marks)

Model answer: An **abstract class** is a class from which no object can be created. It exists to be inherited and may mix finished methods with abstract methods that have no body. An **interface** is a named list of members without code. A class that implements it promises to supply them. Through either one, a variable can refer to objects of many classes, so both support run-time polymorphism.

| Criterion | Abstract class | Interface (C# 7.3) |
|---|---|---|
| Method bodies | Allowed | Not allowed |
| Fields, constructors | Allowed | Not allowed |
| Access modifiers | Any | None; members are public |
| Number per class | One | Many |
| Used by a struct | No | Yes |

**Choose an abstract class** when the classes are close relatives and share code or data. In a canteen program, wallet and card payments both add a charge and print a line. An abstract class `OnlinePayment` writes this once in `Pay` and leaves only `Charge` abstract. A correction in `Pay` then reaches both classes.

**Choose an interface** when classes that are not related must offer the same ability, or when a class already has a base class. Cash has no charge and shares no code with the others, but the checkout must call `Pay` on it too. So all three kinds are used through the interface `IPayment`. Only the wallet can give money back, so it implements a second interface, `IRefundable`.

The two are often used together, as here: the interface is what the rest of the program sees, and the abstract class saves work for some of the classes behind it.

**Q11.** Marking points:

- Number of arguments checked (1 mark)
- Safe conversion with `TryParse` and an exit code (1 mark)
- Class `Room` with data and an area member (2 marks)
- Division of work explained (1 mark)

Model answer:

```csharp
// Answer 11
using System;

class Room
{
    public int Length { get; }
    public int Breadth { get; }
    public long Area => (long)Length * Breadth;   // long: no overflow

    public Room(int length, int breadth)
    {
        if (length <= 0 || breadth <= 0)
            throw new ArgumentException("Sides must be more than 0");
        Length = length;
        Breadth = breadth;
    }
}

class Program
{
    static int Main(string[] args)
    {
        int length, breadth;
        if (args.Length != 2
            || !int.TryParse(args[0], out length)
            || !int.TryParse(args[1], out breadth))
        {
            Console.WriteLine("Usage: RoomArea.exe <length> <breadth>");
            return 1;
        }
        try
        {
            Room room = new Room(length, breadth);
            Console.WriteLine($"Area: {room.Area} square feet");
            return 0;
        }
        catch (ArgumentException ex)
        {
            Console.WriteLine(ex.Message);
            return 2;
        }
    }
}
```

With the arguments `12 10` the program prints:

```text
Area: 120 square feet
```

With `12 ten` it prints the usage line and returns 1. With `12 -3` it prints "Sides must be more than 0" and returns 2.

**`Main` deals with the outside world.** It checks that there are two arguments and converts them with `int.TryParse`, which returns `false` for text such as "ten" and does not throw an exception. It prints messages and returns an exit code: 0 for success and another number for failure. The number of arguments is tested first, so `args[1]` is never read when it does not exist.

**`Room` deals with the rules of a room.** It keeps its two sides together, refuses a side that is zero or negative, and calculates the area. Its properties are get-only, so a valid room stays valid. It never reads arguments and never prints.

Because of this division, the same `Room` class can be used later by a Windows Forms program, where the numbers come from text boxes. Only the code around it changes. This is encapsulation: the data and the rule are in one class, and each user of the class gets the same check.

**Q12.** Marking points:

- Identity and state (1 mark)
- Behaviour of each of the three comparisons (2 marks)
- The hash code rule and its reason (1 mark)
- Example (1 mark)

Model answer: Comparing two objects can mean two things: "Are they one object?" (identity) or "Do they hold equal data?" (state).

- **`object.ReferenceEquals(a, b)`** always tests identity. It is true only if both references lead to the same object.
- **`a == b`** also tests identity for a class, unless the class defines its own `==`. `string` defines it to compare the text.
- **`a.Equals(b)`** is a virtual method inherited from `object`. It tests identity until the class overrides it. A class overrides it to say what "equal state" means, for example "same ISBN" for a book.

```csharp
// Answer 12
using System;
using System.Collections.Generic;

class Course
{
    private readonly int id;                       // readonly: only a constructor sets it
    public Course(int id) { this.id = id; }

    public override bool Equals(object obj)
    {
        return obj is Course c && c.id == id;
    }
    public override int GetHashCode() { return id; }
}

class Program
{
    static void Main()
    {
        Course a = new Course(478), b = new Course(478);
        Console.WriteLine($"{object.ReferenceEquals(a, b)} {a == b} {a.Equals(b)}");
        var set = new HashSet<Course> { a, b };
        Console.WriteLine(set.Count);
    }
}
```

```text
False False True
1
```

The two variables lead to two objects, so the first two results are false. The ids are equal, so `Equals` is true.

**Why `GetHashCode` too?** A collection such as `HashSet<T>` first uses the hash code to decide where to look, and calls `Equals` only on objects it finds there. So equal objects must have equal hash codes. If only `Equals` is overridden, `a` and `b` will usually have different hash codes. The set then does not see that they are equal and keeps both, and a search for an equal object may fail. The compiler gives a warning. The reverse is not needed: two different objects may share a hash code, because `Equals` makes the final decision. The hash code should use a value that does not change, as `id` here.

**Q13.** Marking points:

- Definition, syntax, "is a", single base class (2 marks)
- `base` in constructors and methods (2 marks)
- Constructor order (1 mark)
- `virtual`/`override`, with the difference from `new` (2 marks)
- `sealed` (1 mark)
- Correct program with output (2 marks)

Model answer: **Inheritance** builds a new class, the derived class, from an existing base class. The derived class has the members of the base class and can add or change some. It is used for an "is a" relation: a manager *is an* employee. Common code is then written once, in the base class. In C# the base class follows a colon, as in `class Manager : Employee`. A class has only one direct base class, but it may implement many interfaces.

```csharp
// Answer 13
using System;

class Employee
{
    public string Name { get; }
    protected int BasicPay { get; }

    public Employee(string name, int basicPay)
    {
        Name = name;
        BasicPay = basicPay;
        Console.WriteLine("Employee constructor");
    }

    public virtual int Salary() { return BasicPay; }
}

sealed class Manager : Employee
{
    private int allowance;

    public Manager(string name, int basicPay, int allowance)
        : base(name, basicPay)
    {
        this.allowance = allowance;
        Console.WriteLine("Manager constructor");
    }

    public override int Salary() { return base.Salary() + allowance; }
}

class Program
{
    static void Main()
    {
        Employee[] staff =
        {
            new Employee("Ramesh", 30000),
            new Manager("Sita", 50000, 8000)
        };
        foreach (Employee e in staff)
            Console.WriteLine($"{e.Name}: {e.Salary()}");
    }
}
```

```text
Employee constructor
Employee constructor
Manager constructor
Ramesh: 30000
Sita: 58000
```

**Use of `base`.** The keyword has two uses. In a constructor, `: base(name, basicPay)` passes values to the constructor of the base class. Constructors are not inherited, so this call is needed here: `Employee` has no constructor without parameters, and without the call the program does not compile. In a method, `base.Salary()` runs the version of the base class. `Manager` reuses it and adds the allowance: $50000 + 8000 = 58000$. If the rule for basic pay changes later, only `Employee` is edited.

**Order of constructors.** The body of the base constructor runs before the body of the derived constructor. The output shows this for Sita: first "Employee constructor", then "Manager constructor". The order is sensible, because the derived part may need the base part to be ready.

**Overriding.** The base class marks `Salary` as `virtual`, which permits replacement. The derived class writes `override` with the same name, parameters and return type. In the loop, the variable `e` always has the type `Employee`, but the CLR looks at the object and runs the correct version. This is run-time polymorphism. If `Manager` wrote `new` in place of `override`, it would only hide the base method, and `e.Salary()` would give 50000 for Sita, which is a wrong salary. If it wrote neither keyword, the compiler would hide the method and give a warning. In Java, methods can normally be overridden without a keyword; in C# both sides must say so.

**Access.** `BasicPay` is `protected`, so `Manager` can read it but `Main` cannot.

**Sealed classes.** `Manager` is `sealed`, so no class can derive from it and change how the salary is calculated. A single method can also be closed with `sealed override`, while its class stays open. `string` is a sealed class in the library.

**Conclusion.** Inheritance saves repeated code and gives a common base type. It should be used only when "is a" is true. An employee *has* an address, so an address should be a property and not a base class.

**Q14.** Marking points:

- Definition of polymorphism (1 mark)
- Compile-time polymorphism with an example (2 marks)
- Run-time polymorphism: conditions and how the CLR chooses (2 marks)
- Correct program with interface and output (4 marks)
- Advantage (1 mark)

Model answer: **Polymorphism** means "many forms": one call can run different code, depending on the types involved. C# has two kinds.

**Compile-time polymorphism** is method overloading. Several methods have the same name but differ in the number, type or order of their parameters. The compiler looks at the types of the arguments and chooses one before the program runs. In the program below, `Report(int)` and `Report(string)` are overloads. The return type alone cannot separate two overloads.

**Run-time polymorphism** is a choice made while the program runs. A variable of a base class or interface type refers to an object of some class behind it. When a virtual or interface method is called, the CLR looks at the real object and runs its version. It can be reached in two ways: with `virtual` or `abstract` methods and `override`, or with an interface.

An **interface** is a list of members without code. Each class that implements it supplies its own code, so the classes need not be related.

```csharp
// Answer 14
using System;

interface IShape
{
    string Name { get; }
    double Area();
}

class Square : IShape
{
    private double side;
    public Square(double side) { this.side = side; }
    public string Name => "Square";
    public double Area() { return side * side; }
}

class Triangle : IShape
{
    private double width, height;
    public Triangle(double width, double height)
    {
        this.width = width;
        this.height = height;
    }
    public string Name => "Triangle";
    public double Area() { return width * height / 2; }
}

class Program
{
    static void Report(string text) { Console.WriteLine("== " + text + " =="); }
    static void Report(int count) { Console.WriteLine("Shapes: " + count); }

    static void Main()
    {
        Report("Plots");                        // overloads: compile time
        IShape[] shapes = { new Square(4), new Triangle(6, 5) };
        double total = 0;
        foreach (IShape s in shapes)
        {
            double area = s.Area();             // object decides: run time
            Console.WriteLine(s.Name + ": " + area);
            total += area;
        }
        Console.WriteLine("Total: " + total);
        Report(shapes.Length);
    }
}
```

```text
== Plots ==
Square: 16
Triangle: 15
Total: 31
Shapes: 2
```

**Explanation.**

1. `IShape` says what every shape must offer: a name and an area. It does not say how the area is found.
2. `Square` and `Triangle` implement it with different formulas: $4 \times 4 = 16$ and $6 \times 5 / 2 = 15$. The methods are `public`, and no `override` is written.
3. The array has the type `IShape[]`, so it can hold objects of both classes.
4. The call `s.Area()` is written once. In the first pass `s` refers to a `Square`, so the CLR runs `Square.Area()`. In the second pass it runs `Triangle.Area()`. The total is $16 + 15 = 31$.
5. The two calls to `Report` show the other kind. A string argument selects one method and an `int` argument selects the other, and this was fixed by the compiler.

| Criterion | Compile-time | Run-time |
|---|---|---|
| Method | Overloading | Overriding or implementing an interface |
| Decided by | Compiler | CLR |
| Based on | Types of the arguments | Type of the object |

**Advantage.** `Main` contains no test such as "if this is a square". To add a circle, the programmer writes one new class that implements `IShape` and puts an object in the array. The loop is not changed, so tested code stays safe. The same idea lets one checkout method accept cash, wallet and card payments through an interface `IPayment`.

**Q15.** Marking points:

- (a) Encapsulation: private data, checked in one place (2 marks)
- (b) Interface and polymorphism in place of repeated `if` (3 marks)
- (c) `Equals` and `GetHashCode` on the tracking number (2 marks)
- (d) Public interface, suitable access modifiers (1 mark)
- Correct code that works together (2 marks)

Model answer:

**(a) Negative weight.** The fields are public, so any screen can store any value. The invariant "the weight is more than 0" is guarded nowhere. *Correction:* give `Parcel` get-only properties and check the weight in the constructor. A wrong parcel then cannot be created, and a correct one cannot be spoiled later. This is encapsulation.

**(b) Repeated `if` on the type.** The cost rule exists in three copies. When "plane" is added, all three must be edited, and if one is forgotten, two screens show different prices. A spelling mistake such as "Bike" would also be charged as a van. *Correction:* define an interface `IDelivery` with a method `Cost`. Each kind of delivery is a class with its own rule. A parcel holds a reference to an `IDelivery`, and the screens only call `parcel.Cost()`. The CLR runs the version of the object. This is run-time polymorphism.

**(c) Duplicate parcels.** The second scan creates a second object with the same tracking number. The inherited `Equals` compares identity, so the set sees two different objects. *Correction:* a parcel is equal to another if the tracking numbers are equal. Override `Equals`, and override `GetHashCode` from the same number, because the set uses the hash code first. The number is get-only, so the hash code cannot change while the parcel is in the set.

**(d) Partner company.** Its code is in another assembly, so `IDelivery` must be `public`. With `internal`, the partner could not see it. The partner then writes its own class, and our code is neither changed nor shown.

```csharp
// Answer 15
using System;
using System.Collections.Generic;

public interface IDelivery
{
    int Cost(int weightKg);
}

public class BikeDelivery : IDelivery
{
    public int Cost(int weightKg) { return 100; }
}

public class VanDelivery : IDelivery
{
    public int Cost(int weightKg) { return 50 + 10 * weightKg; }
}

public class PlaneDelivery : IDelivery               // new type: one new class
{
    public int Cost(int weightKg) { return 200 * weightKg; }
}

public sealed class Parcel
{
    public string TrackingNo { get; }
    public int WeightKg { get; }
    private IDelivery delivery;

    public Parcel(string trackingNo, int weightKg, IDelivery delivery)
    {
        if (string.IsNullOrWhiteSpace(trackingNo))
            throw new ArgumentException("Tracking number is required");
        if (weightKg <= 0)
            throw new ArgumentException("Weight must be more than 0");
        if (delivery == null)
            throw new ArgumentNullException("delivery");
        TrackingNo = trackingNo;
        WeightKg = weightKg;
        this.delivery = delivery;
    }

    public int Cost() { return delivery.Cost(WeightKg); }

    public override bool Equals(object obj)
    {
        return obj is Parcel p && p.TrackingNo == TrackingNo;
    }
    public override int GetHashCode() { return TrackingNo.GetHashCode(); }
}

class Program
{
    static void Main()
    {
        var parcels = new HashSet<Parcel>();
        parcels.Add(new Parcel("IT-1", 3, new BikeDelivery()));
        parcels.Add(new Parcel("IT-2", 3, new VanDelivery()));
        parcels.Add(new Parcel("IT-3", 3, new PlaneDelivery()));
        bool added = parcels.Add(new Parcel("IT-1", 3, new BikeDelivery()));
        Console.WriteLine($"Second scan added: {added}");

        int total = 0;
        foreach (Parcel p in parcels) total += p.Cost();
        Console.WriteLine($"{parcels.Count} parcels, Rs. {total}");

        try { new Parcel("IT-4", -2, new VanDelivery()); }
        catch (ArgumentException ex) { Console.WriteLine(ex.Message); }
    }
}
```

```text
Second scan added: False
3 parcels, Rs. 780
Weight must be more than 0
```

For 3 kg, the bike costs 100, the van $50 + 10 \times 3 = 80$ and the plane $200 \times 3 = 600$. The total is $100 + 80 + 600 = 780$.

**Why an interface and not an abstract class?** The delivery types share no code, and a partner's class may already have a base class. If some types later share code, such as a fuel charge, an abstract class can be added that implements `IDelivery`, and `Parcel` will not change.

**Conclusion.** Each rule now has one home: the weight in `Parcel`, and each price in its own delivery class. New types are added by writing new code, not by editing three old screens.

## Further reading
- Evangelos Petroutsos, *Mastering Visual Basic .NET* (BPB Publications): building classes, properties and inheritance from the VB.NET side (Sections 4.1, 4.3 and 4.4).
- Jose Mojica, *C# & VB.NET Conversion Pocket Reference* (O'Reilly Media): the matching C# and VB.NET keywords for classes, inheritance and interfaces (Sections 4.3 and 4.4).
