"""Verify every code output and number in Unit 1.

The C# and VB.NET programs are extracted from unit-01.md itself, built with the
dotnet SDK (net10.0; C# limited to LangVersion 7.3) and run; their real output
must equal the ```text block shown after them in the notes. All examples were
chosen so that their output is the same on .NET Framework 4.x.

Needs `dotnet` on PATH. Build dirs go to a temp folder (scratchpad if present).
"""
import datetime
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

MD = (Path(__file__).parent / "unit-01.md").read_text()
SCRATCH = "/tmp/claude-1000/-home-anton-academic/1a0882f3-2485-4406-8bb6-bc85581fc087/scratchpad"

# fenced blocks in order: (lang, body)
BLOCKS = re.findall(r"^```(\w+)\n(.*?)^```", MD, re.S | re.M)

# marker in code -> (project name, language, kind)
PROJECTS = {
    "namespace HelloCs": ("HelloCs", "cs", "exe"),
    "Module HelloVb": ("HelloVb", "vb", "exe"),
    "namespace CtsDemo": ("CtsDemo", "cs", "exe"),
    "Module CtsDemoVb": ("CtsDemoVb", "vb", "exe"),
    "Module TryTypes": ("TryTypes", "vb", "exe"),
    "namespace FeeLib": ("FeeLib", "cs", "lib"),
    "Public Class Grader": ("GradeLib", "vb", "lib"),
    "namespace GradeApp": ("GradeApp", "cs", "exe"),
    "namespace LibraryTour": ("LibraryTour", "cs", "exe"),
    "Module LibraryTourVb": ("LibraryTourVb", "vb", "exe"),
}

CSPROJ = """<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>{out}</OutputType><TargetFramework>net10.0</TargetFramework>
    <LangVersion>7.3</LangVersion><ImplicitUsings>disable</ImplicitUsings>
    <Nullable>disable</Nullable>
  </PropertyGroup>{refs}
</Project>
"""
VBPROJ = """<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>{out}</OutputType><TargetFramework>net10.0</TargetFramework>
    <RootNamespace>{name}</RootNamespace>
  </PropertyGroup>
</Project>
"""


def write_project(root, name, lang, kind, code, refs=()):
    d = root / name
    d.mkdir()
    out = "Exe" if kind == "exe" else "Library"
    if lang == "cs":
        r = "".join(f'\n  <ItemGroup><ProjectReference Include="../{x}/{x}.vbproj" /></ItemGroup>' for x in refs)
        (d / f"{name}.csproj").write_text(CSPROJ.format(out=out, refs=r))
        (d / "Program.cs").write_text(code)
    else:
        (d / f"{name}.vbproj").write_text(VBPROJ.format(out=out, name=name))
        (d / "Program.vb").write_text(code)
    return d


def build_all(root):
    """One msbuild call for every project, so start-up is paid once (lint allows 120 s)."""
    projs = ";".join(str(p) for p in sorted(root.glob("*/*.*proj")))
    (root / "all.proj").write_text(
        f'<Project DefaultTargets="Build"><ItemGroup><P Include="{projs}" /></ItemGroup>'
        '<Target Name="Restore"><MSBuild Projects="@(P)" Targets="Restore" Properties="R=1" /></Target>'
        '<Target Name="Build"><MSBuild Projects="@(P)" Targets="Build" BuildInParallel="true" /></Target></Project>')
    p = subprocess.run(["dotnet", "build", "all.proj", "-nologo", "-c", "Debug"], cwd=root,
                       capture_output=True, text=True, timeout=300)
    assert p.returncode == 0, f"build failed:\n{p.stdout[-3000:]}"
    return p.stdout


def run(d, name):
    dll = d / "bin" / "Debug" / "net10.0" / f"{name}.dll"
    p = subprocess.run(["dotnet", str(dll)], capture_output=True, text=True, timeout=60)
    assert p.returncode == 0, p.stderr
    return p.stdout.replace("\r\n", "\n")


def main():
    assert shutil.which("dotnet"), "dotnet SDK not found"
    # pair each code block with its project and the first ```text block after it
    found = {}
    for i, (lang, body) in enumerate(BLOCKS):
        if lang not in ("csharp", "vb"):
            continue
        keys = [k for k in PROJECTS if k in body]
        assert len(keys) == 1, f"code block {i} has no known project marker:\n{body[:200]}"
        if "' add:" in body:          # the unfinished 'try' skeleton in 1.5
            continue
        expected = next((b for l, b in BLOCKS[i + 1:] if l == "text"), None)
        found[keys[0]] = (body, expected)
    assert set(found) == set(PROJECTS), set(PROJECTS) - set(found)

    os.environ.setdefault("DOTNET_CLI_TELEMETRY_OPTOUT", "1")
    os.environ.setdefault("DOTNET_NOLOGO", "1")
    base = SCRATCH if os.path.isdir(SCRATCH) else None
    with tempfile.TemporaryDirectory(dir=base) as tmp:
        root = Path(tmp)
        dirs = {}
        for key, (name, lang, kind) in PROJECTS.items():
            refs = ("GradeLib",) if name == "GradeApp" else ()
            dirs[name] = write_project(root, name, lang, kind, found[key][0], refs)
        write_project(root, "FeeLibFixed", "cs", "lib", found["namespace FeeLib"][0].replace("uint", "int"))

        # 1.3 ILDASM listing: check the real IL of HelloCs Main (Debug build)
        il_prog = r"""using System; using System.Reflection;
class P { static void Main(string[] a) {
  var asm = Assembly.LoadFrom(a[0]); var m = asm.EntryPoint; var b = m.GetMethodBody();
  byte[] il = b.GetILAsByteArray();
  Console.WriteLine(BitConverter.ToString(il));
  Console.WriteLine(b.MaxStackSize);
  Console.WriteLine(m.Module.ResolveString(BitConverter.ToInt32(il, 2)));
  var c = m.Module.ResolveMethod(BitConverter.ToInt32(il, 7));
  Console.WriteLine(c.DeclaringType.FullName + "::" + c.Name);
  Console.WriteLine(typeof(long).FullName);   // Practice Q6
}}"""
        dirs["IlCheck"] = write_project(root, "IlCheck", "cs", "exe", il_prog)
        log = build_all(root)

        for key, (name, lang, kind) in PROJECTS.items():
            expected = found[key][1]
            if kind == "exe":
                got = run(dirs[name], name)
                assert got == expected, f"{name}: output differs\n--- notes\n{expected}--- real\n{got}"
                print(f"ok  {name}")
        # 1.5 CLS: the warnings shown really appear, and uint -> int removes them
        shown = found["namespace FeeLib"][1].strip().splitlines()
        real = {m for m in re.findall(r"FeeLib/Program\.cs.*?(warning CS300\d: .*?) \[", log)}
        assert real == set(shown), f"FeeLib warnings: notes {shown}, real {real}"
        assert not re.search(r"FeeLibFixed/Program\.cs.*CS300", log), "warnings remain after uint -> int"
        print("ok  FeeLib warnings CS3001/CS3002, gone with int")

        d = dirs["IlCheck"]
        dll = dirs["HelloCs"] / "bin" / "Debug" / "net10.0" / "HelloCs.dll"
        p = subprocess.run(["dotnet", str(d / "bin/Debug/net10.0/IlCheck.dll"), str(dll)],
                           capture_output=True, text=True, timeout=60)
        assert p.returncode == 0, p.stderr
        hexs, maxstack, s, call, q6 = p.stdout.split("\n")[:5]
        il = bytes.fromhex(hexs.replace("-", ""))
        # nop @0, ldstr @1, call @6, nop @0x0b, ret @0x0c
        assert len(il) == 13 and il[0] == 0x00 and il[1] == 0x72 and il[6] == 0x28
        assert il[11] == 0x00 and il[12] == 0x2A, hexs
        assert maxstack == "8" and s == "Hello from C#!" and call == "System.Console::WriteLine"
        for frag in (".maxstack  8", "IL_0000:  nop", 'IL_0001:  ldstr      "Hello from C#!"',
                     "IL_0006:  call       void [mscorlib]System.Console::WriteLine(string)",
                     "IL_000b:  nop", "IL_000c:  ret"):
            assert frag in MD, frag
        print("ok  IL listing of HelloCs Main")
        assert q6 == "System.Int64" and "Output: `System.Int64`" in MD
        print("ok  Q6 typeof(long)")

    # numbers stated in the prose
    assert 2**31 - 1 == 2147483647 and "$2^{31} - 1 = 2147483647$" in MD
    assert (72 + 65 + 90 + 81) == 308 and 308 / 4 == 77
    assert "(72 + 65 + 90 + 81) / 4 = 308 / 4 = 77" in MD
    assert datetime.date(2025, 1, 1) + datetime.timedelta(days=100) == datetime.date(2025, 4, 11)
    print("ok  arithmetic and dates")


if __name__ == "__main__":
    main()
