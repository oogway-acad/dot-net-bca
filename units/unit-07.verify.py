"""Verify the code, outputs and numbers of Unit 7.

All code and all expected values are read from unit-07.md itself.
1. Every page is compiled for .NET Framework 4.8 (C# 7.3) against System.Web, when the
   reference assemblies are in the NuGet cache. The designer half of each page is generated
   from its markup, so a wrong control ID, property, enum value or handler name fails.
2. The two console programs run, and their output is compared with the notes.
3. The page classes run on a small stand-in for ASP.NET (class names only, see SHIM), which
   calls the events in the order of the life-cycle table. This tests OUR code, not ASP.NET.
4. The SQL runs in SQLite. The validators are evaluated from their markup by the documented
   rules. The JavaScript function runs in node, if node is installed.

NOT covered: IIS Express, a real browser, real cookies and sessions, SQL Server.
Needs `dotnet` on PATH; works offline.
"""
import json
import os
import re
import shutil
import sqlite3
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).parent
MD = Path(os.environ.get("UNIT_MD", HERE / "unit-07.md")).read_text(encoding="utf-8")
BLOCKS = re.findall(r"^```(\w+)\n(.*?)^```", MD, re.S | re.M)
ENV = dict(os.environ, DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_NOLOGO="1",
           DOTNET_SYSTEM_GLOBALIZATION_INVARIANT="1")


def sh(*args, cwd=None):
    return subprocess.run([str(a) for a in args], cwd=cwd, capture_output=True,
                          encoding="utf-8", timeout=100, env=ENV)


CODE, AFTER = {}, {}                        # label -> source, label -> next ```text block
for i, (lang, code) in enumerate(BLOCKS):
    if lang in ("csharp", "vb", "sql", "xml", "html"):
        m = re.search(r"(?://|'|--) ((?:Listing|Answer|Question) [\d.]+)", code)
        assert m and m[1] not in CODE, code[:80]
        CODE[m[1]] = code
        AFTER[m[1]] = next((c for l, c in BLOCKS[i + 1:] if l == "text"), "")
nums = [int(k.split(".")[1]) for k in CODE if k.startswith("Listing")]
assert nums == list(range(1, len(nums) + 1)), nums
for n in re.findall(r"Listing 7\.(\d+)", MD):
    assert int(n) in nums, n
figs = re.findall(r"%% caption: Figure 7\.(\d+)", MD)
assert figs == [str(n + 1) for n in range(len(figs))]
for n in figs:
    assert len(re.findall(rf"Figure 7\.{n}\b", MD)) >= 2, f"Figure 7.{n} is not mentioned"


def table(header):
    """Rows of the Markdown table whose header line starts with `header`."""
    lines = MD[MD.index("\n" + header) + 1:].split("\n\n")[0].splitlines()[2:]
    return [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in lines if ln.startswith("|")]


def find(pattern):
    m = re.search(pattern, MD, re.S)
    assert m, f"not in the notes: {pattern}"
    return m.groups()


# ---------------------------------------------------------------- markup
def controls(markup):
    """[(class, {attribute: value})] for every asp: element."""
    return [(kind, dict(re.findall(r'([\w-]+)="([^"]*)"', attrs)))
            for kind, attrs in re.findall(r"<asp:(\w+)((?:\s+[\w-]+=\"[^\"]*\")*)\s*/?>", markup)]


def designer(page, markup, handlers=True):
    decl, init = "", ""
    for n, (kind, at) in enumerate(controls(markup)):
        name = at.pop("ID", None)
        if name:
            assert at.pop("runat", None) == "server", (page, name)
            decl += f"protected {kind} {name};\n"
        else:
            name = f"_{n}"
            decl += f"private {kind} {name};\n"
        init += f"{name} = new {kind}();\n"
        for a, v in at.items():
            if a.startswith("On"):
                init += f"{name}.{a[2:]} += {v};\n"
            elif v in ("true", "false"):
                init += f"{name}.{a} = {v};\n"
            elif a in ENUMS:
                init += f"{name}.{a} = {ENUMS[a]}.{v};\n"
            elif a == "MaxLength":
                init += f"{name}.{a} = {v};\n"
            else:
                init += f"{name}.{a} = {json.dumps(v)};\n"
    for tv in re.findall(r'ControlTo(?:Validate|Compare)="(\w+)"', markup):
        assert f'ID="{tv}"' in markup, (page, tv)
    return f"public partial class {page} {{\n{decl}private void InitializeComponent() {{\n{init}}} }}\n"


ENUMS = {"TextMode": "TextBoxMode", "Display": "ValidatorDisplay", "Operator": "ValidationCompareOperator",
         "Type": "ValidationDataType"}


def asp(**ids):                             # controls that the notes describe in words only
    return "".join(f'<asp:{k} ID="{i}" runat="server" />' for i, k in ids.items())


MARKUP = {
    "Greet": CODE["Listing 7.1"], "LifeCycle": CODE["Listing 7.3"], "Register": CODE["Listing 7.12"],
    "Login": CODE["Listing 7.21"], "Students": CODE["Listing 7.23"],
    "Details": asp(lblInfo="Label"),
    "Prefs": asp(ddlLanguage="DropDownList", lblLanguage="Label", btnSave="Button", btnForget="Button"),
    "Courses": asp(ddlCourse="DropDownList", btnAdd="Button", btnEmpty="Button", lblChosen="Label"),
    "TopDue": CODE["Answer 7.5"],
    "TwoForms": CODE["Listing 7.15"],
    "A73": CODE["Answer 7.3"], "A121": CODE["Answer 12.1"],
}
USING = ("using System; using System.Collections.Generic; using System.Data; using System.Data.SqlClient; "
         "using System.Web; using System.Web.UI; using System.Web.UI.WebControls;\n")


def page(label):
    code = CODE[label]
    return code if "namespace" in code else USING + "namespace CollegeWeb {\n" + code + "}\n"


def part(name, label, markup, before="", after=""):
    """Wrap loose methods of an answer in a page class."""
    return (USING + "using System.Web.Caching;\nnamespace CollegeWeb {\n"
            + f"public partial class {name} : System.Web.UI.Page {{ {before}{CODE[label]}{after} }}\n"
            + designer(name, markup) + "}\n")


PAGES = {"Greet": "7.2", "LifeCycle": "7.4", "Details": "7.6", "Prefs": "7.7", "Courses": "7.8",
         "Register": "7.14", "Login": "7.22", "Students": "7.24"}
STORES = CODE["Listing 7.20"].replace("public static DataTable Departments()",
                                      CODE["Answer 7.4"] + "public static DataTable Departments()")
assert STORES != CODE["Listing 7.20"]
ADDBTN = asp(lblTotal="Label", btnAdd="Button")
SEARCH = asp(txtSemester="TextBox", btnSearch="Button")
FINDIT = asp(txtName="TextBox", lblResult="Label", btnFind="Button")


def web_sources():
    src = {}
    for p, n in PAGES.items():
        src[p] = page(f"Listing {n}")
        src[p + "_d"] = USING + "namespace CollegeWeb {\n" + designer(p, MARKUP[p]) + "}"
    src["TopDue"] = page("Answer 7.6")
    src["TopDue_d"] = USING + "namespace CollegeWeb {\n" + designer("TopDue", MARKUP["TopDue"]) + "}"
    src["hash"], src["stores"] = CODE["Listing 7.18"], STORES
    src["rules"] = "using System;\n" + CODE["Listing 7.13"]
    return src


def compile48(tmp):
    src = web_sources()
    src["global"] = page("Listing 7.10")
    src["two"] = part("TwoForms", "Listing 7.11", MARKUP["TwoForms"])
    src["q71"] = part("Q71", "Question 7.1", ADDBTN)
    src["a71"] = part("A71", "Answer 7.1", ADDBTN)
    src["a72"] = part("A72", "Answer 7.2", SEARCH)
    src["a73"] = USING + "namespace CollegeWeb { partial class A73 : System.Web.UI.Page {}\n" \
        + designer("A73", MARKUP["A73"]) + "}"
    src["q10"], src["a10"] = part("Q10", "Question 10", FINDIT), part("A10", "Answer 10", FINDIT)
    src["a5"] = part("A5", "Answer 5", "", "void M() {", "}")
    for k in "123":
        src["a11" + k] = part("A11" + k, f"Answer 11.{k}", "", "void M() {", "}")
    src["a12"] = part("A121", "Answer 12.2", MARKUP["A121"])
    src["a132"] = part("A132", "Answer 13.2", asp(gvMarks="GridView", btnLogout="Button"))
    src["a133"] = part("A133", "Answer 13.3", asp(txtRoll="TextBox", txtSubject="TextBox", txtScore="TextBox",
                                                  btnSave="Button")) \
        + "static class MarkStore { public static void Save(int r, string s, int m) { } }"
    # one-line samples of the session table and the text
    lines = [re.search(r"`(Session\S.*?;|string user.*?;)`", r[1])[1] for r in table("| Task | Code |")
             if "`" in r[1]]
    lines += [r[-1].strip("`") + ";" for r in table("| Point | Cookie | Session |") if r[0] == "Code"]
    src["one"] = USING + "class One : System.Web.UI.Page { void M(object cart) {" + "\n".join(lines) + "} }"
    assert len(lines) == 7, lines
    compile_(tmp, "web48", src, "/t:library")
    vb = re.sub(r"protected (\w+) (\w+);", r"Protected WithEvents \2 As \1",
                "\n".join(re.findall(r"^protected .*;$", designer("Greet", MARKUP["Greet"]), re.M)))
    compile_(tmp, "vb48", {"vb": "Imports System\nImports System.Web.UI.WebControls\n" + CODE["Listing 7.5"],
                           "d": f"Imports System.Web.UI.WebControls\nPartial Public Class Greet\n{vb}\nEnd Class"},
             "/t:library", lang="vb")
    print(f"ok  {len(src)} Web Forms sources and the VB.NET page compile for net48")


# ---------------------------------------------------------------- toolchain
ver, base = re.findall(r"^(\S+) \[(.*)\]", sh("dotnet", "--list-sdks").stdout, re.M)[-1]
ROSLYN = Path(base) / ver / "Roslyn" / "bincore"
TFM = ".".join(ver.split(".")[:2])
runtime = re.findall(rf"^Microsoft\.NETCore\.App ({re.escape(TFM)}\S*)",
                     sh("dotnet", "--list-runtimes").stdout, re.M)[-1]
NUGET = Path(os.environ.get("NUGET_PACKAGES", Path.home() / ".nuget" / "packages"))
NET48 = sorted(NUGET.glob("microsoft.netframework.referenceassemblies.net48/*/build/.NETFramework/v4.8"))
CORE = sorted((Path(base).parent / "packs" / "Microsoft.NETCore.App.Ref").glob(f"{TFM}*/ref/net*/*.dll"))
REFS = [NET48[-1] / f"{n}.dll" for n in (
    "mscorlib", "System", "System.Core", "System.Data", "System.Xml", "System.Configuration",
    "System.Web", "Microsoft.VisualBasic")] if NET48 else CORE


def compile_(tmp, name, files, *opts, refs=None, lang="cs"):
    refs = refs or REFS
    paths = []
    for n, text in files.items():
        p = tmp / f"{name}_{n}.{lang}"
        p.write_text(text, encoding="utf-8")
        paths.append(p.name)
    r = [f"/r:{x}" for x in refs]
    if lang == "vb":
        args = [ROSLYN / "vbc.dll", "/nologo", "/noconfig", "/nostdlib", "/optionstrict+",
                f"/sdkpath:{refs[0].parent}", f"/vbruntime:{refs[-1]}", *r]
    else:
        args = [ROSLYN / "csc.dll", "/nologo", "/noconfig", "/nostdlib", "/langversion:7.3",
                "/nowarn:SYSLIB0060,0219,0169,0414", *r]
    p = sh("dotnet", "exec", *args, f"/out:{name}.exe", *opts, *paths, cwd=tmp)
    assert p.returncode == 0 and "warning" not in p.stdout, f"{name}\n{p.stdout[:3000]}"


def run(tmp, name, *args):
    p = sh("dotnet", "exec", "--runtimeconfig", tmp / "rc.json", tmp / f"{name}.exe", *args, cwd=tmp)
    assert p.returncode == 0, f"{name}: {p.stdout}{p.stderr}"
    return p.stdout


# ---------------------------------------------------------------- stand-in for ASP.NET
SHIM = r"""
using System; using System.Collections.Generic; using System.Data; using System.Linq; using System.Reflection; using System.Web;
namespace System.Web {
  public class Redirected : Exception { public Redirected(string to) : base(to) { } }
  public class HttpCookie { public string Name, Value; public DateTime Expires; public bool HttpOnly, Secure;
    public HttpCookie(string n, string v) { Name = n; Value = v; } }
  public class Cookies { public Dictionary<string, HttpCookie> D = new Dictionary<string, HttpCookie>();
    public HttpCookie this[string n] { get { HttpCookie c; return D.TryGetValue(n, out c) ? c : null; } }
    public void Add(HttpCookie c) { if (c.Expires != default(DateTime) && c.Expires < DateTime.Now) D.Remove(c.Name); else D[c.Name] = c; } }
  public class Bag { public Dictionary<string, object> D = new Dictionary<string, object>();
    public object this[string n] { get { object o; return D.TryGetValue(n, out o) ? o : null; } set { D[n] = value; } }
    public bool Gone; public void Abandon() { Gone = true; } public void Remove(string n) { D.Remove(n); } public void Clear() { D.Clear(); } }
  public class Req { public Cookies Cookies = Site.Jar;
    public Query QueryString { get { return new Query { D = Site.Q }; } } }
  public class Query { public Dictionary<string, string> D; public string this[string n] { get { string s; return D.TryGetValue(n, out s) ? s : null; } } }
  public class Res { public Cookies Cookies = Site.Jar; public void Redirect(string to) { throw new Redirected(to); } }
  public class Srv { public string HtmlEncode(string s) { return System.Net.WebUtility.HtmlEncode(s); } }
  public static class Site { public static Cookies Jar = new Cookies(); public static Bag Session = new Bag();
    public static Dictionary<string, string> Q = new Dictionary<string, string>(); }
}
namespace System.Web.UI {
  public class PageBase { public Page Page { get { return (Page)this; } } }
  public class Page : PageBase { public bool IsPostBack, IsValid = true;  public Bag ViewState = new Bag();
    public Bag Session { get { return Site.Session; } } public Req Request = new Req(); public Res Response = new Res(); public Srv Server = new Srv(); }
}
namespace System.Web.UI.WebControls {
  public class Control { public string Text = ""; public bool EnableViewState = true; public string SelectedValue { get { return Text; } } }
  public class Label : Control { } public class TextBox : Control { } public class Button : Control { } public class DropDownList : Control { }
  public class GridView { public object DataSource; public DataTable Shown; public void DataBind() { Shown = (DataTable)DataSource; } }
  public class ServerValidateEventArgs : EventArgs { public string Value; public bool IsValid; public ServerValidateEventArgs(string v, bool ok) { Value = v; IsValid = ok; } }
}
public static class UserStore { static Dictionary<string, string> d = new Dictionary<string, string>();
  public static bool Add(string u, string e, int s, string p) { if (d.ContainsKey(u)) return false; d[u] = PasswordHasher.Hash(p); return true; }
  public static bool Check(string u, string p) { return d.ContainsKey(u) && PasswordHasher.Verify(p, d[u]); } }
public static class StudentStore { public static DataTable All;
  public static DataTable Find(int s) { DataTable t = All.Clone(); foreach (DataRow r in All.Rows) if (s == 0 || (int)r["Semester"] == s) t.ImportRow(r); return t; } }

static class Tests {
  const BindingFlags F = BindingFlags.Instance | BindingFlags.NonPublic | BindingFlags.Public;
  static void Call(object p, string m) { MethodInfo i = p.GetType().GetMethod(m, F); if (i == null) return;
    try { i.Invoke(p, new object[] { p, EventArgs.Empty }); } catch (TargetInvocationException e) { System.Runtime.ExceptionServices.ExceptionDispatchInfo.Capture(e.InnerException).Throw(); } }
  static System.Web.UI.WebControls.Control C(object p, string n) { return p.GetType().GetField(n, F).GetValue(p) as System.Web.UI.WebControls.Control; }
  static string T(object p, string n) { return C(p, n).Text; }
  public static string To;                                   // where the last request was redirected
  // One request. old == null: first visit. post: name=value pairs. click: handler to raise.
  static P Go<P>(P old = null, string click = null, bool valid = true, params string[] post) where P : System.Web.UI.Page, new() {
    P p = new P(); To = null; if (Site.Session.Gone) Site.Session = new Bag();
    typeof(P).GetMethod("InitializeComponent", F).Invoke(p, null);
    p.IsPostBack = old != null; p.IsValid = valid; var changed = new List<string>();
    try { Call(p, "Page_PreInit"); Call(p, "Page_Init");
      if (old != null) { p.ViewState.D = new Dictionary<string, object>(old.ViewState.D);
        foreach (FieldInfo f in typeof(P).GetFields(F)) { var a = f.GetValue(old) as System.Web.UI.WebControls.Control; var b = f.GetValue(p) as System.Web.UI.WebControls.Control;
          if (a != null && (a.EnableViewState || a is System.Web.UI.WebControls.TextBox)) b.Text = a.Text; }
        foreach (string s in post) { string[] kv = s.Split('='); if (T(p, kv[0]) != kv[1]) changed.Add(kv[0]); C(p, kv[0]).Text = kv[1]; } }
      Call(p, "Page_Load");
      foreach (string n in changed) { Call(p, n + "_TextChanged"); Call(p, n + "_SelectedIndexChanged"); }
      if (click != null) Call(p, click); Call(p, "Page_PreRender");
    } catch (Redirected r) { To = r.Message; }
    return p; }
  static void Say(string key, object v) { Console.WriteLine(key + "|" + v); }
  static string Names(System.Web.UI.WebControls.GridView g) { return g.Shown == null ? "none" : string.Join(",", g.Shown.Rows.Cast<DataRow>().Select(r => r["Name"])); }

  static void Main(string[] rows) {
    var g = Go<CollegeWeb.Greet>(); Say("greet0", T(g, "txtName"));
    g = Go(g, "btnGreet_Click", true, "txtName=Asha"); Say("greet1", T(g, "lblMessage") + "/" + T(g, "lblCount"));
    g = Go(g, "btnGreet_Click", true, "txtName=Asha"); Say("greet2", T(g, "lblMessage") + "/" + T(g, "lblCount"));
    var l = Go<CollegeWeb.LifeCycle>(); Say("life", T(l, "lblLog"));
    l = Go(l, "btnSend_Click", true, "txtName=Asha"); Say("life", T(l, "lblLog"));
    l = Go(l, "btnSend_Click", true, "txtName=Asha"); Say("life", T(l, "lblLog"));
    foreach (string id in new[] { null, "x", "3" }) { Site.Q.Clear(); if (id != null) Site.Q["id"] = id; Say("details", T(Go<CollegeWeb.Details>(), "lblInfo")); }

    var f = Go<CollegeWeb.Prefs>(); Say("prefs", T(f, "lblLanguage"));
    Go(f, "btnSave_Click", true, "ddlLanguage=ne"); Say("prefs", To);
    HttpCookie c = Site.Jar["Language"]; Say("prefs", c.HttpOnly + " " + c.Secure + " " + Math.Round((c.Expires - DateTime.Now).TotalDays));
    f = Go<CollegeWeb.Prefs>(); Say("prefs", T(f, "lblLanguage"));
    Go(f, "btnForget_Click"); f = Go<CollegeWeb.Prefs>(); Say("prefs", T(f, "lblLanguage"));

    var k = Go<CollegeWeb.Courses>(); Say("courses", T(k, "lblChosen"));
    k = Go(k, "btnAdd_Click", true, "ddlCourse=AI"); Say("courses", T(k, "lblChosen"));
    k = Go(k, "btnAdd_Click", true, "ddlCourse=Networks"); k = Go(k, "btnAdd_Click", true, "ddlCourse=AI"); Say("courses", T(k, "lblChosen"));
    k = Go(k, "btnEmpty_Click"); Say("courses", T(k, "lblChosen"));

    DataTable t = new DataTable(); t.Columns.Add("StudentId", typeof(int)); t.Columns.Add("Name"); t.Columns.Add("Semester", typeof(int));
    foreach (string r in rows) { string[] x = r.Split('|'); t.Rows.Add(int.Parse(x[0]), x[1], int.Parse(x[2])); }
    StudentStore.All = t;
    var s = Go<CollegeWeb.Students>(); Say("app", To + " " + Names((System.Web.UI.WebControls.GridView)typeof(CollegeWeb.Students).GetField("gvStudents", F).GetValue(s)));
    var reg = new[] { "txtUser=asha", "txtEmail=", "txtSemester=8", "txtPassword=monsoon-tea-7" };
    Go(Go<CollegeWeb.Register>(), "btnRegister_Click", false, reg); Say("app", To ?? "stays");       // invalid: nothing saved
    Go(Go<CollegeWeb.Register>(), "btnRegister_Click", true, reg); Say("app", To);
    var again = Go(Go<CollegeWeb.Register>(), "btnRegister_Click", true, reg); Say("app", T(again, "lblError"));
    var lg = Go(Go<CollegeWeb.Login>(), "btnLogin_Click", true, "txtUser=asha", "txtPassword=monsoon"); Say("app", T(lg, "lblError"));
    Go(lg, "btnLogin_Click", true, "txtUser=asha", "txtPassword=monsoon-tea-7"); Say("app", To);
    Func<CollegeWeb.Students, string> grid = q => Names((System.Web.UI.WebControls.GridView)typeof(CollegeWeb.Students).GetField("gvStudents", F).GetValue(q));
    s = Go<CollegeWeb.Students>(); Say("app", T(s, "lblUser") + " " + grid(s));
    s = Go(s, null, true, "ddlSemester=8"); Say("app", grid(s));
    Go(s, "btnLogout_Click"); Say("app", To); Go<CollegeWeb.Students>(); Say("app", To);

    var q1 = Go<CollegeWeb.Q71>(); for (int i = 0; i < 3; i++) { q1 = Go(q1, "btnAdd_Click"); Say("q71", T(q1, "lblTotal")); }
    var a1 = Go<CollegeWeb.A71>(); for (int i = 0; i < 3; i++) { a1 = Go(a1, "btnAdd_Click"); Say("a71", T(a1, "lblTotal")); }
    foreach (string v in new[] { "6", "9", "abc" }) { Go(Go<CollegeWeb.A72>(), "btnSearch_Click", true, "txtSemester=" + v); Say("a72", T(Go<CollegeWeb.A72>(), "txtSemester")); }
  }
}
"""


def shim_designer(page, markup):
    """Like designer(), but only the controls and initial texts that the stand-in knows."""
    decl = init = ""
    for kind, at in controls(markup):
        if "ID" not in at or kind not in ("Label", "TextBox", "Button", "DropDownList", "GridView"):
            continue
        decl += f"protected {kind} {at['ID']};\n"
        props = [f'Text = {json.dumps(at["Text"])}'] if "Text" in at else []
        props += ["EnableViewState = false"] if at.get("EnableViewState") == "false" else []
        if kind == "DropDownList" and (m := re.search(r'<asp:ListItem Value="(\w+)"', markup)):
            props.append(f'Text = "{m[1]}"')
        init += f"{at['ID']} = new {kind} {{ {', '.join(props)} }};\n"
    return f"public partial class {page} {{\n{decl}private void InitializeComponent() {{\n{init}}} }}\n"


STUDENTS = [(1, "Sita", 8, 12000, 1), (2, "Ram", 6, 0, 1), (3, "Asha", 8, 5000, 2), (4, "Bikash", 4, 7500, 1)]
DEPTS = [(1, "BCA"), (2, "BBA")]


def check_pages(tmp):
    using = USING.replace("using System.Data.SqlClient; ", "")
    src = {"shim": SHIM, "hash": CODE["Listing 7.18"], "rules": "using System;\n" + CODE["Listing 7.13"]}
    for p, n in PAGES.items():
        src[p] = page(f"Listing {n}").replace("using System.Data.SqlClient; ", "")
        src[p + "_d"] = using + "namespace CollegeWeb {\n" + shim_designer(p, MARKUP[p]) + "}"
    for p, label, mk in (("Q71", "Question 7.1", ADDBTN), ("A71", "Answer 7.1", ADDBTN), ("A72", "Answer 7.2", SEARCH)):
        src[p] = (using + f"namespace CollegeWeb {{ public partial class {p} : System.Web.UI.Page {{ {CODE[label]} }}\n"
                  + shim_designer(p, mk) + "}")
    refs = [r for r in REFS if r.name not in ("System.Web.dll", "System.Web.HttpUtility.dll")]
    compile_(tmp, "site", src, "/main:Tests", refs=refs)
    got = {}
    for line in run(tmp, "site", *[f"{i}|{n}|{s}" for i, n, s, *_ in STUDENTS]).splitlines():
        k, v = line.split("|", 1)
        got.setdefault(k, []).append(v)

    sketch = AFTER["Listing 7.2"]
    assert got["greet0"] == ["Guest"] and got["greet1"] == ["Hello, Asha!/Clicks: 1"]
    assert all(x in sketch for x in got["greet2"][0].split("/")), (got["greet2"], sketch)
    assert [x.strip() for x in got["life"]] == AFTER["Listing 7.4"].splitlines(), got["life"]
    assert got["details"] == ["Wrong address."] * 2 + ["Student number 3"]
    assert got["prefs"] == ["No language chosen.", "Prefs.aspx", "True True 30", "Language: ne",
                            "No language chosen."], got["prefs"]
    assert got["courses"] == [r[1].strip("`") for r in table("| Action | Label shows |")], got["courses"]

    steps = [r[2] for r in table("| Step | Action | Expected result |")]
    app = got["app"]
    assert app[0] == "Login.aspx none" and steps[0] == "Login page"
    assert app[1] == "stays" and app[2] == "Login.aspx" and steps[1].startswith("Login page")
    assert steps[2] == f'"{app[3]}"' and steps[3] == f'"{app[4]}"', (steps, app)
    assert app[5] == "Students.aspx" and app[6].startswith("asha ")
    words = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five"}
    for step, shown in ((4, app[6]), (5, app[7])):
        assert steps[step] == f"{words[shown.count(',') + 1]} students", (steps[step], shown)
    assert app[8:] == ["Login.aspx", "Login.aspx"] and steps[6] == "Login page"
    assert got["q71"] == [find(r"The label shows (\d+) after every click")[0]] * 3
    assert got["a71"] == list(find(r"The label now shows (\d+), (\d+) and (\d+)\.")), got["a71"]
    assert got["a72"] == ["6", "", ""]
    print("ok  page classes on the stand-in: greeting, life cycle, cookies, session, whole application")


# ---------------------------------------------------------------- other checks
def check_console(tmp):
    for label, extra in (("Listing 7.19", {"hash": CODE["Listing 7.18"]}), ("Listing 7.25", {})):
        name = label[-2:]
        compile_(tmp, "c" + name, {"main": CODE[label], **extra})
        got = run(tmp, "c" + name)
        assert got == AFTER[label], f"{label}\n{got}"
    a = [int(x) for x in find(r"\$(\d+) \+ (\d+) \+ (\d+) \+ (\d+) \+ (\d+) = (\d+)\$")]
    b64 = lambda n: (n + 2) // 3 * 4
    salt, hsh, count = (re.search(p, CODE["Listing 7.18"])[1] for p in
                        (r"new byte\[(\d+)\]", r"GetBytes\((\d+)\)", r"Iterations = (\d+)"))
    assert a == [len(count), 1, b64(int(salt)), 1, b64(int(hsh)), 2 + len(count) + b64(int(salt)) + b64(int(hsh))], a
    assert [int(x) for x in find(r"stored text has (\d+) characters for the count, a dot, (\d+) for the salt, "
                                 r"a dot and (\d+) for")] == [a[0], a[2], a[4]]
    assert str(a[5]) == AFTER["Listing 7.19"].splitlines()[0]
    assert a[5] <= int(re.search(r"PasswordHash VARCHAR\((\d+)\)", CODE["Listing 7.16"])[1])
    assert find(r"recommended ([\d,]+) rounds")[0].replace(",", "") == count
    print("ok  output: Listing 7.19, Listing 7.25; length of the stored hash")


def check_rules(tmp):
    rows = [(*re.search(r'\("(.*?)", "(.*?)"\)', c).groups(), r.strip("`")) for c, r in table("| Call | Result |")]
    assert len(rows) == 3
    prog = ("using System;\n" + CODE["Listing 7.13"] + "class P { static void Main() {"
            + "".join(f'Console.WriteLine(AccountRules.PasswordOk("{u}", "{p}"));' for u, p, _ in rows) + "} }")
    compile_(tmp, "rules", {"m": prog})
    assert run(tmp, "rules").split() == [r for *_, r in rows]
    js = re.search(r"<script>(.*?)</script>", CODE["Listing 7.12"], re.S)[1].replace("<%= txtUser.ClientID %>", "txtUser")
    if shutil.which("node"):
        calls = "".join(f"document={{getElementById:()=>({{value:{json.dumps(u)}}})}};a={{Value:{json.dumps(p)}}};"
                        "checkPassword(null,a);console.log(a.IsValid?'True':'False');" for u, p, _ in rows)
        assert sh("node", "-e", "var document,a;" + js + calls).stdout.split() == [r for *_, r in rows]
        print("ok  password rule gives the same results in C# and JavaScript")
    else:
        print("--  JavaScript check skipped (no node)")


def messages(markup, values):
    """Messages of the validators, by the documented rule that only Required fails on empty input."""
    out = []
    for kind, at in controls(markup):
        if not kind.endswith("Validator"):
            continue
        v = values[at["ControlToValidate"]]
        if kind == "RequiredFieldValidator":
            ok = v.strip() != ""
        elif v.strip() == "":
            ok = True
        elif kind == "RegularExpressionValidator":
            ok = re.fullmatch(at["ValidationExpression"], v) is not None
        elif kind == "RangeValidator":
            assert at["Type"] == "Integer"
            ok = re.fullmatch(r"-?\d+", v) is not None and int(at["MinimumValue"]) <= int(v) <= int(at["MaximumValue"])
        elif kind == "CompareValidator" and "ControlToCompare" in at:
            ok = v == values[at["ControlToCompare"]]
        elif at.get("Operator") == "DataTypeCheck":
            assert at["Type"] == "Currency"
            ok = re.fullmatch(r"-?[\d,]+(\.\d{1,2})?", v) is not None
        elif kind == "CompareValidator":
            ok = re.fullmatch(r"-?\d+", v) is not None and int(v) > int(at["ValueToCompare"])
        else:
            ok = len(v) >= 10 and values["txtUser"].lower() not in v.lower()
        if not ok:
            out.append(at["ErrorMessage"])
    return out


def check_validators():
    mk = CODE["Listing 7.12"]
    boxes = ["txtUser", "txtEmail", "txtSemester", "txtPassword", "txtRepeat"]
    seen = {u: messages(mk, dict(zip(boxes, ["" if v == "(empty)" else v for v in vals])))
            for u, *vals in table("| User | User name |")}
    assert len(seen["A"]) == int(find(r"User A\*\* sees the (\d+) messages")[0]), seen["A"]
    for u in "BC":
        assert len(seen[u]) == int(find(rf"User {u}\*\* sees (\d+) messages")[0]), seen[u]
    sketch = next(c for l, c in BLOCKS if l == "text" and "-- Register --" in c)
    assert re.findall(r"^\|   - (.*?) *\|$", sketch, re.M) == seen["B"], seen["B"]
    row = {u: v for u, *v in table("| User | User name |")}
    assert len(row["B"][3]) == int(find(r"the password has (\d+) characters")[0]) and "*" * len(row["B"][3]) in sketch
    assert len(row["C"][0]) == int(find(r"`abc` has only (\d+) characters")[0])
    for mob, amt, n in (("9812345678", "5", 0), ("8812345678", "0", 2), ("981234567", "2.5", 2), ("", "", 2)):
        assert len(messages(CODE["Answer 7.3"], {"txtMobile": mob, "txtAmount": amt})) == n, (mob, amt)
    for amt, n in (("7000", 0), ("7000.50", 0), ("abc", 1), ("", 1)):
        assert len(messages(CODE["Answer 7.5"], {"txtMin": amt})) == n, amt
    fill = dict(zip(boxes, ["asha", "", "8", "monsoon-tea-7", "monsoon-tea-7"]))
    most = int(find(r"allows at most (\d+) characters on the server")[0])
    for n, bad in ((most, 0), (most + 1, 1)):
        assert len(messages(mk, {**fill, "txtEmail": "a" * (n - 8) + "@mail.np"})) == bad, n
    good = {"txtName": "Asha", "txtAge": "15", "txtMobile": "9812345678", "txtPassword": "x", "txtRepeat": "x", "txtUser": "-"}
    assert messages(CODE["Answer 12.1"], good) == [find(r'If the age is 15.*?summary shows "(.*?)"')[0]]
    for age, ok in (("16", True), ("60", True), ("61", False)):
        assert (messages(CODE["Answer 12.1"], {**good, "txtAge": age}) == []) is ok
    lo, hi, v = find(r'`MinimumValue="(\d)"`, `MaximumValue="(\d)"` and no `Type`.*?why the value (\d+) is accepted')
    assert lo <= v <= hi and not int(lo) <= int(v) <= int(hi)           # text order, number order
    print("ok  validator messages for users A, B, C and the answers")


def check_sql():
    u6 = HERE / "unit-06.md"
    if u6.is_file():                        # the rows must be those of Unit 6
        s = u6.read_text(encoding="utf-8")
        for i, n, sem, due, d in STUDENTS:
            assert re.search(rf"\({i},\s*N'{n}',\s*{sem},[^)]*?\b{due},\s*{d}\)", s), f"Unit 6 has another row for {n}"
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE Department (DeptId INT, DeptName TEXT)")
    db.execute("CREATE TABLE Student (StudentId INT, Name TEXT, Semester INT, Due REAL, DeptId INT)")
    db.executemany("INSERT INTO Department VALUES (?,?)", DEPTS)
    db.executemany("INSERT INTO Student VALUES (?,?,?,?,?)", STUDENTS)
    strings = lambda code: "".join(re.findall(r'"(.*?)"', code))
    db.executescript(CODE["Listing 7.16"].replace("USE CollegeDb;", ""))
    db.executescript(CODE["Answer 13.1"])
    stores = CODE["Listing 7.20"]
    ins = strings(re.search(r'const string sql = ("INSERT.*?);', stores, re.S)[1])
    row = {"user": "asha", "email": None, "semester": 8, "hash": "h"}
    db.execute(ins, row)
    for bad in (row, {**row, "user": "x", "semester": 9}):
        try:
            db.execute(ins, bad)
        except sqlite3.IntegrityError:
            continue
        raise AssertionError("WebUser accepted a wrong row")
    sel = strings(re.search(r'const string sql = ("SELECT PasswordHash.*?);', stores, re.S)[1])
    assert db.execute(sel, {"user": "asha"}).fetchone() == ("h",)
    assert db.execute(sel, {"user": "x' OR '1'='1"}).fetchone() is None
    find_sql = strings(re.search(r'const string sql =\s*("SELECT s\.StudentId.*?);', stores, re.S)[1])
    got = [[str(a), b, c, str(d), f"{e:.2f}"] for a, b, c, d, e in db.execute(find_sql, {"semester": 0})]
    page_ = next(c for l, c in BLOCKS if l == "text" and "Logged in as asha" in c)
    shown = [[x.strip() for x in ln.strip("|").split("|")] for ln in page_.splitlines() if ln.startswith("|")]
    heads = [at["HeaderText"] for k, at in controls(CODE["Listing 7.23"]) if k == "BoundField"]
    assert shown == [heads] + got, (shown, got)
    assert [at["DataField"] for k, at in controls(CODE["Listing 7.23"]) if k == "BoundField"] == \
        [c[0] for c in db.execute(find_sql, {"semester": 0}).description]
    assert [r[1] for r in db.execute(find_sql, {"semester": 8})] == list(find(r"chooses 8, only (\w+) and (\w+) remain"))
    due = strings(re.search(r"const string sql = (\".*?\");", CODE["Answer 7.4"])[1])
    n1, d1, n2, d2, limit = find(r"(\w+) \(([\d.]+)\) and (\w+) \(([\d.]+)\), in this order, appear for (\d+)")
    assert due in MD.split("## Answers")[0]
    assert [(n, f"{d:.2f}") for n, d in db.execute(due, {"min": int(limit)})] == [(n1, d1), (n2, d2)]
    q10 = re.search(r'"(SELECT Due.*?)"', CODE["Answer 10"])[1]
    assert f"{db.execute(q10, {'name': 'Sita'}).fetchone()[0]:.2f}" == find(r"`Sita owes ([\d.]+)`")[0]
    print("ok  SQL: list, filter, login, duplicate name, Answers 7.4 and 10")


# Facts that no code here can compute. Checked once against Microsoft's documentation and
# written out here, so that an accidental change in the notes is found.
# table header -> {first cell: the other cells; None = not checked}
TABLES = {
    "| Code | Meaning |": {"200": ["OK", None], "302": ["Found: go to another address", "After `Response.Redirect`"],
                           "404": ["Not found", None], "500": ["Error in the server code", None]},
    "| Point | GET |": {
        "Where the data goes": ["In the address, after `?`", "In the body of the request"],
        "Size": ["Short; ASP.NET accepts 2,048 characters of query string by default",
                 "Large; 4 MB by default in ASP.NET"],
        "Bookmark and share": ["Yes", "No"]},
    "| Point | Plain HTML element |": {
        "Class": ["None", "`HtmlInputText`", "`TextBox`"],
        "Keeps its value after a postback": ["No", "Yes, except a password", "Yes, except a password"]},
    "| Technique | Stored where |": {
        "ViewState": ["Hidden field in the page", "One page, one user", "Until the user leaves the page", None],
        "Cookie": ["In the browser", "One browser, all pages", "Until the browser closes, or a date you set", None],
        "Session": ["On the server", "One visitor, all pages", "Until 20 minutes without a request (default)", None],
        "Application": ["Memory of the server", "All users", "Until the application restarts", None],
        "Cache": ["Memory of the server", "All users", "Until it expires or memory is short", None]},
    "| Mode | Data is kept in |": {
        "`InProc` (default)": ["Memory of the web application", "Yes", "Fastest", "No"],
        "`StateServer`": ["A separate Windows service, ASP.NET State Service", "No", "Slower", "Yes"],
        "`SQLServer`": ["A SQL Server database", "No, and it can survive a restart of the server", "Slowest", "Yes"]},
    "| Point | Client side |": {
        "Runs in": ["The browser", "The web server"],
        "Can the user avoid it?": [None, "No"], "Can it use the database?": ["Not directly", None]},
    "| Point | Cookie | Session |": {
        "Stored in": ["The browser", "The server"], "Can the user read or change it?": ["Yes", "No"]},
    "| Danger | Protection |": {
        "Session fixation": ["A separate authentication cookie; a new session ID at login"]},
}
PHRASES = [
    "needs .NET Framework 4.7.2 or later", "Projects for .NET Framework 4.5 and later use **unobtrusive validation**",
    "In an Empty project for .NET Framework 4.5 or later", "with SHA-256 in 2023",
    "They do not change `ASP.NET_SessionId`.", "send a *separate*, protected authentication cookie",
    "The session ID in Listing 7.22 stays the same before and after the login.",
    "so the new session gets the same ID again",
    "`Abandon()` destroys the whole session when the current request ends",
    "`Response.Redirect` ends the request at once", "ViewState is encoded, not encrypted.",
    "throwing a `ThreadAbortException`", "A password box is an exception: for safety ASP.NET sends it back empty",
    "after `Page_Load` and just before the `Click` event", "Reading `Page.IsValid` in `Page_Load` throws an exception",
    "**the `Click` handler still runs**", "The default type is `String`.", "`MaxLength` is also only a browser check.",
    "A `Label` does *not* encode its `Text`.", "A `BoundField` encodes its values by default.",
    "run `USE master; DROP DATABASE CollegeDb;`, and then run Listings 6.1 and 7.16 again",
    "an **application pool** is a group of one or more sites",
]


def check_facts():
    for header, rows in TABLES.items():
        real = {r[0]: r[1:] for r in table(header)}
        for name, cells in rows.items():
            assert len(real[name]) == len(cells), (header, name)
            for want, cell in zip(cells, real[name]):
                assert want is None or want == cell, f"{header} {name}: {cell!r}, expected {want!r}"
    for p in PHRASES:
        assert p.lower() in MD.lower(), f"fact changed: {p}"
    # every repeat of a number must agree
    for pattern, want in ((r"(\d+) minutes without a request", "20"), (r"[Aa]bout (\d+) KB", "4"),
                          (r"\b(\d{3},\d{3})\b (?:PBKDF2 )?rounds", "600,000")):
        seen = re.findall(pattern, MD)
        assert seen and set(seen) == {want}, (pattern, seen)
    for kind in re.findall(r"^\| `(\w+Validator)` .*?\| (?:\*\*)?(Fails|Passes)", MD, re.M):
        assert (kind[1] == "Fails") == (kind[0] == "RequiredFieldValidator"), kind
    u6 = HERE / "unit-06.md"
    if u6.is_file():                        # what Listing 6.10 does to the sample data
        s = u6.read_text(encoding="utf-8")
        code = re.search(r"// Listing 6\.10 .*?```", s, re.S)[0]
        paid = int(re.search(r"PayFee\(1, (\d+)m\)", code)[1])
        assert 'AddStudent(5, "Gita"' in code
        assert STUDENTS[0][3] - paid == int(find(r"Sita owes only (\d+) and comes after Bikash")[0]) < STUDENTS[3][3]
    print("ok  fixed facts in tables and text")


def check_text():
    cfg = ET.fromstring(CODE["Listing 7.17"].split("?>", 1)[1])
    key = cfg.find("appSettings/add").attrib
    assert f'<add key="{key["key"]}" value="{key["value"]}" />' in MD.split("### A common lab error")[1].split("###")[0]
    session = ET.fromstring(CODE["Listing 7.9"])
    assert session.attrib == cfg.find("system.web/sessionState").attrib
    t = lambda s: datetime.strptime(s, "%H:%M")
    minutes = lambda n: timedelta(minutes=int(n))
    lim, a, b, c, end, wrong, late = find(r"The limit is (\d+) minutes\. Asha logs in at ([\d:]+), opens a page at ([\d:]+) and "
                                          r"another at ([\d:]+)\..*?ends at ([\d:]+), not at ([\d:]+)\. If she clicks at ([\d:]+)")
    assert lim == session.attrib["timeout"] and t(b) - t(a) < minutes(lim) and t(c) - t(b) < minutes(lim)
    assert t(end) == t(c) + minutes(lim) and t(wrong) == t(a) + minutes(lim) and t(late) > t(end)
    lim, r1, r2, r3, ask = find(r"timeout is (\d+) minutes\. A user sends requests at ([\d:]+), ([\d:]+) and ([\d:]+)\..*?at ([\d:]+)\?")
    last, end, at, new = find(r"\*\*Q6\.\*\* .*?last request is at ([\d:]+), so the session ends at ([\d:]+) .*?At ([\d:]+) .*?new end is ([\d:]+)")
    assert (last, at) == (r3, ask) and t(end) == t(r3) + minutes(lim) and t(at) < t(end) and t(new) == t(at) + minutes(lim)
    d = find(r"expires=(\w+, \d\d-\w+-\d{4} [\d:]+) GMT")[0]
    assert datetime.strptime(d, "%a, %d-%b-%Y %H:%M:%S").strftime("%a, %d-%b-%Y %H:%M:%S") == d
    steps = [r[0].strip("`") for r in table("| Step | What happens |")]
    assert steps == ["PreInit", "Init", "Restore", "Load", "Control events", "PreRender", "Save ViewState",
                     "Render", "Unload"], steps
    q7 = re.findall(r"^\d\. \*\*(.*?)\.\*\*", MD.split("**Q7.** Marking points")[1].split("**Q8.**")[0], re.M)
    assert q7 == steps, q7
    empty = {r[0].strip("`"): r[3] for r in table("| Control | Checks that |")}
    assert [k for k, v in empty.items() if "Fails" in v] == ["RequiredFieldValidator"] and len(empty) == 6
    print("ok  Web.config, timeouts, cookie date, order of the life cycle")


def main():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        (tmp / "rc.json").write_text(json.dumps({"runtimeOptions": {"tfm": f"net{TFM}", "framework": {
            "name": "Microsoft.NETCore.App", "version": runtime}}}))
        check_text()
        check_facts()
        check_sql()
        check_validators()
        check_console(tmp)
        check_rules(tmp)
        check_pages(tmp)
        if NET48:
            compile48(tmp)
        else:
            print("--  net48 compile skipped (reference assemblies are not in the NuGet cache)")


if __name__ == "__main__":
    main()
