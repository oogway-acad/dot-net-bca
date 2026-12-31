# Unit 4: Essentials of Object-Oriented Programming — Summary

## Big ideas

- A class defines fields, properties, methods and constructors; `new` creates an object on the heap and gives back a reference. Chain constructors with `: this(…)` and `: base(…)`; an object initialiser runs after the constructor.
- Identity is which object, state is its data, behaviour is its methods. For a class, `==` and `Equals` compare identity until the class changes them; override `Equals` and `GetHashCode` together.
- A struct is a value type: assignment copies its data. Use it for small values that do not change; use a class for things with identity or changing state.
- Encapsulation: keep data private and offer operations that check their input, so an object, once valid, stays valid. Six access levels; start at `private`. `protected internal` = protected **or** internal; `private protected` = protected **and** internal.
- Write code against an interface and let each object bring its own behaviour: overloads are chosen at compile time from argument types, overrides at run time from the object. `(T)x` throws on failure, `x as T` gives `null`, `x is T t` tests and converts.

## Key terms

| Term | Meaning |
|------------------------|--------------------------------------------------------------|
| Class / object | type you define / one instance created from it with `new` |
| Constructor | member that runs at creation and sets a valid starting state |
| Object initialiser | values in braces assigned after the constructor has run |
| Identity / state | what distinguishes one object / the data it holds now |
| Hash code | `int` that collections use to find an object quickly |
| Struct | value type you define; assignment copies its data |
| Encapsulation | combining data with methods and hiding the data |
| Invariant | rule that must always be true for an object |
| Access modifier | keyword that says which code may use a type or member |
| Overriding / hiding | `override` replaces a virtual method; `new` only hides it |
| Abstract class | class that cannot create objects; may have methods without bodies |
| Interface | named list of members without code that a class promises to supply |

## Algorithms and code at a glance

| Task | Code |
|------------------------------|----------------------------------------------------------|
| Chain constructors | `public Student(string name) : this(name, 1) { … }` |
| Equality on data | `public override bool Equals(object obj)` + `public override int GetHashCode()` on a get-only value |
| Validated property | `set { if (string.IsNullOrWhiteSpace(value)) throw …; owner = value.Trim(); }` |
| Derive and override | `class Student : Person`, `: base(name)`, `public override string Describe()` |
| Shared code, one step differs | `abstract class OnlinePayment : IPayment` with `protected abstract int Charge(int amount);` |
| Polymorphic checkout | `foreach (IPayment p in payments) Checkout(p, 1500);` and `if (payment is IRefundable r) r.Refund(100);` |

Results to remember: Listing 4.1 prints "Created Bikash" before "New admission"; Listing 4.2 gives `Book: == False, Equals True` and set sizes 2 and 1; Listing 4.8 prints Cash 1500, Wallet 1510, refund 100, Card 1530 (1500 + 1500 × 2 / 100).

## Mistakes to avoid

- "Every class has a constructor without parameters." Only if you write no constructor at all.
- "Two objects with the same data are `==`." Not for your own class: `==` asks "same object?" Use `Equals`, and override it.
- Overriding `Equals` without `GetHashCode`: a `HashSet` keeps both "equal" objects.
- "Private fields with public `get` and `set` for everything is encapsulation." If `set` accepts any value, the field is as open as a public one.
- "Same name in the derived class means override." Without `virtual` and `override` the method is only hidden (warnings CS0108, CS0114).

## Exam checklist

- I can define class, object, constructor chaining, identity and state, and the two long access modifiers. *(2 marks)*
- I can write the output of a `virtual` / `override` / `new` program and give the reason. *(2 marks)*
- I can write a class with validated, get-only and computed properties, and explain `==`, `Equals`, `ReferenceEquals` and `GetHashCode`. *(5 marks)*
- I can compare overloading with overriding, and an abstract class with an interface. *(5 marks)*
- I can explain inheritance (`base`, constructor order, overriding, `sealed`) or interface polymorphism in a full program, and redesign a faulty class. *(10 marks)*
