"""Verify every listing, result and number in Unit 5.

Everything is read from unit-05.md itself.
* Windows: each control table (Control | Name | Properties | Event) is turned into
  the designer half of the next partial class. All form code is then compiled
  together for .NET Framework 4.8 (C# 7.3; the VB.NET box with vbc).
* Logic: every row of a "Call | Result" table is executed and compared.
* Console listings are run and compared with the output printed after them.
* Limits, intervals and connections in the prose are compared with the code, and
  every form that refuses input is checked for the three parts that keep it usable.
* Facts from Microsoft's documentation (event order, timer precision) are compared
  with a list in this script: that guards against typing errors, it is no test.
* Every sum written in the text, and the results shown in the window sketches,
  are recalculated.

Not covered: the windows are compiled, never opened (WinForms needs Windows), so
layout, focus and event order are not tested. Without the net48 reference
assemblies in the NuGet cache the window part is skipped, and the script says so.
"""
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

MD = (Path(__file__).parent / "unit-05.md").read_text(encoding="utf-8")
ENV = dict(os.environ, DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_NOLOGO="1",
           DOTNET_SYSTEM_GLOBALIZATION_INVARIANT="1")
# what Visual Studio writes at the top of a new form file
USINGS = "".join(f"using System{n};\n" for n in
                 ("", ".Collections.Generic", ".ComponentModel", ".Drawing", ".Linq", ".Text", ".Windows.Forms"))
# names the answers mention but do not define
STUBS = """public class ReminderForm : Form { }
partial class RegisterForm { private TextBox txtEmail = new TextBox(); }"""
ENUMS = {"DropDownStyle": "ComboBoxStyle", "FormBorderStyle": "FormBorderStyle", "AutoValidate": "AutoValidate",
         "DialogResult": "DialogResult", "SelectionMode": "SelectionMode"}


def sh(*args):
    return subprocess.run([str(a) for a in args], capture_output=True, encoding="utf-8", timeout=100, env=ENV)


ver, base = re.findall(r"^(\S+) \[(.*)\]", sh("dotnet", "--list-sdks").stdout, re.M)[-1]
TFM = ".".join(ver.split(".")[:2])
runtime = re.findall(rf"^Microsoft\.NETCore\.App ({re.escape(TFM)}\S*)", sh("dotnet", "--list-runtimes").stdout, re.M)[-1]
nuget = Path(os.environ.get("NUGET_PACKAGES", Path.home() / ".nuget" / "packages"))
net48 = sorted(nuget.glob("microsoft.netframework.referenceassemblies.net48/*/build/.NETFramework/v4.8"))
if net48:
    REFS = [net48[-1] / f"{n}.dll" for n in ("mscorlib", "System", "System.Core", "System.Drawing", "System.Windows.Forms")]
else:
    REFS = sorted((Path(base).parent / "packs" / "Microsoft.NETCore.App.Ref").glob("*/ref/net*/*.dll"))


def compiler(name, *opts):
    p = sh("dotnet", "exec", Path(base) / ver / "Roslyn" / "bincore" / f"{name}.dll", "/nologo", "/noconfig",
           *[f"/r:{r}" for r in REFS], *opts)
    assert p.returncode == 0, f"{name} failed:\n{p.stdout}"


def csc(*opts):
    compiler("csc", "/nostdlib", "/langversion:7.3", *opts)


def cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")]


def setting(prop, value):
    if prop in ("Text",):
        return f'"{value}"'
    if prop == "PasswordChar":
        return f"'{value}'"
    if prop in ENUMS:
        return f"{ENUMS[prop]}.{value}"
    return {"True": "true", "False": "false"}.get(value, value)


def designer(cls, rows):
    """Build the designer half of a form from its table in the notes."""
    fields, new, sets = "", "", ""
    for kind, name, props, event in rows:
        kind = kind.split()[0]
        target = "this" if name == "(form)" else f"this.{name}"
        access = "private"
        for prop, value in re.findall(r"`(\w+): ?([^`]*)`", props):
            if prop == "Modifiers":
                access = value.lower()
            elif prop == "Items":
                sets += "%s.Items.AddRange(new object[] { %s });\n" % (
                    target, ", ".join(f'"{v}"' for v in value.split(", ")))
            else:
                sets += f"{target}.{prop} = {setting(prop, value)};\n"
        if name != "(form)":
            fields += f"{access} {kind} {name};\n"
            new += f"{target} = new {kind}();\n"
        if event:
            ev, _, handler = event.partition(": ")
            sets += f"{target}.{ev} += {handler or (cls if name == '(form)' else name) + '_' + ev};\n"
    return f"partial class {cls} {{\n{fields}private void InitializeComponent() {{\n{new}{sets}}}\n}}\n"


def main():
    # walk through the notes: tables and code blocks in document order
    items = re.findall(r"^\| Control \| Name \|[^\n]*\n\|[-|]+\n((?:\|[^\n]*\n)+)|^```(\w+)\n(.*?)^```", MD, re.S | re.M)
    files, additions, logic, programs, vb = [], [], [], [], ""
    designed, table, n_tables = set(), None, 0
    for k, (rows, lang, code) in enumerate(items):
        if rows:
            assert table is None, f"control table without code:\n{table}"
            table = [cells(r) for r in rows.splitlines()]
            assert all(len(r) == 4 for r in table), table
            n_tables += 1
        elif lang == "vb":
            vb = code
        elif lang != "csharp":
            continue
        elif m := re.match(r"// (add to|inside .*?) ?(?:of )?(\w+)\n", code):
            body = code if m[1] == "add to" else f"void Snippet{k}(Graphics g) {{\n{code}}}\n"
            additions.append((m[2], body))
        elif "static void Main()" in code and "Windows.Forms" not in code:
            programs.append((re.search(r"^namespace (\w+)", code, re.M)[1], code, items[k + 1][2]))
        else:
            if (m := re.search(r"^ *public partial class (\w+)", code, re.M)) and table:
                designed.add(m[1])
                half = designer(m[1], table)
                if "Designer.cs" in items[k + 1][2][:80]:  # the notes print this designer half themselves
                    half = real = items[k + 1][2]
                    for _, name, _, ev in table:
                        assert name == "(form)" or f"this.{name} = new" in real, name
                        assert ev != "Click" or f"this.{name}.Click +=" in real, name
                else:
                    files.append(USINGS + half)
                table = None
                for h in re.findall(r"private void (\w+)\(object sender", code):
                    assert re.search(rf"\b{h}\b", half), f"handler {h} is never connected"
            files.append(code if "using System;" in code[:120] else USINGS + code)
            if re.search(r"static class (?!Program)", code):
                logic.append(len(files) - 1)
    assert table is None, "control table without code"
    for cls, body in additions:                            # answers that extend an earlier class
        i = next(i for i, f in enumerate(files) if re.search(rf"class {cls}\b[^{{]*\{{", f) and "InitializeComponent() {" not in f)
        files[i] = re.sub(rf"(class {cls}\b[^{{]*\{{)", lambda m: m[1] + "\n" + body, files[i], count=1)

    # a form whose Validating handler refuses must let the user move on and close
    sources = "\n".join(files)
    refusing = set(re.findall(r"partial class (\w+)[^{]*\{(?:(?!\nclass |\npublic (?:partial )?class ).)*?\w+_Validating\(", "\n".join(f for f in files if "InitializeComponent() {\n" not in f), re.S))
    for cls in refusing:
        code = "\n".join(f for f in files if re.search(rf"partial class {cls}\b", f))
        for need in ("this.AutoValidate = AutoValidate.EnableAllowFocusChange;", f"this.FormClosing += {cls}_FormClosing;",
                     "e.Cancel = false;", "if (!ValidateChildren()) return;"):
            assert need in code, f"{cls} can trap the user: missing {need}"
    assert len(refusing) >= 3, refusing
    for handler, count in (("choice_Changed", 3), ("digit_Click", 3), ("op_Click", 4)):
        found = len(re.findall(rf"\+= {handler};", sources))
        assert found == count, f"{handler} is connected {found} times, expected {count}"
    print("ok  forms that refuse input can be left and closed:", ", ".join(sorted(refusing)))

    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        (tmp / "rc.json").write_text(json.dumps({"runtimeOptions": {"tfm": f"net{TFM}", "framework": {
            "name": "Microsoft.NETCore.App", "version": runtime}}}))

        def save(name, text):
            (tmp / name).write_text(text, encoding="utf-8")
            return tmp / name

        def run(name, *sources):
            csc(f"/out:{tmp / (name + '.exe')}", *sources)
            p = sh("dotnet", "exec", "--runtimeconfig", tmp / "rc.json", tmp / f"{name}.exe")
            assert p.returncode == 0, p.stderr
            return p.stdout

        # 1. all windows, compiled together for net48
        paths = [save(f"f{i}.cs", f) for i, f in enumerate(files)]
        if net48:
            stubs = save("stubs.cs", USINGS + STUBS)
            csc("/target:library", f"/out:{tmp / 'forms.dll'}", "/nowarn:0649,0169,1701,1702", *paths, stubs)
            assert "Handles btnGreet.Click" in vb
            compiler("vbc", f"/sdkpath:{net48[-1]}", "/target:library", f"/out:{tmp / 'vb.dll'}", save("g.vb", vb))
            print(f"ok  compiled for net48: {len(files)} files, {len(designed)} designed forms, {n_tables} control tables, VB box")
        else:
            print("SKIPPED: window code (net48 reference assemblies are not in the NuGet cache)")

        # 2. console listings
        logic_paths = [save(f"l{i}.cs", re.sub(r"using System\.(Drawing|Windows\.Forms);\n", "", files[i])
                            if not re.search(r"Rectangle", files[i]) else files[i].replace("using System.Windows.Forms;\n", ""))
                       for i in logic]
        for name, code, shown in programs:
            out = run(name, save(f"{name}.cs", code), *logic_paths)
            assert out == shown, f"{name}\n--- notes\n{shown}--- real\n{out}"
        print("ok  console listings:", ", ".join(p[0] for p in programs))

        # 3. Call | Result tables
        calls = []
        for rows in re.findall(r"^\| Call \| Result \|\n\|[-|]+\n((?:\|.*\n)+)", MD, re.M):
            for r in rows.splitlines():
                call, result = cells(r)
                calls.append((call.strip("`"), "" if result.startswith("(empty") else result.strip("`")))
        body = "".join(f"T(() => {c});\n" for c, _ in calls)
        out = run("calls", *logic_paths, save("calls.cs", USINGS.replace("using System.Windows.Forms;\n", "") + """
class CallTest {
  static void T(Func<object> f) {
    try { Console.WriteLine(Convert.ToString(f(), System.Globalization.CultureInfo.InvariantCulture)); }
    catch (Exception e) { Console.WriteLine(e.GetType().Name); } }
  static void Main() { %s } }""" % body)).split("\n")[:-1]
        assert len(out) == len(calls)
        for (call, want), got in zip(calls, out):
            assert want == got, f"{call}: notes say {want!r}, real result {got!r}"
        results = dict(calls)
        print(f"ok  {len(calls)} calls in result tables")

    # 4. every sum written in the text (code blocks removed)
    prose = re.sub(r"^```.*?^```", "", MD, flags=re.S | re.M)
    num = r"\(?\d[\d.]*\)?"
    sums = re.findall(rf"(?<![\w.])((?:{num} ?[×÷+\-/] ?)+{num}(?: = (?:{num} ?[×÷+\-/] ?)*{num})+)", prose)

    def value(part):
        if part.count("(") != part.count(")"):             # a bracket of the sentence, not of the sum
            part = part.strip("().")
        return eval(part.rstrip(".").replace("×", "*").replace("÷", "/"))

    for s in sums:
        values = [value(part) for part in s.split(" = ")]
        assert all(abs(v - values[0]) < 0.006 for v in values), f"wrong sum in the notes: {s} -> {values}"
    assert len(sums) >= 15, sums
    print(f"ok  {len(sums)} sums in the text")

    # 5. numbers in sketches and labels agree with the tables
    def has(pattern):
        m = re.search(pattern, MD, re.S)
        assert m, pattern
        return m.groups()

    d, plan, rs = has(r"Days: \[ (\d+) .*?Plan: \[ (\S+) .*?Rs\. (\d+)")
    assert results[f'MessBill.Total({d}, "{plan}")'] == rs
    assert results["AdmissionFee.Total(true, true, false)"] == has(r"\(o\) Day .*?Fee: Rs\. (\d+)")[0]
    assert results["AdmissionFee.Total(false, false, false)"] == has(r"lblFee \| `Text: Rs\. (\d+)`")[0]
    note, n = has(r"\| (Buy two notebooks) .*?\| (\d+) characters")
    assert len(note) == int(n)
    lines = [int(a) * p for a, p in zip(has(r"\| Tea x (\d+) = .*?Momo x (\d+) = "), (20, 120))]
    tea, momo, total = map(int, has(r"\| Tea x 3 = Rs\. (\d+) .*?Momo x 2 = Rs\. (\d+) .*?Total: Rs\. (\d+)"))
    assert [tea, momo] == lines and total == sum(lines) * 90 // 100
    student, staff = map(int, has(r"The total must be Rs\. (\d+).*?becomes Rs\. (\d+)"))
    assert (student, staff) == (total, sum(lines))
    y = int(has(r"so y = 230 - 80 = (\d+)")[0])
    assert f"g.DrawLine(Pens.Red, 20, {y}, 240, {y});" in MD
    print("ok  sketches agree with the calculations")

    # 6. limits and intervals in the prose against the code
    low, high = map(int, has(r"Math\.Max\((\d+), Math\.Min\((\d+), value\)\);    // keep"))
    assert (low, high) == tuple(map(int, has(r"keep within (\d+)\.\.(\d+)")))
    given, gives = map(int, has(r"`Quantity = (\d+)` gives (\d+)"))
    assert gives == max(low, min(high, given)), f"Quantity = {given} gives {max(low, min(high, given))}"
    assert has(r"nudDays \| `Minimum: (\d+)`; `Maximum: (\d+)`") == has(r"accepts only numbers from (\d+) to (\d+)")
    has(r"must blink every half second")
    assert int(has(r"1\. `Interval = (\d+)`, and in `Tick`")[0]) == 1000 // 2, "half a second is 500 ms"
    assert has(r"tmrQuiz \| `Interval: (\d+)`") == has(r"\(1000 ÷ (\d+) = 5\)")
    assert has(r"timer has `Interval = (\d+)`") == has(r"10000 / (\d+) = 40")
    assert int(has(r"pixels every (\d+) ms")[0]) == int(has(r"timer\.Interval = (\d+);")[0]) == 1000 // int(has(r"circle moves (\d+) × 5")[0])
    bad = has(r"age < (\d+) \|\| age > (\d+)")
    assert all(m == bad for m in re.findall(r"Age must be from (\d+) to (\d+)\.", MD))
    assert len({has(r"Count > (\d+)\)")[0], has(r"Only (\d+) electives")[0], has(r"Choose up to (\d+)")[0],
                *re.findall(r"of (\d+) chosen", MD)}) == 1
    start = int(has(r"AddMinutes\((\d+)\)")[0]) * 60
    assert results[f"Clock.Format({start})"] == has(r"lblTime \| `Text: ([\d:]+)`")[0]
    assert has(r"mark of (\d+), the filled")[0] == has(r"\|(\d+)%#")[0] == has(r"200 × (\d+) / 100")[0]
    print("ok  limits and intervals in the prose agree with the code")

    # 7. documented facts (Microsoft Learn), compared word for word
    ms = re.findall(r"precision of (?:only )?about (\d+) ms", MD)
    assert ms == ["55", "55"], f"WinForms timer precision is 55 ms: {ms}"
    for order in ("`MouseDown`, `Click`, `MouseClick`, `MouseUp`.", "`KeyDown`, `KeyPress`, `KeyUp`. Keys",
                  "constructor, `Load` (fill lists here), `Activated`, `Shown`. It closes: `FormClosing` (can be cancelled), then `FormClosed`.",
                  "in this order: `Leave`, then **`Validating`**, then **`Validated`**.", "in this order: `Leave`, `Validating`, `Validated`."):
        assert order in MD, f"documented event order changed: {order}"
    print("ok  documented facts")


if __name__ == "__main__":
    main()
