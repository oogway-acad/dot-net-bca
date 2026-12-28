"""Verify every program, compiler claim and number in Unit 4.

Each C#/VB.NET program is taken from unit-04.md itself, compiled by the SDK's own
compilers (C# at LangVersion 7.3) against the .NET Framework 4.8 reference
assemblies when they are in the NuGet cache, run on modern .NET, and its output
compared with the ```text block that follows it. Compiler errors and warnings
named in the notes are provoked by editing the printed listings. The expected
codes, outputs and numbers are read from the sentences of the notes.

Not covered: Visual Studio itself and a run on the real .NET Framework.
Needs `dotnet` on PATH.
"""
import json
import os
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

MD = (Path(__file__).parent / "unit-04.md").read_text(encoding="utf-8")
BLOCKS = re.findall(r"^```(\w+)\n(.*?)^```", MD, re.S | re.M)
ENV = dict(os.environ, DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_NOLOGO="1",
           DOTNET_SYSTEM_GLOBALIZATION_INVARIANT="1")


def noted(pattern):
    """Read one value from the notes; the sentence must occur exactly once."""
    hits = re.findall(pattern, MD)
    assert len(hits) == 1, f"{len(hits)} places match {pattern!r}"
    return hits[0]


def said(text, want="error"):
    """The notes must contain this sentence; return what the compiler must report."""
    assert text in MD, f"not in the notes: {text}"
    return want


def sh(*args, cwd=None):
    return subprocess.run([str(a) for a in args], cwd=cwd, capture_output=True,
                          encoding="utf-8", timeout=100, env=ENV)


ver, base = re.findall(r"^(\S+) \[(.*)\]", sh("dotnet", "--list-sdks").stdout, re.M)[-1]
ROSLYN = Path(base) / ver / "Roslyn" / "bincore"
TFM = ".".join(ver.split(".")[:2])
runtime = re.findall(rf"^Microsoft\.NETCore\.App ({re.escape(TFM)}\S*)",
                     sh("dotnet", "--list-runtimes").stdout, re.M)[-1]
nuget = Path(os.environ.get("NUGET_PACKAGES", Path.home() / ".nuget" / "packages"))
net48 = sorted(nuget.glob("microsoft.netframework.referenceassemblies.net48/*/build/.NETFramework/v4.8"))
if net48:
    REFS = [net48[-1] / f"{n}.dll" for n in ("mscorlib", "System", "System.Core", "Microsoft.VisualBasic")]
else:
    REFS = sorted((Path(base).parent / "packs" / "Microsoft.NETCore.App.Ref").glob(f"{TFM}*/ref/net*/*.dll"))
VBRUNTIME = next(r for r in REFS if r.name in ("Microsoft.VisualBasic.dll", "Microsoft.VisualBasic.Core.dll"))


def compile_(tmp, name, code, lang="csharp", *opts):
    """Compile to name.dll/.exe; return (exit code, compiler text)."""
    ext = "vb" if lang == "vb" else "cs"
    (tmp / f"{name}.{ext}").write_text(code, encoding="utf-8")
    refs = [f"/r:{r}" for r in REFS]
    if lang == "vb":
        args = [ROSLYN / "vbc.dll", "/nologo", "/noconfig", "/nostdlib", "/optionstrict+",
                f"/sdkpath:{REFS[0].parent}", f"/vbruntime:{VBRUNTIME}", *refs]
    else:
        args = [ROSLYN / "csc.dll", "/nologo", "/noconfig", "/nostdlib", "/langversion:7.3", *refs]
    p = sh("dotnet", "exec", *args, "/shared", "/keepalive:20", f"/out:{name}.exe", *opts, f"{name}.{ext}", cwd=tmp)
    return p.returncode, p.stdout


def run(tmp, name, *args):
    p = sh("dotnet", "exec", "--runtimeconfig", tmp / "rc.json", tmp / f"{name}.exe", *args, cwd=tmp)
    assert not p.stderr, p.stderr
    return p.returncode, p.stdout


def main():
    programs = {}                                  # label -> (lang, code, expected)
    for i, (lang, code) in enumerate(BLOCKS):
        if lang not in ("csharp", "vb"):
            continue
        label = re.match(r"(?://|') (.*)\n", code)[1]
        nxt_lang, nxt = BLOCKS[i + 1]
        if label == "Question 6":
            nxt = re.search(r"\*\*Q6\.\*\* Output: `(.*?)`", MD)[1] + "\n"
        else:
            assert nxt_lang == "text", f"{label}: no output block"
        assert label not in programs, label
        programs[label] = (lang, code, nxt)
    assert [f"Listing 4.{n}" in programs for n in range(1, 11)] == [True] * 10
    assert len(programs) == 21, len(programs)      # 10 listings, 3 tries, Q6, 7 answers

    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        (tmp / "rc.json").write_text(json.dumps({"runtimeOptions": {"tfm": f"net{TFM}", "framework": {
            "name": "Microsoft.NETCore.App", "version": runtime}}}))

        def check(item):
            label, (lang, code, want) = item
            name = re.sub(r"\W", "_", label)
            rc, log = compile_(tmp, name, code, lang)
            assert rc == 0 and "warning" not in log, f"{label}\n{log}"
            _, got = run(tmp, name, *(["12", "10"] if label == "Answer 11" else []))
            assert got == want, f"{label}\n--- notes\n{want}--- real\n{got}"
            return label

        with ThreadPoolExecutor(4) as ex:
            print("ok  output:", ", ".join(ex.map(check, programs.items())))

        a11 = "Answer_11"
        usage = "Usage: RoomArea.exe <length> <breadth>\n"
        bad = int(noted(r"With `12 ten` it prints the usage line and returns (\d+)"))
        msg, rc = noted(r'With `12 -3` it prints "(.*?)" and returns (\d+)')
        assert run(tmp, a11, "12", "ten") == run(tmp, a11, "12") == (bad, usage)
        assert run(tmp, a11, "12", "-3") == (int(rc), msg + "\n")
        assert run(tmp, a11, "100000", "100000")[1] == "Area: 10000000000 square feet\n"
        print("ok  Answer 11 with bad arguments")

        def edited(label, *pairs):
            code = programs[label][1]
            for old, new in pairs:
                assert code.count(old) == 1, (label, old, code.count(old))
                code = code.replace(old, new)
            return code

        # codes that must appear after an edit of a printed listing
        acc = "acc.Deposit(2000m);"
        rows = re.findall(r"^\| `(acc\.[^`]*)` \| (CS\d+) \|", MD, re.M)
        assert len(rows) == 3
        probes = [(edited("Listing 4.4", (acc, acc + s)), c) for s, c in rows]
        s3 = "Student s3 = s1; "
        point = "PointC d = c; "
        probes += [
            (edited("Listing 4.1", (s3, s3 + "new Student();")), said("so `new Student()` does not compile")),
            (edited("Listing 4.2", ("public override int GetHashCode() { return Isbn.GetHashCode(); }", "")), said("forgets `GetHashCode`. The compiler warns", "CS0659")),
            (edited("Listing 4.3", (point, point + "Console.WriteLine(a == b);")), said("| `==` if you do nothing | Does not compile |", "CS0019")),
            (edited("Listing 4.3", (point, point + "PointS z = null;")), said("| Can be `null` | No | Yes |", "CS0037")),
            (edited("Listing 4.3", ("struct PointS {", "struct PointS { public PointS() { X = 1; }")), said("you cannot write your own in C# 7.3")),
            (edited("Listing 4.3", ("struct PointS", "struct PointS : PointC")), said("Cannot have a base class or derived types")),
            (edited("Listing 4.5", (" : base(name)\n", "\n")), said("reports an error if there is none", "CS7036")),
            (edited("Listing 4.5", ("class Program", "class X : Intern { }\n class Program")), said("`sealed class Intern` cannot have derived classes", "CS0509")),
            (edited("Listing 4.6", ("public new string Kind", "public string Kind")), noted(r"Read the warnings: (CS\d+) and CS\d+ report")),
            (edited("Listing 4.6", ("public override string Ring", "public string Ring")), noted(r"Read the warnings: CS\d+ and (CS\d+) report")),
            (edited("Listing 4.6", ("public new string Kind", "public override string Kind")), "CS0506"),
            (edited("Listing 4.7", ("// n.Send();", "n.Send(); //")), noted(r"// error (CS\d+): Notice has no public Send")),
            (edited("Listing 4.8", ("interface IPayment { void Pay(int amount); }",
                                    "interface IPayment { void Pay(int amount) { } }")), said("| Code in methods | Yes, along with abstract methods | None |")),
            (edited("Listing 4.8", ("interface IPayment { void", "interface IPayment { public void")), said("| Access modifiers on members | Any | Not allowed; always public |")),
            (edited("Listing 4.8", ("new CashPayment(),", 'new OnlinePayment("x"),')), said("a class from which you cannot create objects", "CS0144")),
            (edited("Listing 4.8", ("protected override int Charge(int amount) { return 10; }", "")), said("A derived class that is not abstract must have an override for it", "CS0534")),
            (edited("Listing 4.9", ("static void Show(object o)", "static int Show(int q) { return 1; } static void Show(object o)")), said("a different return type alone is not enough", "CS0111")),
            (edited("Listing 4.9", ("case int n when n < 0: return \"negative number\";\n", ""),
                    ('case int n: return "number " + n;', 'case int n: return ""; case int m when m < 0: return "";')), said("so the second could never run. The compiler reports an error")),
            (edited("Listing 4.9", ("string text = boxed as string;", 'int w = boxed as int; string text = "";')), said("not for plain value types such as `int`", "CS0077")),
            (edited("Answer 8", ("try {", 'p.Code = "X"; try {')), said("`p.Code = \"X\"` would not compile", "CS0200")),
            (edited("Answer 13", ("class Program", "class B : Manager { }\nclass Program")), said("so no class can derive from it", "CS0509")),
            (edited("Answer 13", ("        : base(name, basicPay)\n", "")), said("without the call the program does not compile", "CS7036")),
            (edited("Answer 13", ("{e.Salary()}", "{e.BasicPay}")), said("`Manager` can read it but `Main` cannot", "CS0122")),
            ("sealed class A { } private class B { }", said("can only be `internal` or `public`", "CS1527")),
            ("class A { public virtual void M() { } } class B : A { public sealed override void M() { } }"
             " class C : B { public override void M() { } }", said("stops further overriding below that class", "CS0239")),
        ]

        def probe(item):
            i, (code, want) = item
            _, log = compile_(tmp, f"probe{i}", code, "csharp", *([] if "Main" in code else ["/t:library"]))
            assert want in log, f"probe {i}: wanted {want}, got\n{log or 'clean build'}\n{code}"

        # edits that still compile, with the result the notes state
        variants = [
            (edited("Listing 4.1", ("            Semester = semester;\n", "")),
             noted(r"The first description becomes `(.*?)`") + "\nBikash, semester " + noted(r"still sets his semester to (\d)")),
            (edited("Listing 4.6", ("public string Kind() { return \"Basic", "public virtual string Kind() { return \"Basic"),
                    ("public new string", "public override string")), "Through Phone: Plays a song / " + noted(r'so that it returns "(.*?)"')),
            (edited("Listing 4.7", ("void IEmail.Send()", "public void Send()"),
                    ('void ISms.Send() { Console.WriteLine("Short text by SMS"); }', "")),
             said("both interfaces would share that one method", "Long letter by email\nLong letter by email")),
            (edited("Listing 4.2", ("public override int GetHashCode() { return Isbn.GetHashCode(); }", "")), said("and keeps both copies", "Set sizes: 2 and 2")),
            (edited("Answer 13", ("public override int Salary", "public new int Salary")), "Sita: " + noted(r"`e\.Salary\(\)` would give (\d+) for Sita")),
            (edited("Answer 9", ("public override string Speed", "public new string Speed")), "\n" + noted(r'`p\.Speed\(\)` would print "(.*?)"')),
            ("using System; struct P { public int X; } class Program { static void Main() { P p = new P { X = 1 };"
             " Console.WriteLine(object.ReferenceEquals(p, p)); object o = p;"
             " try { string s = (string)o; } catch (InvalidCastException) { Console.WriteLine(\"cast\"); } } }",
             noted(r"\*\*Q7\.\*\* It returns `(.*?)`") + said("Throws `InvalidCastException`", "\ncast")),
        ]

        def variant(item):
            i, (code, want) = item
            rc, log = compile_(tmp, f"var{i}", code)
            assert rc == 0, log
            assert want in run(tmp, f"var{i}")[1], f"variant {i}: {want}"

        with ThreadPoolExecutor(4) as ex:
            list(ex.map(probe, enumerate(probes)))
            print(f"ok  {len(probes)} compiler errors and warnings")
            list(ex.map(variant, enumerate(variants)))
            print(f"ok  {len(variants)} changed programs")

        # 4.3 access table: 6 modifiers x 5 places, tested with two real assemblies
        table = re.findall(r"^\| `([a-z ]+)` \|((?: (?:Yes|No) \|){5})", MD, re.M)
        assert len(table) == 6
        names = {m: "M" + str(i) for i, (m, _) in enumerate(table)}
        fields = " ".join(f"{m} int {n};" for m, n in names.items())
        assert compile_(tmp, "probe_lib", f"public class A {{ {fields} }}", "csharp", "/t:library")[0] == 0
        for col in range(5):
            use = "int F{n}({p}) {{ return {o}{n}; }}"
            derived = col in (1, 3)
            uses = " ".join(use.format(n=n, p="" if derived or col == 0 else "A a", o="" if derived or col == 0 else "a.")
                            for n in names.values())
            if col == 0:
                code = f"public class A {{ {fields} {uses} }}"
            else:
                code = (f"public class A {{ {fields} }} " if col < 3 else "") + \
                       f"class B{' : A' if derived else ''} {{ {uses} }}"
            _, log = compile_(tmp, f"acc{col}", code, "csharp", "/t:library",
                              *(["/r:probe_lib.exe"] if col >= 3 else []))
            refused = set(re.findall(r"error CS(?:0122|0103|1061): .*\b(M\d)\b", log))
            assert log.count("error") == len(refused), log
            for m, cells in table:
                shown = cells.split("|")[col].strip()
                assert shown == ("No" if names[m] in refused else "Yes"), (m, col, shown)
        print("ok  access modifier table")

    # every $...$ equation in the notes, with the numbers read from the notes
    sums = re.findall(r"\$([^$`{}\n]*=[^$`{}\n]*)\$", MD)
    for s in sums:
        expr = s.replace(r"\times", "*")
        assert re.fullmatch(r"[\d\s*/+=.-]+", expr), s
        assert len({eval(side) for side in expr.split("=")}) == 1, s
    assert len(sums) == 15, sums

    # results repeated in prose must agree with the checked output blocks
    def out(label):
        return programs[label][2]
    for label, shown in [
        ("Listing 4.1", "Asha, semester 8, present " + noted(r"Its count is (\d+)\.")),
        ("Listing 4.1", "Bikash, semester " + noted(r"Why does `s2` have semester (\d)")),
        ("Listing 4.6", "Through Phone: Plays a song / " + noted(r'It returns "(.*?)", because `Kind`')),
        ("Try 4.4", "Rs. " + noted(r"the bus costs \$.*?= (\d+)\$")),
        ("Try 4.4", "Rs. " + noted(r"the taxi \$.*?= (\d+)\$")),
        ("Answer 9", "\n" + noted(r'object is a `LaserPrinter`, so "(.*?)"')),
    ]:
        assert shown in out(label), (label, shown)
    bike = int(noted(r"the bike costs (\d+),"))
    assert bike == int(noted(r"Cost\(int weightKg\) \{ return (\d+); \}"))
    codes = set(re.findall(r"CS\d{4}", MD))
    assert codes == {"CS0122", "CS0200", "CS0272", "CS1061", "CS0108", "CS0114"}, codes   # all read above
    print("ok  arithmetic")


if __name__ == "__main__":
    main()
