"""Verify every code output and number in Unit 2.

Every C# and VB.NET block is extracted from unit-02.md, built with the dotnet
SDK (C# at LangVersion 7.3, VB with Option Strict On), run, and compared with
the next ```text block in the notes. The code is also compiled (not run)
against the .NET Framework 4.8 reference assemblies. Claims about compile
errors are checked by a second build that must fail with the stated errors.
Numbers in prose, tables and answers are read from the notes (CLAIMS) and put
through the same compiler or through Python; a number no claim covers fails.

Needs `dotnet` on PATH (SDK 10).
"""
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

MD = (Path(__file__).parent / "unit-02.md").read_text(encoding="utf-8")
BLOCKS = re.findall(r"^```(\w+)\n(.*?)^```", MD, re.S | re.M)

PROJ = """<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup>
<TargetFrameworks>net10.0;net48</TargetFrameworks>{props}
</PropertyGroup><ItemGroup>{items}</ItemGroup></Project>"""
CS = "<LangVersion>7.3</LangVersion><ImplicitUsings>disable</ImplicitUsings><Nullable>disable</Nullable>"

RUNNER = r"""using System; using System.Reflection;
public static class Runner { public static void Main() {
  var vb = Assembly.Load("Vb");
  foreach (var asm in new[] { typeof(Runner).Assembly, vb })
    foreach (var t in asm.GetTypes()) {
      if (t == typeof(Runner)) continue;
      var m = t.GetMethod("Main", BindingFlags.Static | BindingFlags.Public | BindingFlags.NonPublic);
      if (m == null) continue;
      Console.Write("\n@@" + t.Namespace + "\n");
      m.Invoke(null, null);
    } } }"""

# Numbers in prose, tables, questions and answers. Each claim is
#   (regex, language, code, expected output).
# The regex must match the notes; its groups (the numbers as printed) fill {0}, {1}, ... in the
# code and in the expected output, so a wrong number in the notes gives a wrong result here.
# Code without Console.WriteLine is an expression to print. Language "py" is a Python condition.
SIZES = ["int", "long", "double", "decimal", "char"]
CLAIMS = [(rf"\| `{k}` / `\w+` \| (\d+) bytes \|", "cs", f"sizeof({k})", "{0}") for k in SIZES] + [
    (r"`([\d.]+) \+ ([\d.]+)` is not exactly `([\d.]+)`", "cs", "{0} + {1} == {2} || {0}m + {1}m != {2}m", "False"),
    (r"`(\d) / (\d)` is `(\d)` in one file and `([\d.]+)` in the other", "cs", "{0} / {1}", "{2}"),
    (r"`(\d) / (\d)` is `(\d)` in one file and `([\d.]+)` in the other", "vb", "{0} / {1}", "{3}"),
    (r"Hari writes `(7 / 2)`", "py", "'{0}' == '7 / 2'", ""),
    (r"declared with `(\d)` has three elements in C# but four", "cs", "new int[{0}].Length", "3"),
    (r"declared with `(\d)` has three elements in C# but four", "vb", "(New Integer({0}) {{}}).Length", "4"),
    (r"`\(int\)\(([\d.]+) \* (\d+)\)` gives (\d+) paisa, not (\d+)\.", "cs",
     '(int)({0} * {1}) + " " + (int)({0}m * {1})', "{2} {3}"),
    (r"`([\d.]+) \* (\d+)` is slightly below (\d+), (?:so|and) `\(int\)`(?: cuts off the fraction, so the result is| gives) (\d+)\.",
     "cs", '({0} * {1} < {2} && {0} * {1} > {2} - 0.001) + " " + (int)({0} * {1})', "True {3}"),
    (r"`\(int\)\(([\d.]+m) \* (\d+)\)` gives (\d+)\.", "cs", "(int)({0} * {1})", "{2}"),
    (r"amounts such as ([\d.]+) have no exact form in base (\d)\.", "cs", "{0} * 100 == (double)({0}m * 100) || {1} != 2", "False"),
    (r"`double` cannot hold ([\d.]+) exactly", "cs", "{0} * 100 == (double)({0}m * 100)", "False"),
    (r"base (\d), where ([\d.]+) has no exact form", "cs", "{1} * 3 == 0.3 || {0} != 2", "False"),
    (r"base (\d+), so ([\d.]+) is exact", "cs", "{0} == 10 && {1}m * 3 == 0.3m", "True"),
    (r"stores numbers in base (\d),", "py", "{0} == 2", ""),
    (r"(?:works|exact) in base (\d+)(?:, so paisa|\. \(b\))", "py", "{0} == 10", ""),
    (r"digits, base (\d) \|\n\| `decimal`", "py", "{0} == 2", ""),
    (r"(\d+)–(\d+) significant digits, base 2", "py", "({0}, {1}) == (15, 16)", ""),
    (r"(\d+)–(\d+) significant digits, base (\d+)", "cs",
     'decimal.MaxValue.ToString().Length == {1} && {0} == {1} - 1 && {2} == 10 || {2} == 2', "True"),
    (r"±([\d.]+) billion", "cs", "Math.Round(int.MaxValue / 1000000000m, 1)", "{0}"),
    (r"a (\d+)-bit signed integer", "cs", "sizeof(int) * 8", "{0}"),
    (r"`int qty = (\d);`\)\. VB\.NET writes `Dim` and `As` \(`Dim qty As Integer = (\d)`", "py", "{0} == {1}", ""),
    (r"`const int Max = (\d+);` and `Const Max As Integer = (\d+)`", "cs", "const int Max = {0}; Console.WriteLine(Max);", "{1}"),
    (r"`const int Max = (\d+);` and `Const Max As Integer = (\d+)`", "vb", "Const Max As Integer = {1}\nConsole.WriteLine(Max)", "{0}"),
    (r"gives it a default: `(\d)`", "vb", "Dim u As Integer\nConsole.WriteLine(u)", "{0}"),
    (r"`var total = (\d);` or `Dim total = (\d)`", "py", "{0} == {1}", ""),
    (r"\$([\d.]+) \\times (\d) = ([\d.]+)\$", "cs", "{0}m * {1}", "{2}"),
    (r"([\d.]+) gives (\d), ([\d.]+) gives (\d)\.", "cs", 'Convert.ToInt32({0}) + " " + Convert.ToInt32({2})', "{1} {3}"),
    (r"([\d.]+) gives (\d), ([\d.]+) gives (\d)\.", "vb", 'CInt({0}) & " " & CInt({2})', "{1} {3}"),
    (r"What do `\(int\)([\d.]+)` in C# and `CInt\(([\d.]+)\)`", "py", "'{0}' == '{1}' == '9.99'", ""),
    (r"`\(int\)([\d.]+)` gives (\d+)", "cs", "(int){0}", "{1}"),
    (r"`CInt\(([\d.]+)\)` gives (\d+)", "vb", "CInt({0})", "{1}"),
    # 2.2
    (r"one character ([\d,]+) times\. The new strings have lengths 1, 2, …, (\d+), so .*? \$1 \+ 2 \+ \\dots \+ (\d+) = (\d+) \\times (\d+) / (\d) = (\d+)\$ .*? writes about ([\d,]+), plus",
     "py", "N('{0}') == {1} == {2} == {3} == {4} - 1 == N('{7}') and {5} == 2 and {6} == sum(range(1, {1} + 1))", ""),
    (r"one character ([\d,]+) times with `\+=`, the program writes 1 \+ 2 \+ … \+ (\d+) = ([\d,]+) characters and creates about ([\d,]+) strings\. The builder writes about ([\d,]+) ",
     "py", "N('{0}') == {1} == N('{3}') == N('{4}') and N('{2}') == sum(range(1, {1} + 1))", ""),
    (r"([\d,]+)-line report\. Which", "py", "N('{0}') == N(G(r'into a new string, ([\\d,]+) times'))", ""),
    (r"into a new string, ([\d,]+) times", "py", "N('{0}') == 20000", ""),
    (r"\(c\) A ([\d,]+)-line report", "py", "N('{0}') == N(G(r'With ([\\d,]+) lines'))", ""),
    (r"With ([\d,]+) lines", "py", "N('{0}') == 30000", ""),
    (r"lengths (\d), (\d), …,", "py", "({0}, {1}) == (1, 2)", ""),
    (r"\$(\d) \+ (\d) \+ \\dots", "py", "({0}, {1}) == (1, 2)", ""),
    (r"writes (\d) \+ (\d) \+ … \+", "py", "({0}, {1}) == (1, 2)", ""),
    # 2.3, Q2
    (r"`object o = ([\d.]+);` \(b\)", "cs", "object o = {0}; Console.WriteLine((double)o == {0});", "True"),
    (r"as in `object o = (\d+);`", "cs", "object o = {0}; int n = (int)o; Console.WriteLine(n == 75);", "True"),
    # 2.4
    (r"`Math\.Pow\((\d+), (\d+)\)` \| `(\d+) \^ (\d+)`", "cs", "Math.Pow({0}, {1}) == 1024 && {2} == {0} && {3} == {1}", "True"),
    (r"\| `i\+\+` \| `i \+= (\d)` \|", "cs", "int i = 7, k = 7; i++; k += {0}; Console.WriteLine(i == k);", "True"),
    (r"`n != (\d) && (\d+) / n > (\d)` is safe when `n` is (\d)", "cs",
     "int n = {3}; Console.WriteLine(n != {0} && {1} / n > {2});", "False"),
    (r"`n != (\d) && (\d+) / n > (\d)` is safe when `n` is (\d)", "py", "({0}, {1}, {2}, {3}) == (0, 10, 1, 0)", ""),
    (r"`checked\(max \+ (\d)\)`", "cs",
     'try {{ int z = checked(Max() + {0}); Console.WriteLine("none"); }} catch (OverflowException) {{ Console.WriteLine({0}); }}', "1"),
    (r"C# `(\d % \d \* \d)` and VB\.NET `(\d) Mod (\d) \* (\d)` by hand\. .*?`(\d % \d)`\. .*?`(\d \* \d)`", "py",
     "'{0}' == '{1} % {2} * {3}' and '{0}'.startswith('{4}') and '{0}'.endswith('{5}') and "
     "'{4}' == G(r'C#: `(\\d % \\d) = ') and '{5}' == G(r'VB\\.NET: `(\\d \\* \\d) = ')", ""),
    (r"C#: `(\d) % (\d) = (\d)`, then `(\d) \* (\d) = (\d)`, so the result is (\d)\.", "cs",
     '({0} % {1}) + " " + ({3} * {4}) + " " + ({0} % {1} * {4})', "{2} {5} {6}"),
    (r"C#: `(\d) % (\d) = (\d)`, then `(\d) \*", "py", "{2} == {3}", ""),
    (r"VB\.NET: `(\d) \* (\d) = (\d)`, then `(\d) Mod (\d) = (\d)`, so the result is (\d)\.", "vb",
     '({0} * {1}) & " " & ({3} Mod {4}) & " " & ({3} Mod {0} * {1})', "{2} {5} {6}"),
    (r"VB\.NET: `\d \* \d = (\d)`, then `\d Mod (\d)", "py", "{0} == {1}", ""),
    (r"`\((\d % \d)\) \* (\d)` and `\((\d Mod \d)\) \* (\d)` both give (\d)\.", "cs", "({0}) * {1}", "{4}"),
    (r"`\((\d % \d)\) \* (\d)` and `\((\d Mod \d)\) \* (\d)` both give (\d)\.", "vb", "({2}) * {3}", "{4}"),
    (r"`if \(x = (\d)\)` compiles.*?`x = (\d)` is an `int`.*?`If x = (\d) Then`", "py", "{0} == {1} == {2}", ""),
    (r"with values (\d+) and (\d+)\. Write a C# expression that gives ([\d.]+)\.", "cs", "(double){0} / {1}", "{2}"),
    (r"with values (\d+) and (\d+)\.[\s\S]*?`total / ([\d.]+)`", "cs", "{0} / {2} == (double){0} / {1}", "True"),
    (r"with values (\d+) and (\d+)\.[\s\S]*?is wrong: it gives (\d+)\.", "cs", "(double)({0} / {1})", "{2}"),
    (r"`If n <> (\d) And (\d+) \\ n > (\d) Then` fails when `n` is (\d)", "vb",
     'Dim n As Integer = {3}\nTry\nConsole.WriteLine(n <> {0} And {1} \\ n > {2})\nCatch ex As DivideByZeroException\nConsole.WriteLine("div " & {0} & {1} & {2})\nEnd Try', "div 0101"),
    (r"so `(\d+) \\ n` runs with `n = (\d)` and raises.*?`If n <> (\d) AndAlso (\d+) \\ n > (\d) Then`", "vb",
     'Dim n As Integer = {1}\nConsole.WriteLine((n <> {2} AndAlso {3} \\ n > {4}) & {0} & {1} & {2} & {3} & {4})', "False1000101"),
    # 2.5
    (r"`for \(int i = (\d); i <= (\d); i\+\+\)` \| `For i As Integer = (\d) To (\d) … Next`", "py",
     "({0}, {1}) == ({2}, {3}) == (1, 5)", ""),
    (r"`Case (\d+) To (\d+)` or `Case Is >= (\d+)`", "py", "({0}, {1}, {2}) == (60, 79, 80)", ""),
    (r"in `For i = (\d) To (\d)` is \*included\*\. Use `Step (-\d)`", "vb",
     "Dim last As Integer\nFor i = {0} To {1}\nlast = i\nNext\nDim c As Integer\nFor i = {1} To {0} Step {2}\nc += 1\nNext\nConsole.WriteLine(last & c & {2})", "55-1"),
    (r"integer division turns (\d+)–(\d+) into (\d+)", "cs", '{0} / 10 + " " + {1} / 10 + " " + ({0} - 1) / 10 + " " + ({1} + 1) / 10', "{2} {2} 7 9"),
    (r"C# `m = (\d);` inside .*?`marks\[i\] = (\d);`", "py", "{0} == {1} == 0", ""),
    (r"the (\d+) times table to (\d+)\.[\s\S]*?exactly (\d+) rounds", "py", "{1} // {0} == {2} and {1} % {0} == 0", ""),
    (r"body of `For i = (\d) To (\d+)` run\? And `for \(int i = (\d); i < (\d+); i\+\+\)`", "vb",
     "Dim c As Integer\nFor i = {0} To {1}\nc += 1\nNext\nConsole.WriteLine(c & {2} & {3})", "11010"),
    (r"`For i = (\d) To (\d+)` runs (\d+) times, because (\d+) is included", "vb",
     "Dim c As Integer\nFor i = {0} To {1}\nc += 1\nNext\nConsole.WriteLine(c)", "{2}"),
    (r"`For i = (\d) To (\d+)` runs (\d+) times, because (\d+) is included", "py", "{0} == 0 and {1} == {3} == 10", ""),
    (r"The C# loop runs (\d+) times \((\d) to (\d)\), because the test is `i < (\d+)`", "cs",
     'int c = 0, last = 0; for (int i = {1}; i < {3}; i++) {{ c++; last = i; }} Console.WriteLine(c + " " + last + " " + {1});', "{0} {2} 0"),
    # 2.6, Q5
    (r"`Dim a\((\d)\) As Integer`, and his program prints a fourth price, (\d)\.", "vb",
     'Dim a({0}) As Integer\nConsole.WriteLine(a.Length & " " & a({0}))', "4 {1}"),
    (r"`Dim a\((\d)\) As Integer`, and his .*? reached by an|an \*\*index\*\* that starts at (\d)", "py", "'{1}' in ('0', 'None')", ""),
    (r"Three elements, all (\d) \| `int\[\] a = new int\[(\d)\];` \| `Dim a\((\d)\) As Integer`", "cs",
     'int[] a = new int[{1}]; Console.WriteLine(a.Length + " " + a[0] + " " + {0});', "3 0 0"),
    (r"Three elements, all (\d) \| `int\[\] a = new int\[(\d)\];` \| `Dim a\((\d)\) As Integer`", "vb", "(New Integer({2}) {{}}).Length", "3"),
    (r"`int\[\] a = \{ ([\d, ]+) \};` \| `Dim a\(\) As Integer = \{([\d, ]+)\}`", "py", "'{0}' == '{1}' == '5, 9, 2'", ""),
    (r"`Array\.Resize\(ref a, (\d)\);` \| `ReDim Preserve a\((\d)\)`", "cs",
     'int[] a = {{ 4, 6, 8 }}; Array.Resize(ref a, {0}); Console.WriteLine(a.Length - 1 + " " + a[2]);', "{1} 8"),
    (r"(\d) rows, (\d) columns \| `int\[,\] t = new int\[(\d), (\d)\];` \| `Dim t\((\d), (\d)\) As Integer`", "cs",
     'var t = new int[{2}, {3}]; Console.WriteLine(t.GetLength(0) + " " + t.GetLength(1));', "{0} {1}"),
    (r"(\d) rows, (\d) columns \| `int\[,\] t = new int\[(\d), (\d)\];` \| `Dim t\((\d), (\d)\) As Integer`", "vb",
     'Dim t({4}, {5}) As Integer\nConsole.WriteLine(t.GetLength(0) & " " & t.GetLength(1))', "{0} {1}"),
    (r"`int\[\]\[\] j = new int\[(\d)\]\[\];` \| `Dim j\((\d)\)\(\) As Integer`", "cs", "new int[{0}][].Length", "2"),
    (r"`int\[\]\[\] j = new int\[(\d)\]\[\];` \| `Dim j\((\d)\)\(\) As Integer`", "vb", "Dim j({1})() As Integer\nConsole.WriteLine(j.Length)", "2"),
    (r"before use: `j\[(\d)\] = new int\[(\d)\];`", "cs",
     'int[][] j = new int[2][]; bool empty = j[{0}] == null; j[{0}] = new int[{1}]; Console.WriteLine(empty + " " + j[0].Length);', "True {1}"),
    (r"before use: `j\[(\d)\] = new int\[(\d)\];`", "py", "({0}, {1}) == (0, 3)", ""),
    (r"`a\[(\d)\]` on three elements raises", "cs",
     'try {{ Console.WriteLine(Three()[{0}]); }} catch (IndexOutOfRangeException) {{ Console.WriteLine("range " + {0}); }}', "range 3"),
    (r"`s\[(\d)\]` \(VB\.NET `s\((\d)\)`\)", "py", "{0} == {1} == 0", ""),
    (r"`s\.Length` \| `(\d+)`", "cs", '"Kathmandu".Length', "{0}"),
    (r"`s\.Substring\((\d), (\d)\)` \(start, length\) \| `(\w+)`", "cs", '"Kathmandu".Substring({0}, {1})', "{2}"),
    (r"`s\.IndexOf\(\"man\"\)` \| `(\d+)` \(`(-\d)` if", "cs", '"Kathmandu".IndexOf("man") + " " + "Kathmandu".IndexOf("xyz")', "{0} {1}"),
    (r"`s\.Replace\(\"K\", \"k\"\)` \| `(\w+)`", "cs", '"Kathmandu".Replace("K", "k")', "{0}"),
    (r"`t` has \$(\d) \\times (\d) = (\d)\$ elements in both", "cs",
     'new int[{0}, {1}].Length + " " + {0} * {1} + " " + {0}', "{2} {2} 2"),
    (r"so `b\[(\d)\] = (\d+);` also changes `a\[(\d)\]`", "cs",
     "int[] a = {{ 1, 2 }}; int[] b = a; b[{0}] = {1}; Console.WriteLine(a[{2}] == 99);", "True"),
    (r"`new int\[(\d)\]` means three elements; `Dim a\((\d)\)` means last index (\d), so four", "cs", "new int[{0}].Length", "3"),
    (r"`new int\[(\d)\]` means three elements; `Dim a\((\d)\)` means last index (\d), so four", "vb",
     'Dim a({1}) As Integer\nConsole.WriteLine(a.Length & " " & a.GetUpperBound(0))', "4 {2}"),
    (r"`new int\[(\d)\]` has (\d) elements; `Dim a\((\d)\)` has (\d)\.", "cs", "new int[{0}].Length", "{1}"),
    (r"`new int\[(\d)\]` has (\d) elements; `Dim a\((\d)\)` has (\d)\.", "vb", "(New Integer({2}) {{}}).Length", "{3}"),
    (r"`new int\[(\d)\]` has (\d) elements; `Dim a\((\d)\)` has (\d)\.", "py", "{0} == {2} == 3", ""),
    (r"needs exactly (\d+) marks", "vb", "(New Integer({0} - 1) {{}}).Length", "{0}"),
    (r"needs exactly (\d+) marks", "py", "{0} == int(G(r'`Dim marks\\((\\d+)\\) As')) + 1", ""),
    (r"`Dim marks\((\d+)\) As Integer`, then `For i As Integer = (\d) To (\d+)` \(or `(\d) To marks\.Length - (\d)`\)\. The last index is (\d+) because counting starts at (\d)", "vb",
     'Dim marks({0}) As Integer\nDim c As Integer\nFor i As Integer = {1} To {2}\nc += 1\nNext\nConsole.WriteLine(c & " " & marks.Length - {4} & " " & {3} & {6})', "48 {5} 00"),
    (r"with (\d) rows and (\d) columns", "py", "{0} == {1} == 8", ""),
    (r"do `Dim a\((\d)\) As Integer` and `int\[\] a = new int\[(\d)\];` create", "py", "{0} == {1} == int(G(r'`Dim a\\((\\d)\\) As Integer` creates')) == int(G(r'`new int\\[(\\d)\\]` creates'))", ""),
    (r"`Dim a\((\d)\) As Integer` creates (\d) elements, .*? last valid index is (\d)\. `new int\[(\d)\]` creates (\d) elements, .*? last valid index is (\d)\..*?first index is (\d)", "vb",
     'Dim a({0}) As Integer\nConsole.WriteLine(a.Length & " " & a.GetUpperBound(0) & " " & a.GetLowerBound(0))', "{1} {2} {6}"),
    (r"`new int\[(\d)\]` creates (\d) elements, .*? last valid index is (\d)\.", "cs", 'new int[{0}].Length + " " + new int[{0}].GetUpperBound(0)', "{1} {2}"),
    # 2.7, 2.8, 2.9
    (r"a method that adds (\d), but", "py", "{0} == int(G(r'static void AddCopy\\(int m\\) \\{{ m = m \\+ (\\d);'))", ""),
    (r"so `marks` stays (\d+)\.", "py", "'{0}' == G(r'int marks = (\\d+);\\n        AddCopy')", ""),
    (r"\$(\d+) = (\d) \\times (\d) \+ (\d)\$", "cs", '{0} / {1} + " " + {0} % {1}', "{2} {3}"),
    (r"\$(\d+) = (\d) \\times (\d) \+ (\d)\$", "py", "('{0}', '{1}') == (G(r'Divide\\((\\d+), 5, out'), G(r'Divide\\(17, (\\d), out'))", ""),
    (r"`int\.TryParse\(\"(\d+)\", out int n\)` returns `true` and puts (\d+) in `n`", "cs", 'int n; Console.WriteLine(int.TryParse("{0}", out n) + " " + n);', "True {1}"),
    (r"`void Clear\(int\[\] a\) \{ a\[(\d)\] = (\d); \}`\. After `Clear\(marks\)`, is `marks\[(\d)\]`", "py", "{0} == {1} == {2} == 0", ""),
    (r"so `a\[(\d)\] = (\d)` changes the caller", "py", "{0} == {1} == 0", ""),
    (r"1\. \"(\d)\": the division throws", "cs", 'try {{ Console.WriteLine(100 / int.Parse("{0}")); }} catch (DivideByZeroException) {{ Console.WriteLine("div"); }}', "div"),
    (r"`student\.marks = (\d+)`", "py", "{0} > 100", ""),
    (r"`s\.Marks = (\d+)`", "py", "0 <= {0} <= 100", ""),
    (r"2\. (\d+) fails the test, so `s2` keeps its default, (\d)", "py", "'{0}' == G(r's2\\.Marks = (\\d+);') and '{1}' == G(r'\\n85 (\\d)\\n')", ""),
    # Practice answers
    (r"`Console\.WriteLine\((\d) / (\d)\);` and VB\.NET `Console\.WriteLine\((\d) / (\d)\)`[\s\S]*?C# prints `([\d.]+)`.*?VB\.NET prints `([\d.]+)`", "cs", "{0} / {1}", "{4}"),
    (r"`Console\.WriteLine\((\d) / (\d)\);` and VB\.NET `Console\.WriteLine\((\d) / (\d)\)`[\s\S]*?C# prints `([\d.]+)`.*?VB\.NET prints `([\d.]+)`", "vb", "{2} / {3}", "{5}"),
    (r"To get ([\d.]+) in VB\.NET, use the integer division operator: `(\d \\ \d)`", "vb", "{1}", "{0}"),
    (r"To get ([\d.]+) in C#, make one operand a `double`: `(\d / [\d.]+)`", "cs", "{1}", "{0}"),
    (r"`x = Total\((\d), (\d)\) \* (\d)`", "py", "({0}, {1}, {2}) == (2, 3, 2)", ""),
    (r"`left` starts at (\d), the first character, and `right` starts at `Length - (\d)`", "py", "({0}, {1}) == (0, 1)", ""),
    (r"return n / (\d);.*?`Half\((\d)\)`.*?`Return n / (\d)`.*?gives for (\d),", "py", "({0}, {1}, {2}, {3}) == (2, 7, 2, 7)", ""),
    (r"`Half\((\d)\)` gives (\d)\. In C#, `n` and `(\d)`", "cs", "{0} / {2}", "{1}"),
    (r"C# version gives (\d), with reason", "cs", "7 / 2", "{0}"),
    (r"The VB\.NET caller also gets (\d),", "cs", "7 / 2", "{0}"),
    (r"VB\.NET `/` gives ([\d.]+); result with", "vb", "7 / 2", "{0}"),
    (r"translates `n / (\d)`.*?`Double` value ([\d.]+)\.", "vb", "7 / {0}", "{1}"),
    (r"so ([\d.]+) becomes (\d)\. The program now gives (\d) where it used to give (\d),", "vb", 'CInt({0}) & " " & CInt(7 / 2) & " " & 7 \\ 2 & " " & {0}', "{1} {2} {3} 3.5"),
    (r"`Return n \\ (\d)`.*?so (\d) gives (\d) again", "vb", "{1} \\ {0}", "{2}"),
    (r"sets only its copy to (\d+), so `p` is still (\d)", "py", "'{0}' == G(r'\\{{ x = (\\d+); \\}}') and '{1}' == G(r'int p = (\\d), q')", ""),
    (r"`ram\.balance = (\d+);`", "py", "{0} > 0", ""),
    (r"withdrawal of (\d+) succeeds and leaves (\d+)\. Ram asks for (\d+) but has (\d+)", "py",
     "({0}, {2}, {3}) == tuple(int(G(p)) for p in (r'sita\\.Withdraw\\((\\d+)m', r'ram\\.Withdraw\\((\\d+)m', r'ram = new Account\\((\\d+)m')) "
     "and '{1} {3}' == G(r'\\n(\\d+ \\d+)\\n2\\nAmount')", ""),
    (r"adds (\d) to the same counter each time, so after two accounts `Account\.Opened` is (\d)", "py", "({0}, {1}) == (1, 2)", ""),
    (r"literals such as `([\d.]+)m`", "py", "{0} > 0", ""),
    (r"The extra test `qty > (\d)`", "py", "'{0}' == G(r'out int qty\\) && qty > (\\d)\\)')", ""),
    (r"`(\(int\)\(price \* 100\))`", "py", "True", ""),
    (r"so `if \((\d)\)` does not compile", "py", "{0} == 1", ""),      # compile error checked in BAD_CS
    (r"After `var n = (\d);`", "py", "{0} == 5", ""),                # compile error checked in BAD_CS
]

# Numbers that are references or question tags, not claims.
REFERENCES = (r"\*\[(?:2|5|10) marks · \w+\]\*|\([123] marks?\)|\bUTF-16\b|^\*\*[123]\. |\(2 marks for each problem: 1 for the cause, 1 for|^\*\*Q\d+\.\*\*(?: \(1\))?|^\d+\. |^#+ [\d.]+ |^# Unit 2:"
              r"|\bUnits? [1-6](?: and 6)?\b|\bSections? [12]\.\d(?:, 2\.\d)*(?: (?:to|and) 2\.\d)?"
              r"|\bFigure 2\.[1-6]\b|\bListings? 2\.[1-9]\b(?: and 2\.[1-9]\b)?|\(2\) A method")
NUMBER = re.compile(r"(?<![\w.])\d[\d,.]*")


def collect_claims(md):
    """Return [(lang, code, expected)] from the notes; fail if a claim or a number is not covered."""
    body = re.sub(r"^```.*?^```", lambda m: re.sub(r"[^\n]", " ", m[0]), md, flags=re.S | re.M)
    covered = bytearray(len(md))
    todo = []

    def first(pattern):
        m = re.search(pattern, md)
        assert m, f"not found in notes: {pattern}"
        return m[1]

    for pattern, lang, code, want in CLAIMS:
        hits = list(re.finditer(pattern, body))
        assert hits, f"claim missing or changed in notes: {pattern}"
        for m in hits:
            for g in range(1, (m.re.groups or 0) + 1):
                if m[g] is not None:
                    covered[m.start(g):m.end(g)] = b"\1" * (m.end(g) - m.start(g))
            g = m.groups()
            if lang == "py":
                cond = code.format(*g)
                assert eval(cond, {"N": lambda s: int(s.replace(",", "")), "G": first}), \
                    f"wrong number in notes: {m[0][:160]!r}"
            else:
                todo.append((lang, code.format(*g), want.format(*g), m[0][:160]))
    for m in re.finditer(REFERENCES, body, re.M):
        covered[m.start():m.end()] = b"\1" * (m.end() - m.start())
    loose = [f"{body[max(0, m.start() - 40):m.end() + 20]!r}" for m in NUMBER.finditer(body) if not covered[m.start()]]
    assert not loose, "numbers in the notes that no claim checks:\n" + "\n".join(loose)
    return todo


# Statements for behaviour described in prose; each must print True.
CS_FACTS = """
int big = int.MaxValue; bool threw = false;
try { int z = checked(big + 1); } catch (OverflowException) { threw = true; }
Console.WriteLine(threw);
int[] a = { 1, 2 }; int[] b = a; b[0] = 99; Console.WriteLine(a[0] == 99);
int[] c = (int[])a.Clone(); c[0] = 5; Console.WriteLine(a[0] == 99);
threw = false; try { int q = new int[3][3 - 0]; } catch (IndexOutOfRangeException) { threw = true; }
Console.WriteLine(threw);
threw = false; try { int.Parse("abc"); } catch (FormatException) { threw = true; }
Console.WriteLine(threw);
Array.Resize(ref a, 5); Console.WriteLine(a.Length == 5 && a[0] == 99);
int[][] j = new int[2][]; Console.WriteLine(j.Length == 2);
var al = new System.Collections.ArrayList(); al.Add(7); Console.WriteLine(al[0] is int);
Console.WriteLine(typeof(OverflowException).BaseType == typeof(ArithmeticException));
Console.WriteLine(typeof(DivideByZeroException).BaseType == typeof(ArithmeticException));
Console.WriteLine(typeof(ArithmeticException).BaseType == typeof(SystemException));
Console.WriteLine(typeof(FormatException).BaseType == typeof(SystemException));
Console.WriteLine(typeof(IndexOutOfRangeException).BaseType == typeof(SystemException));
Console.WriteLine(typeof(NullReferenceException).BaseType == typeof(SystemException));
Console.WriteLine(typeof(ArgumentException).BaseType == typeof(SystemException));
""".replace("new int[3][3 - 0]", "(new int[3])[big - big + 3]")
VB_FACTS = """
Dim marks() As Integer = {1, 2}
For Each m As Integer In marks
    m = 0
Next
Console.WriteLine(marks(0) = 1)
ReDim Preserve marks(4)
Console.WriteLine(marks.Length = 5 AndAlso marks(1) = 2)
Dim j(1)() As Integer
Console.WriteLine(j.Length = 2)
Dim n As Integer = 0
Dim threw As Boolean = False
Try
    If n <> 0 And 10 \\ n > 1 Then Console.WriteLine("no")
Catch ex As DivideByZeroException
    threw = True
End Try
Console.WriteLine(threw)
Console.WriteLine(Not (n <> 0 AndAlso 10 \\ n > 1))
Dim times As Integer = 0
For i = 0 To 10
    times += 1
Next
Console.WriteLine(times = 11)
threw = False
Try
    Dim wrong As Long = DirectCast(CObj(75), Long)
Catch ex As InvalidCastException
    threw = True
End Try
Console.WriteLine(threw)
Dim unset As Integer
Console.WriteLine(unset = 0)
"""

# Lines the notes say do NOT compile in C#: (body, error code)
BAD_CS = [
    ("int x; Console.WriteLine(x);", "CS0165"),                                # unassigned local
    ("if (1) { }", "CS0029"),
    ("int x = 0; if (x = 5) { }", "CS0029"),
    ("var n = 5; n = \"five\";", "CS0029"),
    ("double d = 1.5; int i = d;", "CS0266"),                                  # narrowing needs a cast
    ("int k = 1; switch (k) { case 1: k++; case 2: break; }", "CS0163"),       # fall-through
    ("foreach (int m in new int[2]) { m = 0; }", "CS1656"),
    ("try { } catch (Exception) { } catch (FormatException) { }", "CS0160"),   # general catch first
    ("string s = \"a\"; s[0] = 'b';", "CS0200"),
    ("var a = new A(); a.Bal = 1;", "CS0200"),                                 # property with get only
    ("var a = new A(); a.bal = 1;", "CS0122"),                                 # private field
    ("Out(out int q); } static void Out(out int q) {", "CS0177"),              # out must be assigned
    ("int r; Ref(ref r); } static void Ref(ref int r) {", "CS0165"),           # ref must be assigned first
    ("new System.Collections.Generic.List<int>().Add(\"x\");", "CS1503"),
]


def indent_vb(code, ns):
    """Put a VB listing in its own namespace (Imports lines stay at the top)."""
    imports = "Imports System\nImports System.Text\n"
    code = "\n".join(l for l in code.splitlines() if not l.startswith("Imports "))
    if "Sub Main()" not in code:
        code = f"Module Program\nSub Main()\n{code}\nEnd Sub\nEnd Module"
    return f"{imports}Namespace {ns}\n{code}\nEnd Namespace\n"


def wrap_cs(code, ns):
    code = "\n".join(l for l in code.splitlines() if not l.startswith("using "))
    if "static void Main(" not in code:
        code = f"class Program {{ static void Main() {{\n{code}\n}} }}"
    return f"using System;\nusing System.Text;\nnamespace {ns} {{\n{code}\n}}\n"


def dotnet(*args, cwd):
    return subprocess.run(["dotnet", *args], cwd=cwd, capture_output=True, text=True,
                          encoding="utf-8", timeout=110)


def main():
    assert shutil.which("dotnet"), "dotnet SDK not found"
    os.environ.update(DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_NOLOGO="1", DOTNET_CLI_UI_LANGUAGE="en",
                      DOTNET_SYSTEM_GLOBALIZATION_INVARIANT="1")
    expected = {}
    claims = collect_claims(MD)
    # key wording; the claims and listings check the facts (rounding, remainder sign, index error)
    for phrase in ("goes to the *even* neighbour", "A half goes to the even neighbour",
                   "takes the sign of the left operand", "outside the range raises an `IndexOutOfRangeException`",
                   "on three elements raises an `IndexOutOfRangeException`"):
        assert phrase in MD, f"wording changed: {phrase}"
    with tempfile.TemporaryDirectory() as tmp:
        cs, vb, bad = (Path(tmp) / n for n in ("Cs", "Vb", "Bad"))
        for d in (cs, vb, bad):
            d.mkdir()
        for i, (lang, body) in enumerate(BLOCKS):
            if lang not in ("csharp", "vb"):
                continue
            m = re.match(r"(?://|') Listing (\w+(?:\.\d+)?)", body)
            assert m, f"code block without a listing number:\n{body[:200]}"
            ns = f"{lang}_{m.group(1).replace('.', '_')}"
            assert ns not in expected, f"duplicate {ns}"
            expected[ns] = next(b for l, b in BLOCKS[i + 1:] if l == "text")
            if lang == "csharp":
                (cs / f"{ns}.cs").write_text(wrap_cs(body, ns), encoding="utf-8")
            else:
                (vb / f"{ns}.vb").write_text(indent_vb(body, ns), encoding="utf-8")
        assert len(expected) == 25, sorted(expected)   # 9 C# + 9 VB listings, 7 in answers

        lines = {"cs": [], "vb": []}
        for lang, code, want, _ in claims:
            k = len(lines[lang])
            if "Console.WriteLine" not in code:
                code = f"Console.WriteLine({code})" + (";" if lang == "cs" else "")
            if lang == "cs":
                lines[lang].append(f'static void C{k}() {{ {code} }}')
            else:
                lines[lang].append(f"Sub C{k}()\n{code}\nEnd Sub")
        calls = {l: [f"C{k}()" for k in range(len(v))] for l, v in lines.items()}
        (cs / "claims.cs").write_text(wrap_cs(
            "class Program { static int Max() { return int.MaxValue; } static int[] Three() { return new int[3]; }\n"
            + "\n".join(lines["cs"]) + "\nstatic void Main() { " + " ".join(c + ";" for c in calls["cs"]) + " } }", "cs_claims"))
        (vb / "claims.vb").write_text(indent_vb(
            "Module Program\n" + "\n".join(lines["vb"]) + "\nSub Main()\n" + "\n".join(calls["vb"]) + "\nEnd Sub\nEnd Module", "vb_claims"))
        (cs / "facts.cs").write_text(wrap_cs(CS_FACTS, "cs_facts"))
        expected["cs_facts"] = "True\n" * CS_FACTS.count("Console.WriteLine")
        (vb / "facts.vb").write_text(indent_vb(VB_FACTS, "vb_facts"))
        expected["vb_facts"] = "True\n" * (VB_FACTS.count("Console.WriteLine") - 1)

        # Q10: the VB rewrite with Option Strict Off silently gives 4
        (vb / "q10.vb").write_text("Option Strict Off\n" + indent_vb(
            "Module Program\nFunction Half(n As Integer) As Integer\nReturn n / 2\nEnd Function\n"
            "Sub Main()\nConsole.WriteLine(Half(7))\nEnd Sub\nEnd Module", "vb_q10"))
        expected["vb_q10"] = "4\n"

        (cs / "Runner.cs").write_text(RUNNER)
        (vb / "Vb.vbproj").write_text(PROJ.format(props="<RootNamespace></RootNamespace><OptionStrict>On</OptionStrict>", items=""))
        (cs / "Cs.csproj").write_text(PROJ.format(
            props=CS + "<OutputType>Exe</OutputType><StartupObject>Runner</StartupObject>",
            items='<ProjectReference Include="../Vb/Vb.vbproj" />'))
        p = dotnet("build", "-nologo", cwd=cs)
        assert p.returncode == 0, "build failed:\n" + p.stdout[-3000:]
        print("ok  all listings compile for net10.0 and net48")

        p = dotnet(str(cs / "bin/Debug/net10.0/Cs.dll"), cwd=cs)
        assert p.returncode == 0, p.stderr
        parts = p.stdout.replace("\r\n", "\n").split("\n@@")[1:]
        got = dict(x.split("\n", 1) for x in parts)
        for lang in ("cs", "vb"):
            real = got.pop(f"{lang}_claims").splitlines()
            mine = [c for c in claims if c[0] == lang]
            assert len(real) == len(mine), real
            for (_, code, want, text), out in zip(mine, real):
                assert out == want, f"wrong number in notes: {text!r}\n{code} gives {out!r}, notes say {want!r}"
        print(f"ok  {len(CLAIMS)} claim patterns in prose, tables and answers")
        assert set(got) == set(expected), set(got) ^ set(expected)
        for ns, want in expected.items():
            real = got[ns]
            assert real == want, f"{ns}: output differs\n--- notes\n{want}--- real\n{real}"
            print(f"ok  {ns}")

        # compile errors claimed in the notes
        for k, (body, _) in enumerate(BAD_CS):
            (bad / f"B{k:02d}.cs").write_text(
                f"using System; class B{k:02d} {{ static void M() {{ {body} }} }}")
        (bad / "A.cs").write_text("class A { private int bal; public int Bal { get { return bal; } } }")
        (bad / "Bad.csproj").write_text(PROJ.format(props=CS, items="").replace(
            "<TargetFrameworks>net10.0;net48</TargetFrameworks>", "<TargetFramework>net10.0</TargetFramework>"))
        log = dotnet("build", "-nologo", cwd=bad).stdout
        for k, (body, code) in enumerate(BAD_CS):
            assert re.search(rf"B{k:02d}\.cs\(.*error {code}", log), f"{code} not reported for: {body}\n{log[-2500:]}"
        print(f"ok  {len(BAD_CS)} claimed C# compile errors")

        # Q10: with Option Strict On the VB rewrite does not compile
        for f in vb.glob("*.vb"):
            f.unlink()
        (vb / "q10.vb").write_text("Module P\nFunction Half(n As Integer) As Integer\nReturn n / 2\nEnd Function\nEnd Module")
        log = dotnet("build", "-nologo", "--no-restore", "-f", "net10.0", cwd=vb).stdout
        assert "error BC30512" in log, log[-1500:]
        print("ok  Q10 Option Strict On gives an error")


if __name__ == "__main__":
    main()
