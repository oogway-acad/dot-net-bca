"""Verify every program, sample run and number in Unit 3.

Each C# program is taken from unit-03.md itself and compiled by the SDK's own
csc at LangVersion 7.3, against the .NET Framework 4.8 reference assemblies when
they are in the NuGet cache. It then runs on modern .NET. The sample runs in the
notes are replayed: every line `C:\\...>command` is executed, text in « » is fed
to stdin, and the output must equal what the notes show.

Not covered: the real Windows csc.exe/cmd.exe/Visual Studio. cmd features
(%ERRORLEVEL%, echo > file) and Windows argument splitting are imitated here.
"""
import json
import os
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

MD = (Path(__file__).parent / "unit-03.md").read_text(encoding="utf-8")
BLOCKS = re.findall(r"^```(\w+)\n(.*?)^```", MD, re.S | re.M)
ENV = dict(os.environ, DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_NOLOGO="1")
PROJ = """<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup>
<OutputType>Exe</OutputType><TargetFramework>net{v}</TargetFramework><AssemblyName>{n}</AssemblyName>
<RootNamespace></RootNamespace><UseAppHost>false</UseAppHost>{extra}
<AppendTargetFrameworkToOutputPath>false</AppendTargetFrameworkToOutputPath>
</PropertyGroup></Project>"""


def sh(args, cwd=None, stdin=""):
    return subprocess.run([str(a) for a in args], cwd=cwd, input=stdin, capture_output=True,
                          encoding="utf-8", timeout=100, env=ENV)


ver, base = re.findall(r"^(\S+) \[(.*)\]", sh(["dotnet", "--list-sdks"]).stdout, re.M)[-1]
CSC = Path(base) / ver / "Roslyn" / "bincore" / "csc.dll"
TFM = ".".join(ver.split(".")[:2])
runtime = re.findall(rf"^Microsoft\.NETCore\.App ({re.escape(TFM)}\S*)",
                     sh(["dotnet", "--list-runtimes"]).stdout, re.M)[-1]
nuget = Path(os.environ.get("NUGET_PACKAGES", Path.home() / ".nuget" / "packages"))
net48 = sorted(nuget.glob("microsoft.netframework.referenceassemblies.net48/*/build/.NETFramework/v4.8"))
if net48:
    REFS = [net48[-1] / f"{n}.dll" for n in ("mscorlib", "System", "System.Core")]
else:
    REFS = sorted((Path(base).parent / "packs" / "Microsoft.NETCore.App.Ref").glob("*/ref/net*/*.dll"))
print("reference assemblies:", ".NET Framework 4.8" if net48 else "modern .NET")


def csc(cwd, *opts):
    return sh(["dotnet", "exec", CSC, "/nologo", "/noconfig", "/nostdlib", "/langversion:7.3",
               *[f"/r:{r}" for r in REFS], *opts], cwd)


def errors(tmp, code):
    d = Path(tempfile.mkdtemp(dir=tmp))
    (d / "probe.cs").write_text(code, encoding="utf-8")
    return set(re.findall(r"error (CS\d+)", csc(d, "/out:probe.exe", "probe.cs").stdout))


def split_windows(line):
    """Windows rules: spaces separate, quotes group, backslash-quote is a literal quote."""
    out, cur, inq, started, i = [], "", False, False, 0
    while i < len(line):
        if m := re.compile(r'(\\+)"').match(line, i):      # n backslashes before a quote
            n = len(m[1])
            cur, started = cur + "\\" * (n // 2) + '"' * (n % 2), True
            i += n + n % 2                                 # even n: the quote is handled next
            continue
        ch = line[i]
        if ch == '"':
            inq, started = not inq, True
        elif ch == " " and not inq:
            if started:
                out.append(cur)
            cur, started = "", False
        else:
            cur, started = cur + ch, True
        i += 1
    return out + [cur] if started else out


def replay(block, cwd, ran):
    """Execute one sample-run block and compare all output."""
    code = None
    for cmd, shown in re.findall(r"^C:\\[^>\n]*>(.*)\n((?:(?!C:\\).*\n)*)", block, re.M):
        if cmd == "echo %ERRORLEVEL%":
            got = f"{code}\n"
        elif m := re.fullmatch(r"echo (\w+)(>>?)([\w.]+)", cmd):
            with open(cwd / m[3], "w" if m[2] == ">" else "a") as f:
                f.write(m[1] + "\n")
            got = ""
        elif cmd.startswith("csc "):
            p = csc(cwd, *split_windows(cmd)[1:])
            assert p.returncode == 0, p.stdout
            got = p.stdout
        else:
            exe, *args = split_windows(cmd)
            path = cwd / exe.replace("\\", "/")
            if not path.exists():
                path = path.with_suffix(".dll")           # built by MSBuild
            p = sh(["dotnet", "exec", "--runtimeconfig", cwd / "rc.json", path, *args], cwd,
                   "".join(t + "\n" for t in re.findall("«(.*?)»", shown)))
            assert not p.stderr, p.stderr
            got, code = p.stdout, p.returncode
            ran.add(Path(exe.replace("\\", "/")).stem)
        want = re.sub("«.*?»\n", "", shown)               # typed text is not program output
        assert got == want, f"{cmd}\n--- notes\n{want}--- real\n{got}"


def main():
    with tempfile.TemporaryDirectory() as t, ThreadPoolExecutor(6) as pool:
        tmp = Path(t)
        (tmp / "rc.json").write_text(json.dumps({"runtimeOptions": {"tfm": f"net{TFM}", "framework": {
            "name": "Microsoft.NETCore.App", "version": runtime}}}))

        # build every program printed in the notes
        programs, jobs = set(), {}
        for lang, code in BLOCKS:
            if lang == "csharp" and (m := re.match(r"// File: (\S+)", code)):
                (tmp / m[1]).write_text(code, encoding="utf-8")   # compiled by the csc sample run
            elif lang == "csharp":
                name = re.findall(r"^namespace (\w+)", code, re.M)[-1]
                programs.add(name)
                if name == "BuildMode":                   # real Debug and Release builds
                    d = tmp / name
                    d.mkdir()
                    (d / "Program.cs").write_text(code, encoding="utf-8")
                    (d / f"{name}.csproj").write_text(PROJ.format(v=TFM, n=name, extra="<LangVersion>7.3</LangVersion>"))
                    for c in ("Debug", "Release"):
                        p = sh(["dotnet", "build", "-c", c], d)
                        assert p.returncode == 0, p.stdout
                    (d / "rc.json").write_text((tmp / "rc.json").read_text())
                else:
                    (tmp / f"{name}.cs").write_text(code, encoding="utf-8")
                    jobs[name] = pool.submit(csc, tmp, f"/out:{name}.exe", f"{name}.cs")
            elif lang == "vb":
                name = re.search(r"^Module (\w+)", code, re.M)[1]
                programs.add(name)
                d = tmp / name
                d.mkdir()
                (d / "Program.vb").write_text(code, encoding="utf-8")
                (d / f"{name}.vbproj").write_text(PROJ.format(v=TFM, n=name, extra=""))
                p = sh(["dotnet", "build"], d)
                assert p.returncode == 0, p.stdout
                (d / "bin" / "Debug" / f"{name}.dll").replace(tmp / f"{name}.dll")
        programs.add("Report")
        for name, job in jobs.items():
            assert job.result().returncode == 0, name + job.result().stdout

        # large valid inputs must not overflow
        for exe, args, want in [("SumArgs", ["2147483647", "1"], "Sum = 2147483648"),
                                ("Square", ["100000"], "10000000000"),
                                ("Fine", ["100000", "100000"], "Fine: Rs. 10000000000")]:
            p = sh(["dotnet", "exec", "--runtimeconfig", tmp / "rc.json", tmp / f"{exe}.exe", *args])
            assert p.stdout.strip() == want, p.stdout

        # replay every sample run
        ran = set()
        for lang, body in BLOCKS:
            if lang == "text" and body.startswith("C:\\"):
                replay(body, tmp / "BuildMode" if "BuildMode>" in body else tmp, ran)
        assert ran == programs, ran ^ programs
        print("ok  programs and sample runs:", ", ".join(sorted(ran)))

        # 3.1 table of valid forms, and the 'try' list
        wrap = "using System.Threading.Tasks; class P { %s { %s } }"
        forms = set(re.findall(r"`(static [^`]*Main\([^`]*\))`", MD.split("### Returning")[0]))
        assert len(forms) == 8, forms
        ok = forms | {"public static void Main()", "static async Task Main(string[] a)"}
        bodies = [("await Task.Delay(1);" if "async" in f else "") + ("return 0;" if "int" in f else "") for f in ok]
        found = pool.map(lambda fb: errors(tmp, wrap % fb), zip(ok, bodies))
        assert not any(found), ok
        assert "CS5001" in errors(tmp, wrap % ("static void main()", ""))
        assert errors(tmp, wrap % ("static string Main()", "return null;"))
        assert errors(tmp, wrap % ("static int Main(string args)", "return 0;"))
        assert errors(tmp, wrap % ("async static void Main()", "await Task.Delay(1);"))
        assert "CS0017" in errors(tmp, "class A { static void Main(){} } class B { static void Main(){} }")
        print("ok  forms of Main, CS5001, CS0017")

        # 3.3 a missing reference gives CS0246; Q10 faults 1 and 4 stop compilation
        assert "CS0246" in csc(tmp, "/out:x.exe", "Program.cs").stdout
        q10 = next(b for l, b in BLOCKS if l == "text" and "static void main()" in b)
        assert "CS5001" in errors(tmp, "using System; class P {" + q10.replace('"Added");', '"Added"); break;') + "}")
        assert "CS0163" in errors(tmp, "using System; class P {" + q10.replace("main", "Main") + "}")
        print("ok  CS0246, Q10 faults")

        # 3.2 table Parse / TryParse
        (tmp / "t.cs").write_text("""using System; class P { static void Main() {
          foreach (string s in new[] {"72","abc","","72.5","99999999999",null}) {
            string r; try { r = int.Parse(s).ToString(); } catch (Exception e) { r = e.GetType().Name; }
            bool b = int.TryParse(s, out int n); Console.WriteLine(r + " " + b + " " + n); } } }""")
        assert csc(tmp, "/out:t.exe", "t.cs").returncode == 0
        rows = sh(["dotnet", "exec", "--runtimeconfig", tmp / "rc.json", tmp / "t.exe"]).stdout.splitlines()
        assert rows == ["72 True 72"] + ["FormatException False 0"] * 3 + [
            "OverflowException False 0", "ArgumentNullException False 0"], rows
        results = dict(zip(["72", "abc", "", "72.5", "99999999999", "null"], rows))
        table = re.findall(r"^\| (`.*?) \| (returns|throws) `?(\w+)`? \| `(true|false)`, n = (\d+) \|$", MD, re.M)
        seen = []
        for texts, _, parsed, flag, n in table:            # every printed row against the real result
            for x in re.findall(r"`(.*?)`", texts):
                seen.append(x.strip('"'))
                assert results[seen[-1]].lower() == f"{parsed} {flag} {n}".lower(), (texts, results[seen[-1]])
        assert sorted(seen) == sorted(results), seen
        print("ok  Parse/TryParse table")

    # argument splitting by the documented Windows rule (3.2 trap and check question 1)
    assert split_windows(r'"C:\My Reports\" x') == [r'C:\My Reports" x']
    assert r'`"C:\My Reports\"` arrives as `C:\My Reports"`' in MD
    assert r'double it: `"C:\My Reports\\"`' in MD
    assert split_windows(r'"C:\My Reports\\" x') == ["C:\\My Reports\\", "x"]
    a = split_windows('Send.exe Ram "New Baneshwor" 9800000000 urgent')[1:]
    assert f'`args.Length` is {len(a)}:' in MD and f'`args[2]` is the string `"{a[2]}"`' in MD

    # hand-worked numbers: (text in notes, value)
    for text, value, shown in [
        ("(72 + 65 + 90) / 3 = 227 / 3 = 75.67", (72 + 65 + 90) / 3, 75.67),
        ("integer division would give 75", (72 + 65 + 90) // 3, 75),
        ("(72 + 35) / 2 = 107 / 2 = 53.50", (72 + 35) / 2, 53.5),
        (r"1500 \times 10 / 100 = 150", 1500 * 10 / 100, 150),
        ("1500 - 150 = 1350", 1500 - 150, 1350),
        ("10 + 20 + 12 = 42", 10 + 20 + 12, 42),
        ("5000 - 1500 = 3500", 5000 - 1500, 3500),
    ]:
        assert text in MD and round(value, 2) == shown, text
    print("ok  arithmetic")


if __name__ == "__main__":
    main()
