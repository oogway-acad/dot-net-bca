"""Verify the code, outputs and numbers of Unit 6.

All code is taken from unit-06.md itself.
1. Every C# and VB.NET listing is compiled for .NET Framework 4.8 (C# 7.3) when
   its reference assemblies are in the NuGet cache, else against modern .NET.
   The designer half of the form is generated from the control table.
2. In-memory programs are run and compared with the ```text block after them.
3. The SQL script runs in SQLite, with the SQL Server-only words removed, to
   compute the numbers shown.
4. If Microsoft.Data.Sqlite is in the NuGet cache, the StudentDb methods also run
   on that stand-in database, to test their logic against the "Expected" blocks.

NOT covered: a real SQL Server, the stored procedure call, Access/MySQL/Oracle,
and the window itself. Needs `dotnet` on PATH; works offline.
"""
import json
import os
import re
import shutil
import sqlite3
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path

MD = Path(os.environ.get("UNIT_MD", Path(__file__).parent / "unit-06.md")).read_text(encoding="utf-8")
BLOCKS = re.findall(r"^```(\w+)\n(.*?)^```", MD, re.S | re.M)
ENV = dict(os.environ, DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_NOLOGO="1",
           DOTNET_SYSTEM_GLOBALIZATION_INVARIANT="1")


def sh(*args, cwd=None):
    return subprocess.run([str(a) for a in args], cwd=cwd, capture_output=True,
                          encoding="utf-8", timeout=100, env=ENV)


def label_of(code):
    m = re.search(r"(?://|'|--) ((?:Listing|Try|Answer|Question) [\d.]+)", code)
    return m and m[1]


CODE, OUT = {}, {}                          # label -> source, label -> text block after it
for i, (lang, code) in enumerate(BLOCKS):
    label = label_of(code)
    if lang in ("csharp", "vb", "sql", "xml"):
        assert label and label not in CODE, (label, code[:80])
        CODE[label] = code
        if i + 1 < len(BLOCKS) and BLOCKS[i + 1][0] == "text":
            OUT[label] = BLOCKS[i + 1][1]
OUT["Question 6"] = re.search(r"\*\*Q6\.\*\* Output: `(.*?)`", MD)[1] + "\n"
nums = sorted(int(k.split(".")[1]) for k in CODE if k.startswith("Listing"))
assert nums == list(range(1, 25)), nums

# class StudentDb with every "add to class StudentDb" listing inserted
parts = [c for c in CODE.values() if "add to class StudentDb" in c]
STUDENTDB = CODE["Listing 6.3"].replace("// later methods go here", "\n".join(parts))
assert len(parts) == 12, len(parts)
SOURCES = {"StudentDb": STUDENTDB, "SampleData": CODE["Listing 6.14"], "FilterText": CODE["Listing 6.22"],
           "AccessDemo": CODE["Listing 6.11"], "AnyDb": CODE["Listing 6.12"], "MedicineDb": CODE["Answer 16"]}
MEMORY = ["Listing 6.6", "Listing 6.15", "Listing 6.17", "Listing 6.20", "Listing 6.21",
          "Try 6.5", "Try 6.6", "Question 6", "Answer 12", "Answer 15"]
SERVER = ["Listing 6.10", "Answer 14"]

# toolchain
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
    "System.Drawing", "System.Windows.Forms", "Microsoft.VisualBasic")] if NET48 else CORE


def compile_(tmp, name, files, *opts, refs=REFS, lang="cs"):
    paths = []
    for n, text in files.items():
        p = tmp / f"{name}_{n}.{lang}"
        p.write_text(text, encoding="utf-8")
        paths.append(p.name)
    r = [f"/r:{x}" for x in refs]
    if lang == "vb":
        vb = next(x for x in refs if x.name in ("Microsoft.VisualBasic.dll", "Microsoft.VisualBasic.Core.dll"))
        args = [ROSLYN / "vbc.dll", "/nologo", "/noconfig", "/nostdlib", "/optionstrict+",
                f"/sdkpath:{refs[0].parent}", f"/vbruntime:{vb}", *r]
    else:
        args = [ROSLYN / "csc.dll", "/nologo", "/noconfig", "/nostdlib", *r]
        if not any(str(o).startswith("/langversion") for o in opts):
            args.append("/langversion:7.3")
    p = sh("dotnet", "exec", *args, "/shared", "/keepalive:20", f"/out:{name}.exe", *opts, *paths, cwd=tmp)
    assert p.returncode == 0 and "warning" not in p.stdout, f"{name}\n{p.stdout}"


def run(tmp, name, *args):
    p = sh("dotnet", "exec", "--runtimeconfig", tmp / "rc.json", tmp / f"{name}.exe", *args, cwd=tmp)
    assert p.returncode == 0, f"{name}: {p.stdout}{p.stderr}"
    return p.stdout


def same(label, got):
    assert got == OUT[label], f"{label}\n--- notes\n{OUT[label]}--- real\n{got}"


def designer():
    """The half the Visual Studio designer writes, from the control table of 6.7."""
    rows = re.findall(r"^\| (Form|TextBox|DataGridView|Button|Label) \| (\w+) \|[^|]*\| ?([^|]*?) ?\|$", MD, re.M)
    assert len(rows) == 8, rows
    kind = {"Load": "EventHandler", "Click": "EventHandler", "TextChanged": "EventHandler",
            "FormClosing": "FormClosingEventHandler", "DataError": "DataGridViewDataErrorEventHandler"}
    decl, init = "", ""
    for control, name, events in rows:
        target = "this" if control == "Form" else name
        if control != "Form":
            decl += f"private {control} {name};\n"
            init += f"{name} = new {control}();\n"
        for ev in filter(None, re.split(r",\s*", events)):
            init += f"{target}.{ev} += new {kind[ev]}({name}_{ev});\n"
    return ("using System; using System.Windows.Forms;\nnamespace CollegeForms { partial class StudentForm {\n"
            f"{decl}private void InitializeComponent() {{ {init} }} }} }}")


RUNNER = r"""
using System; using System.Linq; using System.Reflection;
class Runner { static void Main(string[] a) {
  for (int i = 0; i < int.Parse(a[0]); i++) {
    typeof(Runner).Assembly.GetType("P" + i).GetMethod("Main", BindingFlags.NonPublic | BindingFlags.Static).Invoke(null, null);
    Console.Write("@@@"); }
  Probe.Main(a.Skip(1).ToArray()); } }
"""

PROBE = r"""
using System; using System.ComponentModel; using System.Data; using System.IO; using System.Linq;
class Probe {
  static void Is(bool ok, string what) { if (!ok) throw new Exception("FALSE: " + what); }
  static void Throws<T>(Action a, string what) where T : Exception {
    try { a(); } catch (T) { return; } throw new Exception("no " + typeof(T).Name + ": " + what); }
  static DataTable St() { return SampleData.Create().Tables["Student"]; }
  public static void Main(string[] edges) {
    foreach (string edge in edges) {                       // edges of Figure 6.5
      string[] p = edge.Split('|');
      foreach (string one in p[2].Split(new[] { " or " }, StringSplitOptions.None)) {
        DataTable t = St(); DataRow r = null;
        switch (p[0]) {
          case "Detached": r = t.NewRow(); r["StudentId"] = 9; r["Name"] = "N"; r["DeptId"] = 1; break;
          case "Added": r = t.Rows.Add(9, "N", 1, 0m, 1); break;
          case "Unchanged": r = t.Rows.Find(1); break;
          case "Modified": r = t.Rows.Find(1); r["Due"] = 1m; break;
          case "Deleted": r = t.Rows.Find(1); r.Delete(); break; }
        Is(r.RowState.ToString() == p[0], "start " + edge);
        if (one.StartsWith("Rows.Add")) t.Rows.Add(r);
        else if (one.StartsWith("Accept")) t.AcceptChanges();
        else if (one.StartsWith("Reject")) t.RejectChanges();
        else if (one.StartsWith("Delete")) r.Delete();
        else if (one == "change a value") r["Due"] = 2m;
        else throw new Exception("unknown edge " + edge);
        Is(r.RowState.ToString() == p[1], edge + " gave " + r.RowState); } }
    DataTable a = St(); a.Rows.Add(9, "N", 1, 0m, 1); a.Rows.Find(1)["Due"] = 1m; a.Rows.Find(2).Delete();
    a.RejectChanges(); Is(a.Rows.Count == 4 && a.GetChanges() == null, "RejectChanges");
    DataTable b = St(); DataRow gone = b.Rows.Find(4); b.Rows.Remove(gone);
    Is(gone.RowState == DataRowState.Detached && b.Rows.Count == 3, "Remove");
    DataTable c = St(); c.PrimaryKey = new DataColumn[0];
    Throws<MissingPrimaryKeyException>(() => c.Rows.Find(3), "Find without key");
    DataTable d = St(); d.Rows.Find(1).Delete();
    Throws<DeletedRowInaccessibleException>(() => { object o = d.Rows[0]["Name"]; }, "deleted row");
    Is((string)d.Rows[0]["Name", DataRowVersion.Original] == "Sita", "original of deleted");
    DataTable e = St(); DataView v = new DataView(e); v.RowFilter = "DeptId = 2";
    ((IBindingList)v).RemoveAt(0);                         // what BindingSource.RemoveCurrent does
    Is(e.Rows[2].RowState == DataRowState.Deleted && e.Rows.Count == 4 && v.Count == 0, "RemoveCurrent");
    foreach (string s in new[] { "O'Neil", "50%", "a[b]*c", "%", "[", "x' OR '1'='1" }) {
      DataTable t = St(); t.Rows.Add(9, "zz" + s + "zz", 1, 0m, 1);
      DataView w = new DataView(t); w.RowFilter = "Name LIKE '%" + FilterText.Escape(s) + "%'";
      Is(w.Count == 1, "Escape " + s); }
    DataView q = new DataView(St());
    foreach (string f in new[] { "Semester IN (6, 8)", "Semester = 6 OR Semester = 8" }) {
      q.RowFilter = f; q.Sort = "Name"; Is(q.Count == 3 && (string)q[0]["Name"] == "Asha", f); }
    q.RowFilter = "Name LIKE 'S%'"; Is(q.Count == 1, "S%");
    q.RowFilter = "Semester = 8 AND Due > 0"; q.Sort = "Due DESC, Name"; Is(q.Count == 2, "AND");
    q.RowFilter = ""; Is(q.Count == 4 && q.ToTable().Rows.Count == 4, "empty filter");
    Is(new DataView(St(), "", "Name", DataViewRowState.CurrentRows).Find("Nobody") == -1, "view.Find -1");
    DataSet ds = SampleData.Create(); ds.WriteXml("college.xml", XmlWriteMode.WriteSchema);
    DataSet back = new DataSet(); back.ReadXml("college.xml");
    Is(back.Relations.Count == 1 && (decimal)back.Tables["Student"].Rows[0]["Due"] == 12000m, "XML");
    Is(typeof(DataException).IsAssignableFrom(typeof(ConstraintException))
       && typeof(DataException).IsAssignableFrom(typeof(NoNullAllowedException))
       && !typeof(DataException).IsAssignableFrom(typeof(DBConcurrencyException)), "exception types");
    Console.Write("probe ok");
  } }
"""

# SqlClient names mapped to SQLite, only to exercise the logic of the listings
SHIM = r"""
global using SqlConnection = Microsoft.Data.Sqlite.SqliteConnection;
global using SqlCommand = Microsoft.Data.Sqlite.SqliteCommand;
global using SqlDataReader = Microsoft.Data.Sqlite.SqliteDataReader;
global using SqlTransaction = Microsoft.Data.Sqlite.SqliteTransaction;
global using SqlParameter = Microsoft.Data.Sqlite.SqliteParameter;
global using SqlException = Microsoft.Data.Sqlite.SqliteException;
global using SqlDbType = Shim.Types;
using System; using System.Data; using System.Data.Common; using Microsoft.Data.Sqlite;
namespace Shim {
  public static class Types { public const SqliteType Int = SqliteType.Integer, NVarChar = SqliteType.Text, Decimal = SqliteType.Real; }
  public static class Ext { public static int Number(this SqliteException e) {
    switch (e.SqliteExtendedErrorCode) { case 1555: return 2627; case 787: case 275: return 547; default: return -1; } } }
}
namespace System.Data.SqlClient {
  public class SqlDataAdapter : DbDataAdapter {
    public SqlDataAdapter(string sql, SqliteConnection c) { SelectCommand = new SqliteCommand(sql, c); }
    public event EventHandler<RowUpdatingEventArgs> Updating;
    protected override void OnRowUpdating(RowUpdatingEventArgs e) {
      Updating?.Invoke(this, e);
      if (e.Command != null) foreach (SqliteParameter p in e.Command.Parameters) p.Size = -1; } }   // do not cut text
  public class SqlCommandBuilder : DbCommandBuilder {
    public SqlCommandBuilder(SqlDataAdapter a) { DataAdapter = a; }
    protected override void ApplyParameterInfo(DbParameter p, DataRow r, StatementType t, bool w) { }
    protected override string GetParameterName(int i) { return "@p" + i; }
    protected override string GetParameterName(string n) { return "@" + n; }
    protected override string GetParameterPlaceholder(int i) { return "@p" + i; }
    protected override void SetRowUpdatingHandler(DbDataAdapter a) {
      ((SqlDataAdapter)a).Updating += (s, e) => RowUpdatingHandler(e); } }
}
"""

DRIVER = r"""
using System; using System.Data; using System.Linq; using CollegeApp;
class Driver {
  static void Is(bool ok, string what) { if (!ok) throw new Exception("FALSE: " + what); }
  static void Main(string[] a) {
    if (a[0] == "test") { StudentDb.TestConnection(); return; }
    if (a[0].EndsWith("rogram")) { typeof(Driver).Assembly.GetType("CollegeApp." + a[0]).GetMethod("Main",
      System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Static).Invoke(null, null); return; }
    if (a[0] == "avg") { StudentDb.ShowAverageDue(1); StudentDb.ShowAverageDue(9); return; }
    Is(StudentDb.CountByName("x' OR '1'='1") == 0 && StudentDb.CountByName("Sita") == 1, "CountByName");
    DataTable t = StudentDb.LoadStudents();
    Is(t.PrimaryKey.Length == 1 && !t.Columns["Name"].AllowDBNull && t.Rows.Count == 4, "AddWithKey");
    DataTable other = StudentDb.LoadStudents();
    t.Rows.Find(2)["Due"] = 1500; t.Rows.Find(4).Delete();
    t.Rows.Add(5, "Gita", 2, null, 8000, 2);
    Console.WriteLine(StudentDb.SaveStudents(t));
    Is(t.GetChanges() == null && StudentDb.CountStudents() == 4, "all accepted");
    DataTable now = StudentDb.LoadStudents();
    Is(Convert.ToDecimal(now.Rows.Find(2)["Due"]) == 1500m && now.Rows.Find(4) == null && now.Rows.Find(5) != null, "saved");
    other.Rows.Find(2)["Due"] = 99;
    try { StudentDb.SaveStudents(other); Is(false, "concurrency"); } catch (DBConcurrencyException) { }
    now.Rows.Find(1)["Due"] = 100; Is(StudentDb.SaveDues(now) == 1, "SaveDues");
    now.Rows.Find(1).Delete();
    try { StudentDb.SaveDues(now); Is(false, "SaveDues delete"); } catch (InvalidOperationException) { }
    now.RejectChanges(); now.Rows.Find(1)["Due"] = 50; now.AcceptChanges();
    Is(StudentDb.SaveStudents(now) == 0, "AcceptChanges trap");
    Is(StudentDb.PayFee(1, 60m) && !StudentDb.DeleteStudent(77), "pay, delete unknown");
    try { StudentDb.DeleteStudent(1); Is(false, "FK"); } catch (InvalidOperationException) { }
    Is(StudentDb.DeleteStudent(5), "delete"); StudentDb.PrintFeeReport();
    string cs = StudentDb.ConnStr;                         // Answer 16
    using (SqlConnection c = new SqlConnection(cs)) { c.Open(); new SqlCommand(
      "CREATE TABLE Medicine (MedId INT PRIMARY KEY, Name TEXT, Stock INT); CREATE TABLE Sale (MedId INT, Qty INT);"
      + "INSERT INTO Medicine VALUES (1, 'A', 10)", c).ExecuteNonQuery(); }
    Is(MedicineDb.Sell(cs, 1, 4) && !MedicineDb.Sell(cs, 1, 7), "Sell");
    using (SqlConnection c = new SqlConnection(cs)) { c.Open(); Is(Convert.ToInt32(new SqlCommand(
      "SELECT Stock * 10 + (SELECT COUNT(*) FROM Sale) FROM Medicine", c).ExecuteScalar()) == 61, "one sale"); }
  } }
"""


def sqlite_script():
    sql = CODE["Listing 6.1"]
    sql = re.sub(r"^(CREATE DATABASE.*|USE .*|GO)$", "", sql, flags=re.M)
    return sql.replace("N'", "'").replace("INT IDENTITY(1,1) PRIMARY KEY", "INTEGER PRIMARY KEY").replace(
        "GETDATE()", "CURRENT_TIMESTAMP")


def check_sql():
    db = sqlite3.connect(":memory:")
    db.executescript(sqlite_script())
    rows = db.execute("SELECT StudentId, Name, Semester, Phone, Due, DeptId FROM Student").fetchall()
    # same data in the script, in SampleData and in the window sketch
    sample = re.findall(r'st\.Rows\.Add\((\d), "(\w+)", (\d), (\d+)m, (\d)\)', CODE["Listing 6.14"])
    assert [(r[0], r[1], r[2], r[4], r[5]) for r in rows] == [(int(a), b, int(c), int(d), int(e)) for a, b, c, d, e in sample]
    sketch = re.findall(r"^\| \| (\d) +\| (\w+) +\| (\d) +\| (\d*) +\| ([\d.]+) +\| (\d) +\| \|$", MD, re.M)
    assert sketch == [(str(r[0]), r[1], str(r[2]), r[3] or "", f"{r[4]:.2f}", str(r[5])) for r in rows], sketch
    # injection: each query of Listing 6.6
    q = OUT["Listing 6.6"].splitlines()
    assert len(db.execute(q[0]).fetchall()) == 1
    try:
        db.execute(q[1])
        raise AssertionError("O'Neil query ran")
    except sqlite3.OperationalError:
        pass
    n = int(re.search(r"returns \*all (\d+) students\*", MD)[1])
    assert len(db.execute(q[2]).fetchall()) == n == len(rows)
    assert not db.execute("SELECT * FROM Student WHERE Name = ?", ("x' OR '1'='1",)).fetchall()
    assert len(db.execute("SELECT 1 FROM Student WHERE StudentId = 5 OR 1=1").fetchall()) == 4
    assert "and finds 0 rows" in MD and "this method should return 0" in MD
    # stored procedure: its SELECT
    proc = re.search(r"SELECT @total = (COUNT.*);", CODE["Listing 6.8"])[1].replace("@deptId", "1")
    assert db.execute("SELECT " + proc).fetchone()[0] == int(re.search(r"`CountByDept\(1\)` should return (\d+)", MD)[1])
    avg = db.execute("SELECT AVG(Due) FROM Student WHERE DeptId = 1").fetchone()[0]
    assert avg == float(re.search(r"`Average due: Rs\. ([\d.]+)`", MD)[1])
    total = db.execute("SELECT SUM(Due) FROM Student").fetchone()[0]
    assert f"Total due: {total}\n" in OUT["Listing 6.15"]
    print("ok  SQL script, sample data, injection, sums")


def check_text():
    sums = [s for s in re.findall(r"\$([^$\n]+)\$", MD) if "=" in s and re.match(r"^[(\d]", s)]
    assert len(sums) == 5, sums
    for s in sums:
        left, right = s.split("=")
        assert re.fullmatch(r"[\d+\-*/(). ]+", left), s
        assert Decimal(str(eval(left))) == Decimal(right.strip()), s
    assert "12000 - 5000 = 7000" in MD and "Rs. 7000.00" in OUT["Listing 6.10"]
    saved = re.search(r"`Update` returns \$[^$]*= (\d)\$", MD)[1]
    assert f'"{saved} row(s) saved"' in MD and f"Rows to save: {saved}\n" in OUT["Listing 6.17"]
    assert f"adapter.Update(t);      // {saved} for" in MD and f"To save: {saved}\n" in OUT["Answer 15"]
    assert f"here {OUT['Answer 12'].split(': ')[1].split()[0]}, while `products.Rows.Count` is still 4" in MD
    marks = re.findall(r"\*\*(Q\d+)\.\*\* Marking points:\n\n((?:- .*\n)+)", MD)
    total = dict(re.findall(r"\*\*(Q\d+)\.\*\*.*?\*\[(\d+) marks", MD.split("## Answers")[0], re.S))
    for q, text in marks:
        got = sum(float(m) * (3 if "each" in e else 1) for m, e in re.findall(r"\(([\d.]+) marks?( each)?\)", text))
        assert got == float(total[q]), (q, got)
    assert len(marks) == 9
    cfg = ET.fromstring(CODE["Listing 6.2"].split("?>", 1)[1]).find("connectionStrings/add")
    assert cfg.get("name") == "CollegeDb" and cfg.get("providerName") == "System.Data.SqlClient"
    assert f'`{cfg.get("connectionString")}`' in MD
    print("ok  arithmetic, marks, App.config")


def check_facts():
    """Facts stated only in tables and prose, against the data, real output or documented values."""
    def said(pattern):
        found = re.findall(pattern, MD)
        assert len(found) == 1, (len(found), pattern)
        return found[0]

    # documented SQL Server error numbers: table, code and prose
    known = {"2627": "primary key", "547": "foreign key", "4060": "cannot be opened", "18456": "Login failed"}
    table = dict(re.findall(r"^\| (\d{3,5}) \| (.*) \|$", MD, re.M))
    assert table.keys() == known.keys() and all(known[n] in table[n] for n in known), table
    assert set(re.findall(r"ex\.Number == (\d+)", MD)) == {"2627", "547"}
    prose = re.findall(r"(?:[Ee]rror |error \(|reports |for example |\bor )(\d{3,5})\b", MD)
    assert len(prose) == 6 and set(prose) == set(known), prose
    assert said(r"taken \(error (\d+)\)") == said(r"the server reports (\d+)") == "2627"
    assert said(r"foreign key error \((\d+)\)") == said(r"\nThe method.*Error (\d+) means") == "547"
    assert said(r"for example (\d+) \(the database cannot") == "4060" and said(r"or (\d+) \(login failed") == "18456"

    # what the Execute methods return; the documented -1
    row = said(r"\| `ExecuteNonQuery\(\)` \| (.*) \|\n")
    assert row.endswith("Number of rows affected, as `int`; -1 for statements such as `CREATE TABLE`"), row
    assert said(r"returns the rows affected \((-?\d+) for statements such as `CREATE TABLE`\)") == "-1"
    assert "First column of the first row" in said(r"\| `ExecuteScalar\(\)` \| (.*) \|\n")
    assert "`SqlDataReader`" in said(r"\| `ExecuteReader\(\)` \| (.*) \|\n")
    form = CODE["Listing 6.23"]                                     # must also be able to clear Cancel
    assert "e.Cancel = !OkToDiscard(e.Cancel);" in form and "!invalid && EndEdits()" in form

    # documented defaults and results; the DataView.Find and Detached cases are also run in PROBE
    assert said(r"after about (\d+) such calls \(the default pool size\)") == "100"
    assert said(r"`e\.RowIndex` is (-?\d+) for the header") == "-1"
    assert said(r"returns an index, or (-?\d+)\.") == "-1"
    assert said(r"Deleting an `Added` row makes it `(\w+)`") == "Detached"
    assert said(r"deleting an `Added` row only (\w+) it") == "detaches"
    assert "  Added --> Detached : Delete()\n" in MD

    # RowState table and its repeat in Answer 15: state -> command
    sends = {"Unchanged": "n", "Added": "`INSERT`", "Modified": "`UPDATE`", "Deleted": "`DELETE`", "Detached": "n"}
    rows = re.findall(r"^\| `(Unchanged|Added|Modified|Deleted|Detached)` \|[^|]*\| (.*) \|$", MD, re.M)
    assert len(rows) == 10 and all(c.startswith(sends[s]) for s, c in rows), rows

    # sample data quoted in prose
    data = {n: (int(i), int(sem), int(due)) for i, n, sem, due in
            re.findall(r'st\.Rows\.Add\((\d), "(\w+)", (\d), (\d+)m', CODE["Listing 6.14"])}
    assert int(said(r"the database keeps (\d+)\. No error")) == data["Sita"][2]
    assert int(said(r"original values \(due (\d+)\)")) == data["Ram"][2]
    assert int(said(r"Asha owes (\d+)")) == data["Asha"][2]
    assert int(said(r"Ram is `Modified`: an `UPDATE` is sent for student (\d)")) == data["Ram"][0]
    assert int(said(r"Bikash is `Deleted`: a `DELETE` is sent for student (\d)")) == data["Bikash"][0]
    assert said(r"is false for (\d+), no row") == said(r"PayFee\(3, (\d+)m\)")
    assert said(r"because number (\d) is taken") == said(r'AddStudent\((\d), "Hari"')
    assert said(r"puts (\d) students") == said(r"gives \$[^$]*= (\d)\$ students") == str(len(data))

    # Try 6.5 and Q6 prose against the real states printed by the programs
    ids = [1, 2, 3, 4, 6]
    state = dict(zip(ids, OUT["Try 6.5"].split()))
    assert len(OUT["Try 6.5"].split()) == 5
    by = lambda s: [i for i in ids if state[i] == s]
    nums = lambda t: [int(x) for x in re.findall(r"\d+", t)]
    assert nums(said(r"Rows (\d and \d) stay `Unchanged`")) == by("Unchanged")
    assert nums(said(r"two `DELETE` commands \((\d and \d)\)")) == by("Deleted")
    ins = nums(said(r"one `INSERT` \((\d, with due \d+)\)"))
    assert ins == by("Added") + nums(said(r'Find\(6\)\["Due"\] = (\d+)m`'))
    for i, s in re.findall(r"Row (\d) is (?:first `Modified` and then )?`(\w+)`", MD):
        assert state[int(i)] == s, (i, s)
    rows_, changed = OUT["Question 6"].split()
    assert said(r"So `Rows\.Count` is (\d)\.") == rows_ and said(r"so its count is (\d)\.") == changed
    assert said(r"Soap has (\d+) pieces") == said(r'"Soap", (\d+)\)')
    assert said(r"`Text: Search:`") and '> 8' in CODE["Listing 6.24"] and "must be 1 to 8" in CODE["Listing 6.24"]

    # documented parameter styles: namespace -> placeholder
    style = {"System.Data.SqlClient": "@name", "System.Data.OleDb": "?", "System.Data.Odbc": "?",
             "MySql.Data.MySqlClient": "@name", "Oracle.ManagedDataAccess.Client": ":name"}
    got = dict(re.findall(r"^\| [^|]+ \| `([\w.]+)`, [^|]*\| `\w+Connection` \| `(\S+)`, matched", MD, re.M))
    assert got == style, got
    print("ok  facts in prose and tables")


def check_standin(tmp):
    pick = lambda p: (sorted(NUGET.glob(p)) or [None])[-1]
    natives = [p for p in NUGET.glob("sqlitepclraw.lib.e_sqlite3/*/runtimes/*/native/*e_sqlite3.*")
               if p.parts[-3] == re.search(r"RID:\s*(\S+)", sh("dotnet", "--info").stdout)[1]
               or p.parts[-3] in ("linux-x64", "win-x64") and (os.name == "nt") == p.parts[-3].startswith("win")]
    dlls = [pick("microsoft.data.sqlite.core/*/lib/net8.0/Microsoft.Data.Sqlite.dll"),
            pick("sqlitepclraw.core/*/lib/netstandard2.0/SQLitePCLRaw.core.dll"),
            pick("sqlitepclraw.provider.e_sqlite3/*/lib/net6.0/SQLitePCLRaw.provider.e_sqlite3.dll"),
            pick("sqlitepclraw.bundle_e_sqlite3/*/lib/netstandard2.0/SQLitePCLRaw.batteries_v2.dll")]
    if not all(dlls) or not natives:
        print("--  stand-in database skipped (Microsoft.Data.Sqlite is not in the NuGet cache)")
        return
    for f in dlls + natives[-1:]:
        shutil.copy(f, tmp)
    refs = CORE + dlls
    adapt = lambda s: s.replace("ex.Number", "Shim.Ext.Number(ex)").replace("using System.Configuration;", "").replace(
        'ConfigurationManager.ConnectionStrings["CollegeDb"].ConnectionString',
        '"Data Source=" + Environment.GetCommandLineArgs().Last() + ";Foreign Keys=True;Pooling=False"').replace(
        "using System.Data.SqlClient;", "using System.Data.SqlClient; using System.Linq;")
    compile_(tmp, "standin", {"shim": SHIM, "db": adapt(STUDENTDB), "med": adapt(SOURCES["MedicineDb"]), "drv": DRIVER,
                              **{f"srv{n}": adapt(CODE[l]) for n, l in enumerate(SERVER)}},
             "/langversion:latest", "/nowarn:CS1701", "/main:Driver", refs=refs)

    def go(mode):
        f = tmp / "college.db"
        f.unlink(missing_ok=True)
        con = sqlite3.connect(f)
        con.executescript(sqlite_script())
        con.close()
        return run(tmp, "standin", mode, f)

    assert go("test").replace("main", "CollegeDb") == OUT["Listing 6.3"]
    assert go("avg") == "Average due: Rs. 6500.00\nno students\n"
    assert go("all").startswith("3\n")
    for n, l in enumerate(SERVER):
        same(l, go(re.search(r"^ +class (\w+)", CODE[l], re.M)[1]))
    print("ok  StudentDb methods on the SQLite stand-in")


def main():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        (tmp / "rc.json").write_text(json.dumps({"runtimeOptions": {"tfm": f"net{TFM}", "framework": {
            "name": "Microsoft.NETCore.App", "version": runtime}}}))
        check_sql()
        check_text()
        check_facts()

        # all in-memory programs go into one assembly; class Program gets a different name in each
        files = {"run": RUNNER, "probe": PROBE, "s": SOURCES["SampleData"], "f": SOURCES["FilterText"]}
        for n, label in enumerate(MEMORY):
            assert len(re.findall(r"^class Program$", CODE[label], re.M)) == 1, label
            files[f"m{n}"] = CODE[label].replace("class Program", f"class P{n}")
        compile_(tmp, "memory", files, "/main:Runner")
        edges = [f"{a}|{b}|{w.strip()}" for a, b, w in re.findall(r"^  (\w+) --> (\w+) : (.*)$", MD, re.M)]
        assert len(edges) == 9, edges
        outputs = run(tmp, "memory", len(MEMORY), *edges).split("@@@")
        for label, got in zip(MEMORY, outputs):
            same(label, got)
        assert outputs[len(MEMORY)] == "probe ok"
        print("ok  output:", ", ".join(MEMORY))
        print("ok  RowState diagram, DataView rules, exceptions")

        if NET48:
            compile_(tmp, "all48", {
                **SOURCES, **{f"srv{n}": CODE[l] for n, l in enumerate(SERVER)},
                "form": CODE["Listing 6.23"].replace("private static void ShowError", CODE["Listing 6.24"] + "\nprivate static void ShowError"), "designer": designer(),
                "q13": "using System; using System.Data.SqlClient; static class X { static string ConnStr = \"\";\n"
                       + CODE["Question 13"] + "}"}, "/t:library")
            compile_(tmp, "vb48", {"vb": CODE["Listing 6.13"]}, "/t:library", lang="vb")
            print("ok  SqlClient, OleDb, form and VB.NET listings compile for net48")
        else:
            print("--  net48 compile skipped (reference assemblies are not in the NuGet cache)")
        check_standin(tmp)


if __name__ == "__main__":
    main()
