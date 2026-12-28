# Unit 6: Data Access Using ADO.NET

## Learning objectives
By the end of this unit you will be able to:

1. Compare classic ADO with ADO.NET. *(Understand)*
2. Explain the ADO.NET architecture: provider objects, disconnected objects and connection strings. *(Understand)*
3. Write C# code that reads and changes SQL Server data safely with connection, command, parameter, data reader and transaction objects. *(Apply)*
4. Build and fill a DataSet with tables, keys and relations. *(Apply)*
5. Add, modify and delete rows in a DataSet, predict each RowState, and save the changes. *(Analyse)*
6. Filter and sort rows with a DataView. *(Apply)*
7. Create a Windows form that edits a database table through a DataGridView. *(Create)*

## Before you start
- SQL: `CREATE TABLE`, `SELECT`, `INSERT`, `UPDATE`, `DELETE`, primary and foreign keys (DBMS course).
- Exceptions: `try`, `catch`, `finally` (Section 2.8). Interfaces (Section 4.4).
- Forms, controls, events and dialog boxes (Unit 5).

::: check
1. Which clause decides which rows an SQL `UPDATE` changes? What happens if you forget it?
2. Why is `finally` a good place to close a file or a connection?
3. A variable has the type of an interface. Which objects can it hold?
:::

## The big picture
The accounts office of a college in Biratnagar keeps fee dues in an Excel file. Two clerks edit two copies, and one evening the copies disagree. The data should be in one database. But the clerks do not write SQL. They need a window with a table, a search box and a **Save** button.

You can already build the window (Unit 5) and write the SQL. ADO.NET is the bridge between them. This unit first talks to the database directly: open, send a command, read, close. Then it copies rows into memory, changes them there and sends back only the changes. At the end you join both to a grid and have the clerks' program.

Figure 6.1 shows the topics.

```mermaid
%% caption: Figure 6.1 — Concept map of Unit 6
mindmap
  root((ADO.NET))
    6.1 ADO and ADO.NET
    6.2 Overview
      Providers
      Connection strings
    6.3 Connected work
      Command
      DataReader
      Parameters
      Transaction
    6.4 DataSet
      DataTable
      DataAdapter
    6.5 Changing rows
      RowState
      Update
    6.6 DataView
    6.7 DataGridView
```

**About the results.** Programs that work only in memory (Sections 6.4 to 6.6) were run, and their output is real. Listings that need SQL Server or a window were compiled for .NET Framework 4.8 but not run there. Their results are marked "Expected"; confirm them on a lab PC. [verify] The logic of most `StudentDb` methods was also tested on another database engine, SQLite.

## 6.1 Comparison between ADO and ADO.NET
An old Visual Basic 6 billing program holds a connection open all day for each of its 40 users, although most of them only look at the screen. Each idle connection costs server memory, and it breaks if the network drops. Could the programs work on a copy of the rows and connect only for a moment? That question shaped ADO.NET.

::: definition
**ADO** (ActiveX Data Objects) is Microsoft's older data access library, used from Visual Basic 6 and classic ASP. It is built on **COM** (Component Object Model), the Windows standard for sharing unmanaged components. Its main data object is the **Recordset**: the rows of one query result, with a cursor that marks the current row.

**ADO.NET** is the part of the .NET Framework class library that connects programs to databases and other data sources. Its main namespaces are `System.Data` and `System.Data.SqlClient`.

In **connected** data access the connection stays open while you use the data. In **disconnected** access you copy the data to memory, close the connection, and work on the copy.
:::

| Criterion | ADO | ADO.NET |
|---|---|---|
| Built on | COM, unmanaged code | .NET Framework, managed code |
| Main data object | Recordset | DataReader (connected), DataSet (disconnected) |
| Usual style | Connected. A disconnected Recordset is possible but needs extra settings | Both styles, with separate classes for each |
| Tables held | One result; related data is usually joined by SQL | A DataSet holds many tables and the relations between them |
| Reading | Forward only by default; other cursor types also move back (`MovePrevious`) | DataReader goes only forward; DataSet rows are reached by index, like an array |
| XML | Can save a Recordset as XML in one fixed format | Built in: a DataSet reads and writes XML and its schema |
| Passing data between programs | By COM, which firewalls often block | As XML text, which any platform can read |
| Data types | COM types, converted at each call | CTS types, no conversion between .NET languages |
| Database access | OLE DB providers | .NET data providers, for example SqlClient |
| Errors | `Errors` collection, `On Error` | Exceptions, `try … catch` |

(**OLE DB** is an older COM standard for data drivers. **XML** stores data as text between tags.)

The short story: ADO has one object, the Recordset, that tries to do every job. ADO.NET divides the job. One class reads fast; another holds data offline.

::: {.example title="Which style suits each task?"}
1. *Print 5,000 receipts, once.* Each row is read once, in order, and nothing is changed. Connected reading is enough, and only one row at a time is in memory.
2. *A clerk edits dues for twenty minutes.* Holding a connection for twenty minutes wastes a server resource. Copy the rows, disconnect, edit, then connect again for a second to save.
3. *Send fees with their students to another office as a file.* Two related tables must travel together. A DataSet holds both and writes them as XML.
:::

::: misconception
**"ADO.NET is the next version of ADO."** The name suggests it. But ADO.NET is a new design with different classes, and it has no Recordset. Old ADO code must be rewritten, not only recompiled. (A .NET program can still call the old library through COM interop.)
:::

::: keyidea
ADO is a COM library centred on the mostly connected Recordset; ADO.NET is managed, with one set of classes for connected work and another for disconnected work and XML.
:::

::: check
1. A friend says: "ADO could not work disconnected at all." Correct this statement.
2. Why does it help a busy server when 40 clerks work disconnected?
:::

## 6.2 ADO.NET Concept and Overviews
SQL Server, Oracle and MySQL each speak their own network language. Must you learn a new library for each? No: you learn one pattern, and a *provider* does the translation.

::: definition
A **.NET data provider** is a set of classes that lets ADO.NET talk to one kind of data source. Its four main objects are:

- **Connection**: the link to the database;
- **Command**: one SQL statement or stored procedure to run;
- **DataReader**: a fast, forward-only, read-only stream of result rows;
- **DataAdapter**: the bridge that fills a DataSet and sends its changes back.

A **DataSet** is an in-memory store of tables (`DataTable`) and relations. It belongs to `System.Data`, not to any provider.
:::

```mermaid
%% caption: Figure 6.2 — ADO.NET architecture
flowchart TB
  DB[("Database")] <--> CN["Connection"]
  subgraph P["Data provider (connected)"]
    CN --> CM["Command"]
    CM --> DR["DataReader"]
    CM <--> DA["DataAdapter"]
  end
  subgraph D["System.Data (disconnected)"]
    DS["DataSet: DataTables, DataRelations"] --> DV["DataView"]
  end
  DR --> APP["Your program"]
  DA <-- "Fill / Update" --> DS
  DV --> APP
```

Figure 6.2 has two paths. One path is connected: command, reader, program. In the other path the DataAdapter fills a DataSet. The program then works on the DataSet, or on a view of it, while the connection is closed. The DataSet never touches the database itself, so it does not care which DBMS the rows came from.

| Object | Provider class for SQL Server | Key members |
|---|---|---|
| Connection | `SqlConnection` | `Open()`, `Close()`, `BeginTransaction()` |
| Command | `SqlCommand` | `CommandText`, `Parameters`, `ExecuteReader()` |
| DataReader | `SqlDataReader` | `Read()`, `GetInt32(i)`, `IsDBNull(i)` |
| DataAdapter | `SqlDataAdapter` | `Fill()`, `Update()` |

### Create the sample database
All examples use one small database. SQL Server **Express** is the free edition. **LocalDB** is a lighter form of it that comes with Visual Studio and starts by itself when a program connects. If it is missing, open Visual Studio Installer and add the workload **Data storage and processing**. If the first connection times out, wait a few seconds and try again.

1. In Visual Studio choose **View > SQL Server Object Explorer**.
2. Expand **SQL Server**, right-click **(localdb)\\MSSQLLocalDB** and choose **New Query**.
3. Paste the script and click **Execute** (the green triangle).

```sql
-- Listing 6.1 - CollegeDb.sql
CREATE DATABASE CollegeDb;
GO
USE CollegeDb;
GO
CREATE TABLE Department (
    DeptId    INT          NOT NULL PRIMARY KEY,
    DeptName  NVARCHAR(50) NOT NULL
);
CREATE TABLE Student (
    StudentId INT           NOT NULL PRIMARY KEY,
    Name      NVARCHAR(50)  NOT NULL,
    Semester  INT           NOT NULL,
    Phone     NVARCHAR(15)  NULL,
    Due       DECIMAL(10,2) NOT NULL DEFAULT 0 CHECK (Due >= 0),
    DeptId    INT           NOT NULL REFERENCES Department(DeptId)
);
CREATE TABLE Payment (
    PaymentId INT IDENTITY(1,1) PRIMARY KEY,   -- SQL Server numbers the rows
    StudentId INT           NOT NULL REFERENCES Student(StudentId),
    Amount    DECIMAL(10,2) NOT NULL,
    PaidOn    DATETIME      NOT NULL DEFAULT GETDATE()
);
INSERT INTO Department (DeptId, DeptName) VALUES (1, N'BCA'), (2, N'BBA');
INSERT INTO Student (StudentId, Name, Semester, Phone, Due, DeptId) VALUES
    (1, N'Sita',   8, N'9800000001', 12000, 1),
    (2, N'Ram',    6, N'9800000002',     0, 1),
    (3, N'Asha',   8, NULL,           5000, 2),
    (4, N'Bikash', 4, N'9800000004',  7500, 1);
```

`GO` is not SQL. It tells the query window to send the lines above it as one batch, so you cannot use it inside a C# command. `N'…'` is Unicode text, so names in Nepali script are stored correctly.

### Connection strings
::: definition
A **connection string** is text made of `key=value` pairs, separated by semicolons, that tells a provider where the database is and how to log in.
:::

| Situation | Connection string |
|---|---|
| LocalDB, Windows login | `Server=(localdb)\MSSQLLocalDB;Database=CollegeDb;Integrated Security=True` |
| SQL Express on this PC, Windows login | `Server=.\SQLEXPRESS;Database=CollegeDb;Integrated Security=True` |
| SQL Server on a lab server, SQL login | `Server=LABSERVER;Database=CollegeDb;User ID=feeapp;Password=…` |

`Server` (also written `Data Source`) is the machine and the instance; a dot means "this PC". `Database` is also written `Initial Catalog`. There are two ways to log in:

- **Windows authentication** (`Integrated Security=True`) uses the Windows account that runs the program. No password is written anywhere, so prefer it.
- **SQL Server authentication** uses a login name and password stored in SQL Server. It is needed when the users have no Windows account that the server knows.

Keep the string outside the code, in the project file **App.config**. When the server changes, you edit one text file and do not recompile.

```xml
<?xml version="1.0" encoding="utf-8"?>
<!-- Listing 6.2 - App.config -->
<configuration>
  <connectionStrings>
    <add name="CollegeDb"
         connectionString="Server=(localdb)\MSSQLLocalDB;Database=CollegeDb;Integrated Security=True"
         providerName="System.Data.SqlClient" />
  </connectionStrings>
</configuration>
```

If your App.config already has a `<startup>` element, keep it and add only `<connectionStrings>`. The build copies this file next to the program as `CollegeApp.exe.config`. Anyone who can read that file can read a password in it, which is one more reason for Windows authentication.

`ConfigurationManager` reads the file. Its assembly is not referenced at first: right-click **References > Add Reference > Assemblies > Framework** and tick **System.Configuration**.

Create a **Console App (.NET Framework)** named `CollegeApp`, change App.config, and add this class with **Project > Add Class**:

```csharp
// Listing 6.3 - StudentDb.cs
using System;
using System.Configuration;
using System.Data;
using System.Data.SqlClient;

namespace CollegeApp
{
    static class StudentDb
    {
        public static string ConnStr =>
            ConfigurationManager.ConnectionStrings["CollegeDb"].ConnectionString;

        public static void TestConnection()
        {
            SqlConnection conn = new SqlConnection(ConnStr);
            try
            {
                conn.Open();
                Console.WriteLine(conn.State + ": " + conn.Database);
            }
            finally
            {
                conn.Close();        // runs even if Open fails
            }
            Console.WriteLine(conn.State);
        }

        // later methods go here
    }
}
```

Expected result of `StudentDb.TestConnection();` in `Main`:

```text
Open: CollegeDb
Closed
```

::: misconception
**"The DataSet is part of the SQL Server provider."** It is easy to think so, because an adapter fills it. But a DataSet only stores tables. You can fill it from SQL Server, from Access, from an XML file or by hand, as Section 6.4 does.
:::

::: keyidea
A provider (Connection, Command, DataReader, DataAdapter) talks to one kind of database; the DataSet works in memory and talks to none.
:::

::: check
1. Which of these belong to a provider and which do not: `SqlCommand`, `DataTable`, `SqlDataAdapter`, `DataView`?
2. Your program works at home with LocalDB. The lab uses SQL Express. What do you change, and must you recompile?
3. `ConnectionStrings["CollegeDB2"].ConnectionString` gives a `NullReferenceException`. What is the likely cause?
:::

## 6.3 Working with connection, Command, DataReader
A clerk types roll number 5 and the name Gita and clicks **Add**. What must happen between that click and a new row on the disk? Every connected task follows the same five steps: connect, command, execute, read, close.

::: definition
**`SqlConnection`** represents one session with a SQL Server database.

**`SqlCommand`** holds an SQL statement, or the name of a stored procedure, and runs it on a connection.

**`SqlDataReader`** gives the result rows one at a time, forward only and read only, while the connection is open.

A **parameter** is a named placeholder in the SQL text, such as `@id`, whose value is sent separately from the text.
:::

### Open late, close early: the using statement
An open connection uses server resources, so open just before you need it and close at once. Closing is cheap to repeat because of **connection pooling**: ADO.NET keeps closed connections ready and gives them out again at the next `Open()`.

C# has a shorter form of the `try … finally` in Listing 6.3:

::: definition
The **`using` statement** creates an object and calls its `Dispose()` method when the block ends, even if an exception occurs. It works with any class that implements the interface `IDisposable`. For a `SqlConnection`, `Dispose()` also closes the connection.
:::

This `using` statement is different from the `using System;` line at the top of a file, which only names a namespace.

### Three ways to execute a command
| Method | Use it for | Returns |
|---|---|---|
| `ExecuteNonQuery()` | `INSERT`, `UPDATE`, `DELETE`; also `CREATE TABLE` | Number of rows affected, as `int`; -1 for statements such as `CREATE TABLE` |
| `ExecuteScalar()` | A query with one value, such as `COUNT(*)` | First column of the first row, as `object` (`null` if there is no row) |
| `ExecuteReader()` | A `SELECT` with rows | A `SqlDataReader` |

```csharp
// Listing 6.4 - add to class StudentDb
public static int CountStudents()
{
    using (SqlConnection conn = new SqlConnection(ConnStr))
    using (SqlCommand cmd = new SqlCommand("SELECT COUNT(*) FROM Student", conn))
    {
        conn.Open();
        return Convert.ToInt32(cmd.ExecuteScalar());
    }
}

public static bool AddStudent(int id, string name, int semester, string phone, int deptId)
{
    const string sql =
        "INSERT INTO Student (StudentId, Name, Semester, Phone, DeptId) " +
        "VALUES (@id, @name, @semester, @phone, @dept)";
    using (SqlConnection conn = new SqlConnection(ConnStr))
    using (SqlCommand cmd = new SqlCommand(sql, conn))
    {
        cmd.Parameters.Add("@id", SqlDbType.Int).Value = id;
        cmd.Parameters.Add("@name", SqlDbType.NVarChar, 50).Value = name;
        cmd.Parameters.Add("@semester", SqlDbType.Int).Value = semester;
        cmd.Parameters.Add("@phone", SqlDbType.NVarChar, 15).Value =
            (object)phone ?? DBNull.Value;          // null in C# becomes NULL in SQL
        cmd.Parameters.Add("@dept", SqlDbType.Int).Value = deptId;
        try
        {
            conn.Open();
            return cmd.ExecuteNonQuery() == 1;
        }
        catch (SqlException ex) when (ex.Number == 2627)
        {
            return false;                           // this StudentId already exists
        }
    }
}
```

`Parameters.Add` gives the name, the SQL type and, for text, the size. `a ?? b` means "`a`, or `b` if `a` is null". The C# `null` and the database `NULL` are different things: ADO.NET represents the second by the object **`DBNull.Value`**.

**`SqlException`** is thrown when the server reports an error or cannot be reached. Its `Number` property tells which error. The words `when (…)` limit a `catch` to one case; other errors go on to the caller. Common numbers:

| Number | Meaning |
|---|---|
| 2627 | Duplicate value in a primary key or unique constraint |
| 547 | A foreign key or `CHECK` rule was broken |
| 4060 | The database in the connection string cannot be opened |
| 18456 | Login failed |

### Reading rows
```csharp
// Listing 6.5 - add to class StudentDb
public static void ShowSemester(int semester)
{
    const string sql = "SELECT StudentId, Name, Phone, Due FROM Student " +
                       "WHERE Semester = @semester ORDER BY StudentId";
    using (SqlConnection conn = new SqlConnection(ConnStr))
    using (SqlCommand cmd = new SqlCommand(sql, conn))
    {
        cmd.Parameters.Add("@semester", SqlDbType.Int).Value = semester;
        conn.Open();
        using (SqlDataReader reader = cmd.ExecuteReader())
        {
            while (reader.Read())                   // false after the last row
            {
                string phone = reader.IsDBNull(2) ? "no phone" : reader.GetString(2);
                Console.WriteLine($"{reader.GetInt32(0)} {reader.GetString(1)}, " +
                                  $"{phone}, Rs. {reader.GetDecimal(3):F2}");
            }
        }
    }
}
```

```mermaid
%% caption: Figure 6.3 — Reading rows with a SqlDataReader
sequenceDiagram
  participant P as Program
  participant C as SqlConnection
  participant K as SqlCommand
  participant R as SqlDataReader
  participant S as SQL Server
  P->>C: Open()
  C->>S: log in
  P->>K: ExecuteReader()
  K->>S: SQL text + parameter values
  S-->>R: result rows
  loop until Read() is false
    P->>R: Read()
    R-->>P: one row
  end
  P->>R: Dispose()
  P->>C: Dispose()
```

As Figure 6.3 shows, a new reader stands *before* the first row, so you must call `Read()` first. The numbers 0, 1, 2 are column positions in the `SELECT`. You can also write `reader["Name"]`, which returns an `object`. `GetString` on a NULL column throws an exception, so `Phone` is tested with `IsDBNull`. Normally, while a reader is open its connection can run no other command.

### Why parameters: SQL injection
Some programmers join the user's text into the SQL. This console program shows what that produces. It only prints the text; it runs no SQL.

```csharp
// Listing 6.6 - WRONG way to build SQL, shown only to explain the danger
using System;

class Program
{
    static string BadQuery(string name)
    {
        return "SELECT * FROM Student WHERE Name = '" + name + "'";
    }

    static void Main()
    {
        Console.WriteLine(BadQuery("Sita"));
        Console.WriteLine(BadQuery("O'Neil"));
        Console.WriteLine(BadQuery("x' OR '1'='1"));
    }
}
```

Output:

```text
SELECT * FROM Student WHERE Name = 'Sita'
SELECT * FROM Student WHERE Name = 'O'Neil'
SELECT * FROM Student WHERE Name = 'x' OR '1'='1'
```

1. The first query is correct, so the mistake is not noticed in testing.
2. The quote in `O'Neil` ends the string early. The server reports a syntax error for an honest name.
3. The third text closes the quote and adds a condition that is always true. The query returns *all 4 students* instead of none. In a login form the same trick can let an attacker in without a password, and other input can change or delete data.

::: definition
**SQL injection** is an attack in which text typed by a user becomes part of an SQL statement and changes its meaning.
:::

The correct form is the one in Listings 6.4 and 6.5:

```text
SELECT * FROM Student WHERE Name = @name        @name = x' OR '1'='1
```

The server receives the statement and the value separately. It looks for a student whose name is exactly that strange text, and finds 0 rows. A parameter can replace a *value*, not a table or column name; choose those from a fixed list in your code.

There is also a shorter call, `Parameters.AddWithValue("@id", id)`. It guesses the SQL type from the C# value. This works, but the guess can be wrong, for example for dates and text sizes, so this unit uses `Add` with a type.

### A transaction: all or nothing
A fee payment needs two changes: reduce the due and record the payment. If the power fails between them, the money is lost from one table.

::: definition
A **transaction** is a group of database operations that succeed or fail as one unit. **Commit** makes all the changes permanent; **rollback** cancels them all.
:::

```csharp
// Listing 6.7 - add to class StudentDb
public static bool PayFee(int studentId, decimal amount)
{
    if (amount <= 0) throw new ArgumentException("Amount must be more than 0");
    using (SqlConnection conn = new SqlConnection(ConnStr))
    {
        conn.Open();
        using (SqlTransaction tran = conn.BeginTransaction())
        using (SqlCommand reduce = new SqlCommand(
            "UPDATE Student SET Due = Due - @amount WHERE StudentId = @id AND Due >= @amount",
            conn, tran))
        using (SqlCommand record = new SqlCommand(
            "INSERT INTO Payment (StudentId, Amount) VALUES (@id, @amount)", conn, tran))
        {
            foreach (SqlCommand cmd in new[] { reduce, record })
            {
                cmd.Parameters.Add("@id", SqlDbType.Int).Value = studentId;
                cmd.Parameters.Add("@amount", SqlDbType.Decimal).Value = amount;
            }
            if (reduce.ExecuteNonQuery() == 0)      // no such student, or due too small
            {
                tran.Rollback();
                return false;
            }
            record.ExecuteNonQuery();
            tran.Commit();                          // both changes become permanent
            return true;
        }
    }
}
```

Each command must receive the transaction (`conn, tran`); without it, `ExecuteNonQuery` throws an `InvalidOperationException`. If an exception occurs before `Commit`, the `using` block disposes the transaction, and that rolls it back.

### Calling a stored procedure
::: definition
A **stored procedure** is a named group of SQL statements saved in the database and run by its name.
:::

```sql
-- Listing 6.8 - run once in the query window, in CollegeDb
CREATE PROCEDURE CountByDept
    @deptId INT,
    @total  INT OUTPUT
AS
    SELECT @total = COUNT(*) FROM Student WHERE DeptId = @deptId;
```

```csharp
// Listing 6.9 - add to class StudentDb
public static int CountByDept(int deptId)
{
    using (SqlConnection conn = new SqlConnection(ConnStr))
    using (SqlCommand cmd = new SqlCommand("CountByDept", conn))
    {
        cmd.CommandType = CommandType.StoredProcedure;   // the text is a name, not SQL
        cmd.Parameters.Add("@deptId", SqlDbType.Int).Value = deptId;
        SqlParameter total = cmd.Parameters.Add("@total", SqlDbType.Int);
        total.Direction = ParameterDirection.Output;
        conn.Open();
        cmd.ExecuteNonQuery();
        return (int)total.Value;
    }
}
```

With the sample data, `CountByDept(1)` should return 3. An **output parameter** brings a value back. If the procedure ends with a `SELECT` of rows, call `ExecuteReader()` instead.

### Run it all
```csharp
// Listing 6.10 - Program.cs
using System;
using System.Data.SqlClient;

namespace CollegeApp
{
    class Program
    {
        static void Main()
        {
            try
            {
                StudentDb.ShowSemester(8);
                Console.WriteLine("Add Gita: " + StudentDb.AddStudent(5, "Gita", 8, null, 2));
                Console.WriteLine("Add Hari: " + StudentDb.AddStudent(5, "Hari", 2, null, 1));
                Console.WriteLine("Sita pays 5000: " + StudentDb.PayFee(1, 5000m));
                Console.WriteLine("Asha pays 6000: " + StudentDb.PayFee(3, 6000m));
                StudentDb.ShowSemester(8);
                Console.WriteLine("Students: " + StudentDb.CountStudents());
            }
            catch (SqlException ex)
            {
                Console.WriteLine($"Database error {ex.Number}: {ex.Message}");
            }
        }
    }
}
```

Expected result, on the first run after the script:

```text
1 Sita, 9800000001, Rs. 12000.00
3 Asha, no phone, Rs. 5000.00
Add Gita: True
Add Hari: False
Sita pays 5000: True
Asha pays 6000: False
1 Sita, 9800000001, Rs. 7000.00
3 Asha, no phone, Rs. 5000.00
5 Gita, no phone, Rs. 0.00
Students: 5
```

Hari is refused because number 5 is taken (error 2627). Asha owes 5000, so `Due >= @amount` is false for 6000, no row changes, and the payment is rolled back. Sita's new due is $12000 - 5000 = 7000$. Gita's due comes from the `DEFAULT 0` in the table.

### Connectivity with different DBMS
The pattern stays the same for every database. Only the class prefix, the connection string and the parameter style change.

| Data source | Namespace and where to get it | Connection class | Parameter style |
|---|---|---|---|
| SQL Server | `System.Data.SqlClient`, in the Framework | `SqlConnection` | `@name`, matched by name |
| MS Access, other OLE DB sources | `System.Data.OleDb`, in the Framework | `OleDbConnection` | `?`, matched by order |
| Any ODBC driver | `System.Data.Odbc`, in the Framework | `OdbcConnection` | `?`, matched by order |
| MySQL | `MySql.Data.MySqlClient`, NuGet package `MySql.Data` | `MySqlConnection` | `@name`, matched by name |
| Oracle | `Oracle.ManagedDataAccess.Client`, NuGet package `Oracle.ManagedDataAccess` | `OracleConnection` | `:name`, matched by order unless `BindByName = true` |

(**ODBC** is another older standard for database drivers. To add a NuGet package, use **Project > Manage NuGet Packages**.)

Typical connection strings:

```text
Access   Provider=Microsoft.ACE.OLEDB.12.0;Data Source=C:\Data\College.accdb
ODBC     DSN=CollegeDsn
MySQL    Server=localhost;Database=collegedb;Uid=feeapp;Pwd=...
Oracle   User Id=feeapp;Password=...;Data Source=localhost:1521/XEPDB1
```

For Access, the order in which you add the parameters must match the order of the `?` marks:

```csharp
// Listing 6.11 - AccessDemo.cs (Access file with the same Student table)
using System;
using System.Data.OleDb;

static class AccessDemo
{
    public static int SetDue(string connStr, int id, decimal due)
    {
        const string sql = "UPDATE Student SET Due = ? WHERE StudentId = ?";
        using (OleDbConnection conn = new OleDbConnection(connStr))
        using (OleDbCommand cmd = new OleDbCommand(sql, conn))
        {
            cmd.Parameters.Add("due", OleDbType.Currency).Value = due;   // first ?
            cmd.Parameters.Add("id", OleDbType.Integer).Value = id;      // second ?
            conn.Open();
            return cmd.ExecuteNonQuery();
        }
    }
}
```

If the error says that the ACE provider is not registered, its 32-bit or 64-bit version does not match your program. Change **Project > Properties > Build > Platform target** to x86 or x64.

Can one method serve every DBMS? All provider classes derive from shared base classes such as `DbConnection` and `DbCommand` (namespace `System.Data.Common`). A **`DbProviderFactory`** creates the right objects from a provider name, which is what `providerName` in App.config is for:

```csharp
// Listing 6.12 - AnyDb.cs
using System.Data.Common;

static class AnyDb
{
    public static object Scalar(string provider, string connStr, string sql)
    {
        DbProviderFactory factory = DbProviderFactories.GetFactory(provider);
        using (DbConnection conn = factory.CreateConnection())
        using (DbCommand cmd = conn.CreateCommand())
        {
            conn.ConnectionString = connStr;
            cmd.CommandText = sql;
            conn.Open();
            return cmd.ExecuteScalar();
        }
    }
}
```

`AnyDb.Scalar("System.Data.OleDb", …, "SELECT COUNT(*) FROM Student")` and the same call with `"System.Data.SqlClient"` need no other change. The factory does not translate SQL or parameter styles; those stay your job. A NuGet provider may first need registering in App.config.

::: {.example title="Same thing in VB.NET"}
The method `CountStudents` of Listing 6.4 with a parameter added. `Using … End Using` is the VB.NET form of the `using` statement.

```vb
' Listing 6.13
Imports System
Imports System.Data
Imports System.Data.SqlClient

Module StudentDbVb
    Function CountSemester(connStr As String, semester As Integer) As Integer
        Dim sql As String = "SELECT COUNT(*) FROM Student WHERE Semester = @semester"
        Using conn As New SqlConnection(connStr), cmd As New SqlCommand(sql, conn)
            cmd.Parameters.Add("@semester", SqlDbType.Int).Value = semester
            conn.Open()
            Return Convert.ToInt32(cmd.ExecuteScalar())
        End Using
    End Function
End Module
```
:::

::: {.try title="Average due of a department"}
Write a method `ShowAverageDue(int deptId)` for class `StudentDb` that prints the average due of a department, or "no students".

1. One value is needed, so use `ExecuteScalar()`.
2. The SQL is `SELECT AVG(Due) FROM Student WHERE DeptId = @dept`.
3. `AVG` over no rows gives NULL. What object does `ExecuteScalar()` then return? Complete the method and say what it should print for departments 1 and 9 with the original sample data.
:::

::: misconception
**"The garbage collector will close my connection."** It frees memory, so this looks reasonable. But it runs at an unknown later time. Until then the connection stays in use, and after about 100 such calls (the default pool size) new `Open()` calls wait and then fail. Use `using`.
:::

::: keyidea
Open late, send values as parameters, choose the right Execute method, and let `using` close everything.
:::

::: check
1. Choose the Execute method: (a) delete all students of semester 8, (b) find the highest due, (c) list all BCA students.
2. What goes wrong if you remove `, tran` from the second command in Listing 6.7?
3. For Access, a student changes Listing 6.11 so that `id` is added before `due`. The program gives no error. What can happen?
:::

## 6.4 Working with Dataset
A clerk wants to scroll up and down, compare a student with the department and correct three rows before saving. A forward-only reader cannot do this. She needs a small copy of the database in memory.

::: definition
A **DataSet** is an in-memory, disconnected collection of tables and the relations between them.

A **`DataTable`** holds rows (`DataRow`) and columns (`DataColumn`) in memory. Its **`PrimaryKey`** is the column or columns that identify each row.

A **`DataRelation`** links a parent table to a child table through matching columns, like a foreign key.

A **`SqlDataAdapter`** copies rows from SQL Server into a DataSet or DataTable (`Fill`) and sends changes back (`Update`).
:::

```mermaid
%% caption: Figure 6.4 — The DataSet object model
flowchart TB
  DS["DataSet"] --> T["Tables: DataTable"]
  DS --> R["Relations: DataRelation"]
  T --> C["Columns: DataColumn"]
  T --> W["Rows: DataRow"]
  T --> K["PrimaryKey, Constraints"]
  T --> V["DefaultView: DataView"]
```

Read Figure 6.4 as a path in code: `ds.Tables["Student"].Rows[0]["Name"]` is the DataSet, then a table, then its first row, then one column. The result is an `object`, so cast it: `(string)row["Name"]`.

### Building a DataSet by hand
No server is needed, so you can run this section on any PC. Create a new Console App named `DataSetDemo` and add `SampleData.cs` (Listing 6.14), which builds the same data as our database. Then, for each later listing in Sections 6.4 to 6.6, replace the whole of `Program.cs`.

```csharp
// Listing 6.14 - SampleData.cs
using System;
using System.Data;

static class SampleData
{
    public static DataSet Create()
    {
        DataSet ds = new DataSet("College");

        DataTable dept = ds.Tables.Add("Department");
        dept.Columns.Add("DeptId", typeof(int));
        dept.Columns.Add("DeptName", typeof(string));
        dept.PrimaryKey = new[] { dept.Columns["DeptId"] };

        DataTable st = ds.Tables.Add("Student");
        st.Columns.Add("StudentId", typeof(int));
        st.Columns.Add("Name", typeof(string)).AllowDBNull = false;
        st.Columns.Add("Semester", typeof(int));
        st.Columns.Add("Due", typeof(decimal));
        st.Columns.Add("DeptId", typeof(int));
        st.PrimaryKey = new[] { st.Columns["StudentId"] };

        ds.Relations.Add("DeptStudents", dept.Columns["DeptId"], st.Columns["DeptId"]);

        dept.Rows.Add(1, "BCA");
        dept.Rows.Add(2, "BBA");
        st.Rows.Add(1, "Sita", 8, 12000m, 1);
        st.Rows.Add(2, "Ram", 6, 0m, 1);
        st.Rows.Add(3, "Asha", 8, 5000m, 2);
        st.Rows.Add(4, "Bikash", 4, 7500m, 1);
        ds.AcceptChanges();          // as if just filled from the database
        return ds;
    }
}
```

```csharp
// Listing 6.15 - finding rows and following a relation
using System;
using System.Data;

class Program
{
    static void Main()
    {
        DataSet ds = SampleData.Create();
        DataTable st = ds.Tables["Student"];

        DataRow asha = st.Rows.Find(3);                     // by primary key
        Console.WriteLine($"{asha["Name"]} studies {asha.GetParentRow("DeptStudents")["DeptName"]}");
        Console.WriteLine("Number 9 found: " + (st.Rows.Find(9) != null));

        foreach (DataRow d in ds.Tables["Department"].Rows)
        {
            Console.WriteLine(d["DeptName"]);
            foreach (DataRow s in d.GetChildRows("DeptStudents"))
                Console.WriteLine($"  {s["Name"]}, Rs. {s["Due"]}");
        }
        Console.WriteLine("Total due: " + st.Compute("SUM(Due)", ""));

        try { st.Rows.Add(1, "Hari", 2, 0m, 1); }
        catch (ConstraintException ex) { Console.WriteLine(ex.Message); }
        try { st.Rows.Add(6, "Hari", 2, 0m, 7); }
        catch (InvalidConstraintException) { Console.WriteLine("No department 7"); }
    }
}
```

Output:

```text
Asha studies BBA
Number 9 found: False
BCA
  Sita, Rs. 12000
  Ram, Rs. 0
  Bikash, Rs. 7500
BBA
  Asha, Rs. 5000
Total due: 24500
Column 'StudentId' is constrained to be unique.  Value '1' is already present.
No department 7
```

1. `Find` uses the primary key and returns `null` if no row matches. Without a primary key it throws a `MissingPrimaryKeyException`.
2. `GetParentRow` goes from child to parent; `GetChildRows` goes from parent to children. No SQL join is needed.
3. `Compute` calculates over the table: $12000 + 0 + 5000 + 7500 = 24500$.
4. The DataSet checks keys and relations in memory, before the database sees the rows. (Adding a relation also creates a foreign key constraint.)

To save the data as a file, call `ds.WriteXml("college.xml", XmlWriteMode.WriteSchema)`; `ReadXml` loads it again, with its column types.

### Filling from SQL Server
```csharp
// Listing 6.16 - add to class StudentDb
const string SelectAll =
    "SELECT StudentId, Name, Semester, Phone, Due, DeptId FROM Student";

public static DataTable LoadStudents()
{
    using (SqlConnection conn = new SqlConnection(ConnStr))
    using (SqlDataAdapter adapter = new SqlDataAdapter(SelectAll, conn))
    {
        adapter.MissingSchemaAction = MissingSchemaAction.AddWithKey;
        DataTable table = new DataTable("Student");
        adapter.Fill(table);                 // opens and closes the connection itself
        return table;
    }
}
```

There is no `conn.Open()`. `Fill` opens a closed connection, runs the `SELECT`, copies the rows and closes the connection again. If the connection was already open, `Fill` leaves it open.

By default `Fill` creates only columns and rows, without the primary key, and then `Find` would fail. `MissingSchemaAction.AddWithKey` also brings the key, the NOT NULL rules and the text sizes. Foreign keys are not brought; add a `DataRelation` yourself if you need one. To put several tables in one DataSet, use one adapter for each: `adapter.Fill(ds, "Student")`.

### DataReader or DataSet?
| Criterion | DataReader | DataSet / DataTable |
|---|---|---|
| Connection | Open while you read | Needed only for `Fill` and `Update` |
| Direction | Forward only | Any row, any order, many times |
| Changes | Read only | Add, modify, delete, then save |
| Memory | One row at a time | All rows |
| Tables | One result at a time | Many, with relations |
| Best for | Reports, long lists, web pages | Editing screens, offline work |

::: misconception
**"When I change a row in the DataSet, the database changes too."** The rows look like the database, but they are a copy. Nothing reaches SQL Server until you call `Update` on an adapter (Section 6.5).
:::

::: keyidea
`Fill` takes a snapshot of database rows into memory; keys and relations then let you work with it without the server.
:::

::: check
1. After `Fill` with default settings, `table.Rows.Find(3)` throws an exception. Why, and what is the cure?
2. A report prints two million payments once. Would you use a DataReader or a DataSet? Why?
3. A clerk filled her DataSet at 10:00. A colleague changed Sita's due at 10:05. What does the clerk see at 10:10?
:::

## 6.5 Adding, Deleting and Modifying records in Dataset
The clerk adds one student, corrects one due and deletes one student. Then she clicks **Save** once. How does the adapter know which rows need an `INSERT`, which an `UPDATE` and which a `DELETE`? Each row remembers what happened to it.

::: definition
**`RowState`** is the property of a `DataRow` that tells how the row differs from its last accepted version.

**`AcceptChanges()`** makes the current values the new original values and marks rows as unchanged. **`RejectChanges()`** goes back to the original values. Neither one contacts the database.
:::

| RowState | How a row gets it | `Update` sends |
|---|---|---|
| `Unchanged` | After `Fill` or `AcceptChanges()` | nothing |
| `Added` | `table.Rows.Add(…)` | `INSERT` |
| `Modified` | `row["Due"] = …` on an unchanged row | `UPDATE` |
| `Deleted` | `row.Delete()` on an unchanged or modified row | `DELETE` |
| `Detached` | Created by `NewRow()` but not added, or removed | nothing: not in the table |

```mermaid
%% caption: Figure 6.5 — How RowState changes
stateDiagram-v2
  [*] --> Detached : NewRow()
  Detached --> Added : Rows.Add()
  Added --> Unchanged : AcceptChanges()
  Unchanged --> Modified : change a value
  Unchanged --> Deleted : Delete()
  Modified --> Deleted : Delete()
  Modified --> Unchanged : Accept or Reject
  Deleted --> Unchanged : RejectChanges()
  Deleted --> Detached : AcceptChanges()
  Added --> Detached : Delete()
```

Figure 6.5 has one surprise: deleting an `Added` row only detaches it. The database never had it, so no `DELETE` is needed.

### Three changes and their states
```csharp
// Listing 6.17 - adding, modifying and deleting rows
using System;
using System.Data;

class Program
{
    static void Show(DataTable table)
    {
        foreach (DataRow r in table.Rows)
        {
            // a deleted row has no current values, so read the original ones
            DataRowVersion v = r.RowState == DataRowState.Deleted
                ? DataRowVersion.Original : DataRowVersion.Current;
            Console.WriteLine($"{r["StudentId", v]} {r["Name", v],-7}{r["Due", v],7}  {r.RowState}");
        }
    }

    static void Main()
    {
        DataTable st = SampleData.Create().Tables["Student"];

        DataRow gita = st.NewRow();                 // 1. add
        gita["StudentId"] = 5;
        gita["Name"] = "Gita";
        gita["Semester"] = 2;
        gita["Due"] = 8000m;
        gita["DeptId"] = 2;
        Console.WriteLine("Before Add: " + gita.RowState);
        st.Rows.Add(gita);

        DataRow ram = st.Rows.Find(2);              // 2. modify
        ram["Due"] = 1500m;

        st.Rows.Find(4).Delete();                   // 3. delete

        Show(st);
        Console.WriteLine($"Ram: was {ram["Due", DataRowVersion.Original]}, now {ram["Due"]}");
        Console.WriteLine("Rows to save: " + st.GetChanges().Rows.Count);

        st.RejectChanges();                         // undo everything
        Console.WriteLine("After RejectChanges:");
        Show(st);
    }
}
```

Output:

```text
Before Add: Detached
1 Sita     12000  Unchanged
2 Ram       1500  Modified
3 Asha      5000  Unchanged
4 Bikash    7500  Deleted
5 Gita      8000  Added
Ram: was 0, now 1500
Rows to save: 3
After RejectChanges:
1 Sita     12000  Unchanged
2 Ram          0  Unchanged
3 Asha      5000  Unchanged
4 Bikash    7500  Unchanged
```

- `NewRow()` gives a row with the right columns, but it is not in the table until `Rows.Add`. The short form `st.Rows.Add(5, "Gita", 2, 8000m, 2)` does both steps.
- Each row keeps two versions: **Original** and **Current**. The adapter uses the original values to find the row in the database.
- `GetChanges()` returns a copy of only the changed rows, or `null` if nothing has changed.

### Saving the changes
```csharp
// Listing 6.18 - add to class StudentDb
public static int SaveStudents(DataTable table)
{
    using (SqlConnection conn = new SqlConnection(ConnStr))
    using (SqlDataAdapter adapter = new SqlDataAdapter(SelectAll, conn))
    using (SqlCommandBuilder builder = new SqlCommandBuilder(adapter))
    {
        return adapter.Update(table);        // number of rows saved
    }
}
```

An adapter has four commands: `SelectCommand`, `InsertCommand`, `UpdateCommand` and `DeleteCommand`. We gave only the first. A **`SqlCommandBuilder`** writes the other three from the `SELECT`, with parameters. `Update` then looks at the `RowState` of each row, runs the matching command, and after each success calls `AcceptChanges()` for that row. Like `Fill`, it opens and closes a closed connection itself.

::: {.example title="What Save does after the three changes"}
Suppose the table came from `LoadStudents()` and the clerk made the changes of Listing 6.17, without `RejectChanges()`.

1. Sita and Asha are `Unchanged`: nothing is sent.
2. Ram is `Modified`: an `UPDATE` is sent for student 2, with a `WHERE` that also compares the original values (due 0).
3. Bikash is `Deleted`: a `DELETE` is sent for student 4.
4. Gita is `Added`: an `INSERT` is sent.
5. `Update` returns $1 + 1 + 1 = 3$, and all remaining rows are `Unchanged`.
:::

What if a colleague changed Ram's due in the meantime? Then the `WHERE` finds no row, and `Update` throws a **`DBConcurrencyException`**. This is **optimistic concurrency**: no row is locked while you edit; a conflict is noticed when you save. Load the rows again and repeat the change.

::: {.interactive file="row-states.html"}
Choose the example "A colleague was faster". You set Ram's due to 1500, but a colleague has already saved 900. Predict what `Update` does, and which value the database holds at the end. Then step through it.
:::

`SqlCommandBuilder` is short but limited:

- The `SELECT` must read *one* table. A join does not work.
- The `SELECT` must include a primary key or unique column.
- It asks the server for extra information about the table, which costs time.
- It does not bring back values that the server creates, such as an `IDENTITY` number.
- It cannot use your stored procedures.

In those cases write the commands yourself. Each parameter then names the column that gives its value:

```csharp
// Listing 6.19 - add to class StudentDb
public static int SaveDues(DataTable table)
{
    using (SqlConnection conn = new SqlConnection(ConnStr))
    using (SqlDataAdapter adapter = new SqlDataAdapter(SelectAll, conn))
    {
        SqlCommand update = new SqlCommand(
            "UPDATE Student SET Due = @due WHERE StudentId = @id", conn);
        update.Parameters.Add("@due", SqlDbType.Decimal, 0, "Due");
        SqlParameter id = update.Parameters.Add("@id", SqlDbType.Int, 0, "StudentId");
        id.SourceVersion = DataRowVersion.Original;      // find the row by its old key
        adapter.UpdateCommand = update;
        return adapter.Update(table);
    }
}
```

This adapter has no insert or delete command, so `Update` throws an `InvalidOperationException` if the table contains an added or deleted row. The `WHERE` compares only the key, so the last person to save wins, without a warning.

Remember also that `Update` sends one command per row, and not in one transaction. If the third row fails, the first two are already saved.

### Two traps
**Trap 1: `AcceptChanges()` before `Update`.** **Trap 2: `Remove` instead of `Delete`.**

```csharp
// Listing 6.20 - two ways to lose your changes
using System;
using System.Data;

class Program
{
    static int ToSave(DataTable t)
    {
        DataTable changes = t.GetChanges();
        return changes == null ? 0 : changes.Rows.Count;
    }

    static void Main()
    {
        DataTable a = SampleData.Create().Tables["Student"];
        a.Rows.Find(1)["Due"] = 7000m;
        Console.WriteLine("Changed: " + ToSave(a));
        a.AcceptChanges();                             // trap 1
        Console.WriteLine("After AcceptChanges: " + ToSave(a));

        DataTable b = SampleData.Create().Tables["Student"];
        b.Rows.Find(4).Delete();
        Console.WriteLine($"Delete: {b.Rows.Count} rows, {ToSave(b)} to save");

        DataTable c = SampleData.Create().Tables["Student"];
        c.Rows.Remove(c.Rows.Find(4));                 // trap 2
        Console.WriteLine($"Remove: {c.Rows.Count} rows, {ToSave(c)} to save");
    }
}
```

Output:

```text
Changed: 1
After AcceptChanges: 0
Delete: 4 rows, 1 to save
Remove: 3 rows, 0 to save
```

In trap 1 the new due is in memory, but the row is `Unchanged`, so `Update` sends nothing and the database keeps 12000. No error appears.

| Criterion | `row.Delete()` | `table.Rows.Remove(row)` |
|---|---|---|
| Effect on a saved row | Marks it `Deleted`; it stays in `Rows` | Takes it out at once (`Detached`) |
| `Update` afterwards | Sends a `DELETE` | Sends nothing; the database keeps the row |
| Undo | `RejectChanges()` | Not possible |
| Use it when | The row must go from the database | You want it out of memory only |

::: {.try title="Predict the states"}
Start from `SampleData.Create()` and the table `Student`. The program runs: `Rows.Add(6, "Nima", 1, 0m, 1)`; then `Find(6)["Due"] = 500m`; then `Find(3)["Semester"] = 7`; then `Find(3).Delete()`; then `Find(2).Delete()`.

1. Nima's row is new. Changing a new row does not make it `Modified`; it stays `Added`.
2. Now decide the state of rows 1 to 4, and list the commands that `Update` would send. Check your answer with a program.
:::

::: misconception
**"`AcceptChanges()` saves my changes to the database."** The name sounds like "Save". It only clears the memory of what changed. `adapter.Update(table)` saves, and it accepts each saved row itself.
:::

::: keyidea
`Update` turns each `RowState` into one SQL command, so never clear the states before you save.
:::

::: check
1. A student adds a row, deletes the same row and calls `Update`. What is sent to the database?
2. Reading `row["Name"]` in a loop throws `DeletedRowInaccessibleException`. What happened, and how do you read the old name?
3. Why does the generated `UPDATE` compare the original values in its `WHERE`?
:::

## 6.6 Using DataView
One clerk wants only semester 8, largest due first. Another wants to see only the rows she deleted. Must each ask the server again? The rows are already in memory; they only need a different view.

::: definition
A **`DataView`** is a sorted, filtered view of one `DataTable`. It holds no data of its own. `table.DefaultView` is the view that each table already has.
:::

| Property | Meaning | Example |
|---|---|---|
| `RowFilter` | Which rows, written like an SQL `WHERE` | `"Semester = 8 AND Due > 0"` |
| `Sort` | Order of the rows | `"Due DESC, Name"` |
| `RowStateFilter` | Which states and versions | `DataViewRowState.Deleted` |
| `Count` | Number of rows in the view | `view.Count` |

In a filter, text stands in single quotes: `"Name LIKE 'S%'"`; a date stands between `#` marks. `LIKE`, `IN`, `AND`, `OR`, `NOT` and `IS NULL` work. An empty string removes the filter.

```csharp
// Listing 6.21 - filtering and sorting in memory
using System;
using System.Data;

class Program
{
    static void Show(string title, DataView view)
    {
        Console.WriteLine($"{title} ({view.Count})");
        foreach (DataRowView r in view)
            Console.WriteLine($"  {r["Name"]}, Rs. {r["Due"]}");
    }

    static void Main()
    {
        DataTable st = SampleData.Create().Tables["Student"];

        DataView debtors = new DataView(st);
        debtors.RowFilter = "Due > 0";
        debtors.Sort = "Due DESC";
        Show("Debtors", debtors);

        debtors[0]["Due"] = 0m;                    // pays everything
        Show("Debtors now", debtors);
        Console.WriteLine("Table: Sita owes " + st.Rows.Find(1)["Due"]);

        st.Rows.Find(4).Delete();
        DataView deleted = new DataView(st, "", "Name", DataViewRowState.Deleted);
        Show("Deleted", deleted);

        DataView byName = new DataView(st, "", "Name", DataViewRowState.CurrentRows);
        Console.WriteLine("Asha is at index " + byName.Find("Asha"));
    }
}
```

Output:

```text
Debtors (3)
  Sita, Rs. 12000
  Bikash, Rs. 7500
  Asha, Rs. 5000
Debtors now (2)
  Bikash, Rs. 7500
  Asha, Rs. 5000
Table: Sita owes 0
Deleted (1)
  Bikash, Rs. 7500
Asha is at index 0
```

```mermaid
%% caption: Figure 6.6 — Two views over one table
flowchart LR
  T["DataTable Student"] --> V1["debtors: Due &gt; 0"]
  T --> V2["deleted: state Deleted"]
  V1 --> G1["Grid or loop"]
  V2 --> G2["Grid or loop"]
  V1 -- "edits go to" --> T
```

1. The view gives `DataRowView` objects. A change through one goes to the table, as the line from `debtors` back to the table in Figure 6.6 shows.
2. The view is live. When Sita's due became 0, her row no longer matched and left the view at once. So a `for` loop with `view[i]` can skip rows when you change the filtered or sorted column. Loop over the rows of the table instead.
3. `view.Find` searches the *sort* column and returns an index, or -1. (`Rows.Find` searches the primary key and returns a row.)

::: {.interactive file="dataview-filter-sort.html"}
Make a view with the filter `Semester = 8`, the sort `Due` and the line `view[0]["Due"] = 20000m;`. Predict who is at index 0 before the line runs and after it. Then step and watch the rows move.
:::

If you need a separate copy of the result, `view.ToTable()` creates a new DataTable.

A filter is text, so user input needs care here too. A quote must be doubled, and `[ ] * %` have a special meaning in `LIKE`:

```csharp
// Listing 6.22 - FilterText.cs
using System.Text;

static class FilterText
{
    public static string Escape(string input)
    {
        StringBuilder sb = new StringBuilder();
        foreach (char c in input)
        {
            if (c == '\'') sb.Append("''");
            else if ("[]*%".IndexOf(c) >= 0) sb.Append('[').Append(c).Append(']');
            else sb.Append(c);
        }
        return sb.ToString();
    }
}
```

`"Name LIKE '%" + FilterText.Escape(txt) + "%'"` is now safe for any text. `RowFilter` has no parameters, so this is the way. Never use this method for SQL; SQL has parameters.

::: {.try title="A filtered, sorted list"}
Show the BCA students (department 1) whose due is at least 5000, smallest due first.

1. Two conditions: `DeptId = 1` and `Due >= 5000`, joined by `AND`.
2. Write the `Sort` text and the loop, and give the output for the sample data.
:::

::: misconception
**"A DataView is a filtered copy of the table."** It looks like a smaller table. But it stores no rows. Editing the view edits the table, and changing the table changes the view.
:::

::: keyidea
A DataView changes how you *see* a table, with `RowFilter`, `Sort` and `RowStateFilter`, without asking the server again.
:::

::: check
1. Write `RowFilter` and `Sort` for: semester 6 or 8, by name.
2. The table has 200,000 rows and the user needs 20 of them. Is it better to use `RowFilter` or a `WHERE` in the SQL? Why?
:::

## 6.7 Working with DataGridView
Everything is ready except the window. Should you now write code that puts 4 students × 6 columns into text boxes? No. One control shows a whole table and lets the user edit it.

::: definition
A **`DataGridView`** is a Windows Forms control that shows data in rows and columns and lets the user edit it.

**Data binding** is an automatic link between a control and a data source: a change on one side appears on the other.

A **`BindingSource`** is a component that stands between the data and the controls. It keeps the current row and offers `Filter`, `Sort`, `EndEdit()` and `RemoveCurrent()`.
:::

```mermaid
%% caption: Figure 6.7 — Data binding in the student form
flowchart LR
  DB[("CollegeDb")] -- "LoadStudents (Fill)" --> T["DataTable"]
  T -- "SaveStudents (Update)" --> DB
  T <--> BS["BindingSource"]
  BS <--> G["DataGridView"]
  S["txtSearch"] -- "Filter" --> BS
```

In Figure 6.7 the grid never meets the database. It edits the DataTable, through the DataView that the BindingSource uses. So the rules of Section 6.5 apply: the edits change `RowState`, and **Save** sends them.

### Building the form
1. Create a **Windows Forms App (.NET Framework)** named `CollegeForms`. Rename `Form1` to `StudentForm`.
2. Add the reference to **System.Configuration** and the `<connectionStrings>` element of Listing 6.2 to its App.config.
3. With **Project > Add Existing Item** add copies of `StudentDb.cs` and `FilterText.cs`.
4. Draw these controls, set their properties (F4) and connect the events (lightning icon):

| Control | Name | Properties | Event |
|---|---|---|---|
| Form | StudentForm | `Text: Students` | Load, FormClosing |
| TextBox | txtSearch | | TextChanged |
| DataGridView | dgvStudents | `Anchor: all four sides`, `AutoSizeColumnsMode: Fill` | DataError |
| Button | btnSave | `Text: Save` | Click |
| Button | btnDelete | `Text: Delete` | Click |
| Button | btnReload | `Text: Reload` | Click |
| Label | lblSearch | `Text: Search:` | |
| Label | lblStatus | | |

```csharp
// Listing 6.23 - StudentForm.cs
using System;
using System.Data;
using System.Data.SqlClient;
using System.Windows.Forms;
using CollegeApp;                            // StudentDb

namespace CollegeForms
{
    public partial class StudentForm : Form
    {
        private readonly BindingSource bs = new BindingSource();
        private DataTable table;

        public StudentForm()
        {
            InitializeComponent();
            dgvStudents.DataSource = bs;     // the grid creates its columns itself
        }

        private void StudentForm_Load(object sender, EventArgs e) { LoadData(); }

        private void LoadData()                                        // READ
        {
            try
            {
                table = StudentDb.LoadStudents();
                table.Columns["Due"].DefaultValue = 0m;                // for new rows
                bs.DataSource = table;
                lblStatus.Text = table.Rows.Count + " students loaded";
            }
            catch (SqlException ex) { ShowError("Cannot load: " + ex.Message); }
        }

        private void btnSave_Click(object sender, EventArgs e)         // CREATE, UPDATE, DELETE
        {
            if (table == null || !EndEdits()) return;
            try
            {
                lblStatus.Text = StudentDb.SaveStudents(table) + " row(s) saved";
            }
            catch (DBConcurrencyException)
            {
                ShowError("Another user changed this row. Reload and try again.");
            }
            catch (SqlException ex) { ShowError("Cannot save: " + ex.Message); }
        }

        private void btnDelete_Click(object sender, EventArgs e)
        {
            if (bs.Current == null) return;
            if (MessageBox.Show("Delete this student?", "Students",
                    MessageBoxButtons.YesNo) == DialogResult.Yes)
                bs.RemoveCurrent();          // marks the row Deleted; Save sends it
        }

        private void btnReload_Click(object sender, EventArgs e)
        {
            if (OkToDiscard(false)) LoadData();
        }

        private void txtSearch_TextChanged(object sender, EventArgs e)
        {
            if (!EndEdits()) return;
            bs.Filter = txtSearch.Text == ""
                ? null : "Name LIKE '%" + FilterText.Escape(txtSearch.Text) + "%'";
        }

        private void StudentForm_FormClosing(object sender, FormClosingEventArgs e)
        {
            e.Cancel = !OkToDiscard(e.Cancel);   // Cancel is already true if the grid refused a value
        }

        private void dgvStudents_DataError(object sender, DataGridViewDataErrorEventArgs e)
        {
            ShowError(e.Exception.Message + "\nCorrect the value, or press Esc to undo.");
        }

        private bool EndEdits()              // moves the typed text into the DataTable
        {
            try
            {
                if (!dgvStudents.EndEdit()) return false;
                bs.EndEdit();
                return true;
            }
            catch (DataException ex) { ShowError(ex.Message); return false; }
        }

        private bool OkToDiscard(bool invalid)     // true: the grid refused a value
        {
            if (table == null || (!invalid && EndEdits() && table.GetChanges() == null)) return true;
            return MessageBox.Show("Discard unsaved changes?", "Students",
                MessageBoxButtons.YesNo) == DialogResult.Yes;
        }

        private static void ShowError(string message)
        {
            MessageBox.Show(message, "Students", MessageBoxButtons.OK, MessageBoxIcon.Error);
        }
    }
}
```

Expected window with the original data:

```text
+-- Students ------------------------------------------------- _ [] X +
| Search: [            ]                                              |
| +------------+--------+----------+------------+----------+--------+ |
| | StudentId  | Name   | Semester | Phone      | Due      | DeptId | |
| | 1          | Sita   | 8        | 9800000001 | 12000.00 | 1      | |
| | 2          | Ram    | 6        | 9800000002 | 0.00     | 1      | |
| | 3          | Asha   | 8        |            | 5000.00  | 2      | |
| | 4          | Bikash | 4        | 9800000004 | 7500.00  | 1      | |
| | *          |        |          |            |          |        | |
| +------------+--------+----------+------------+----------+--------+ |
| [ Save ] [ Delete ] [ Reload ]   4 students loaded                  |
+---------------------------------------------------------------------+
```

::: {.example title="One session with the form"}
1. **Create.** Type 5, Gita, 2, a phone number and department 2 in the last row (marked `*`). Leaving the row adds it to the DataTable as `Added`.
2. **Update.** Change Ram's due to 1500. His row becomes `Modified`.
3. **Delete.** Select Bikash, click **Delete**, answer **Yes**. He disappears from the grid, because the view shows only current rows, but his row is in the table as `Deleted`.
4. **Save.** The label should show "3 row(s) saved".
5. **Read.** Click **Reload**: the database now gives $4 + 1 - 1 = 4$ students.
6. **Errors.** Type `abc` as a due: the event `DataError` shows a message. Use department 9: the table accepts it, because `Fill` did not load the foreign key, but **Save** shows SQL Server's foreign key error (547). A student who has rows in `Payment` cannot be deleted, for the same reason.
:::

Without `EndEdits()`, a value that is still being typed would not be in the DataTable, and **Save** would miss it.

### Common properties and events
| Member | Use |
|---|---|
| `DataSource` | The bound data: a BindingSource, DataTable or DataView |
| `AutoGenerateColumns` | `true` (default): one column for each data column |
| `ReadOnly` | `true`: the user can only look |
| `AllowUserToAddRows`, `AllowUserToDeleteRows` | Show the empty last row; allow the Delete key |
| `SelectionMode` | For example `FullRowSelect` |
| `CurrentRow`, `SelectedRows` | The row or rows the user has chosen |
| `Columns["Due"].DefaultCellStyle.Format` | For example `"N2"`: two decimals with separators |
| `Columns["DeptId"].HeaderText` | The title the user sees |
| Event `CellClick` | A cell was clicked; `e.RowIndex` is -1 for the header |
| Event `CellValueChanged` | A cell has a new value |
| Event `CellValidating` | Check the typed value; `e.Cancel = true` refuses it |
| Event `DataError` | A value could not be converted or stored |

`DataError` catches values of the wrong type. For your own rules use `CellValidating`. `e.FormattedValue` is the text in the cell, not yet stored:

```csharp
// Listing 6.24 - add to class StudentForm; connect to CellValidating of dgvStudents
private void dgvStudents_CellValidating(object sender, DataGridViewCellValidatingEventArgs e)
{
    if (dgvStudents.Columns[e.ColumnIndex].Name != "Semester") return;
    if (int.TryParse(Convert.ToString(e.FormattedValue), out int semester)
        && (semester < 1 || semester > 8))
    {
        e.Cancel = true;                     // the user stays in the cell
        ShowError("Semester must be 1 to 8.");
    }
}
```

Set column titles and formats after the data is loaded, because the columns do not exist before. A grid can also work **unbound**: you create the columns and call `dgv.Rows.Add(…)`. That suits small fixed lists, but then you must save everything yourself.

::: misconception
**"When I delete a row in the grid, it is deleted in the database."** It has gone from the screen, so it looks true. But the grid changes only the DataTable. If you close the form without **Save**, the row is still in SQL Server.
:::

::: keyidea
Bind the grid to a BindingSource over a DataTable: the grid edits memory, and the adapter's `Update` saves it.
:::

::: check
1. In Listing 6.23, a student replaces `bs.RemoveCurrent()` with `table.Rows.RemoveAt(bs.Position)`. The row disappears but comes back after **Reload**. Why? What second problem appears when a search filter is active?
2. How would you change Listing 6.24 so that it also refuses a negative due?
3. Why does the form call `OkToDiscard` in two places?
:::

## Connections
The `try … finally` of Section 2.8 became the `using` statement, and the interfaces of Section 4.4 are why one pattern fits every provider: `SqlConnection` and `OleDbConnection` both implement `IDbConnection`. The form joins this unit to the events, dialogs and validation of Unit 5. In Unit 7 a web page will use the same connection, command and parameter pattern. A web server answers many users at once, so short connections and parameters matter even more there.

In industry, large projects often use a library such as Entity Framework, which writes the SQL for you. It is built on ADO.NET, so the ideas of this unit (connections, transactions, concurrency) stay useful.

## Summary
- ADO is a COM library around the Recordset. ADO.NET is managed and has separate connected and disconnected classes.
- A provider has Connection, Command, DataReader and DataAdapter. The DataSet belongs to no provider.
- Keep the connection string in App.config and read it with `ConfigurationManager`. Prefer Windows authentication.
- `ExecuteNonQuery` returns the rows affected (-1 for statements such as `CREATE TABLE`), `ExecuteScalar` one value, and `ExecuteReader` a forward-only reader.
- Put connections, commands and readers in `using` blocks. Catch `SqlException` and look at its `Number`.
- Send user input only as parameters. Joined SQL text allows SQL injection.
- A transaction makes several commands succeed or fail together.
- `Fill` opens and closes the connection itself. `Update` sends one command for each changed row, chosen by `RowState`.
- Do not call `AcceptChanges` before `Update`. `Delete` marks a row for deletion in the database; `Remove` only forgets it.
- A DataView filters and sorts without copying. A DataGridView bound through a BindingSource edits the DataTable, not the database.

## Key terms
| Term | Meaning |
|---|---|
| ADO | Older COM data library based on the Recordset |
| ADO.NET | .NET classes for access to databases and other data sources |
| Disconnected access | Working on a copy of the data while the connection is closed |
| .NET data provider | Classes that connect ADO.NET to one kind of data source |
| Connection string | `key=value` text with the server, database and login |
| `SqlCommand` | Object that runs an SQL statement or stored procedure |
| `SqlDataReader` | Forward-only, read-only stream of rows over an open connection |
| Parameter | Placeholder whose value is sent separately from the SQL text |
| SQL injection | Attack in which typed text changes the meaning of an SQL statement |
| Transaction | Group of operations that succeed or fail as one |
| Stored procedure | Named SQL saved in the database |
| `DataSet` | In-memory tables and relations |
| `DataRelation` | Parent–child link between two DataTables |
| `SqlDataAdapter` | Bridge that fills a DataTable and saves its changes |
| `RowState` | What has happened to a row since it was last accepted |
| `SqlCommandBuilder` | Class that writes the INSERT, UPDATE and DELETE commands of an adapter |
| `DataView` | Filtered, sorted view of a DataTable |
| `BindingSource` | Link between data and controls that keeps the current row |

## Practice questions

### Short answer
**Q1.** What is a .NET data provider? Name its four main objects. *[2 marks · Remember]*

**Q2.** Write any two differences between ADO and ADO.NET. *[2 marks · Understand]*

**Q3.** What is a connection string? Why is it kept in App.config? *[2 marks · Understand]*

**Q4.** What does `ExecuteScalar()` return? Give one example of its use. *[2 marks · Remember]*

**Q5.** Differentiate between `AcceptChanges()` and `RejectChanges()`. *[2 marks · Understand]*

**Q6.** Write the output of this program and give the reason. *[2 marks · Apply]*

```csharp
// Question 6
using System;
using System.Data;
class Program
{
    static void Main()
    {
        DataTable t = new DataTable();
        t.Columns.Add("Item", typeof(string));
        t.Rows.Add("Pen");
        t.Rows.Add("Book");
        t.AcceptChanges();
        t.Rows[0].Delete();
        t.Rows.Add("Bag");
        Console.WriteLine(t.Rows.Count + " " + t.GetChanges().Rows.Count);
    }
}
```

**Q7.** `SqlConnection` and `OleDbConnection` both implement the interface `IDbConnection`. How does this help a programmer? *[2 marks · Analyse]* *(links Unit 4)*

### Medium answer
**Q8.** Explain the architecture of ADO.NET with a diagram. *[5 marks · Understand]*

**Q9.** Differentiate between DataReader and DataSet. Which would you use for a printed fee report, and which for an editing screen? *[5 marks · Evaluate]*

**Q10.** What is SQL injection? Show with C# code how parameters prevent it. *[5 marks · Apply]*

**Q11.** What is a SqlCommandBuilder? Explain how it works with a data adapter, and its limits. *[5 marks · Understand]*

**Q12.** Write a program that creates a DataTable of products in memory and uses a DataView to show the products with a stock below 10, smallest stock first. Explain the properties you use. *[5 marks · Apply]*

**Q13.** A student wrote the method below. Find the problems and write a correct version. *[5 marks · Analyse]* *(links Unit 2)*

```csharp
// Question 13 - contains mistakes
static void DeleteStudent(string id)
{
    try
    {
        SqlConnection conn = new SqlConnection(ConnStr);
        conn.Open();
        SqlCommand cmd = new SqlCommand("DELETE FROM Student WHERE StudentId = " + id, conn);
        cmd.ExecuteReader();
        conn.Close();
    }
    catch (Exception) { }
}
```

### Long answer
**Q14.** Explain the steps to access a SQL Server database in connected mode. Write C# code that inserts a department and lists all departments, with error handling. *[10 marks · Apply]*

**Q15.** Explain how records are added, modified and deleted in a DataSet and how the changes are saved to the database. Use RowState and C# code. *[10 marks · Apply]*

**Q16.** *Case study.* A pharmacy in Dharan has a Windows form over the table `Medicine(MedId, Name, Stock)`. (a) Each form opens a connection at start and closes it at exit, although it is used only for a few seconds an hour. (b) The search box builds SQL by joining strings. (c) The Save button calls `table.AcceptChanges()` and then `adapter.Update(table)`; nothing is saved. (d) A sale inserts a row in `Sale(MedId, Qty)` and reduces the stock with two separate commands; after a power cut they disagree. (e) Letters typed in the Stock cell show a long technical error window that the user does not understand. Explain each fault and design a better solution with C# code for (c) and (d). *[10 marks · Create]* *(links Unit 5)*

## Answers

### Before you start
1. The `WHERE` clause. Without it, every row in the table is changed.
2. `finally` runs whether the work succeeds or throws an exception, so the resource is closed in both cases.
3. An object of any class that implements the interface.

### 6.1 Comparison between ADO and ADO.NET
1. ADO could: a Recordset can be disconnected with extra settings. But connected use was the usual style. In ADO.NET disconnected work has its own classes, such as the DataSet.
2. Each clerk uses a connection only for the short moments of loading and saving. A few connections can then serve all 40, and the server keeps fewer resources busy.

### 6.2 ADO.NET Concept and Overviews
1. `SqlCommand` and `SqlDataAdapter` belong to the SQL Server provider. `DataTable` and `DataView` belong to `System.Data` and work with any provider or with none.
2. Change `Server=(localdb)\MSSQLLocalDB` to `Server=.\SQLEXPRESS` in the `.config` file. No recompiling is needed. The database must also be created there with the script.
3. No `<add>` element has the name `CollegeDB2`, so the indexer returns `null`, and reading `.ConnectionString` of `null` fails. Check the spelling of the name in App.config.

### 6.3 Working with connection, Command, DataReader
1. (a) `ExecuteNonQuery()`; (b) `ExecuteScalar()` with `SELECT MAX(Due) …`; (c) `ExecuteReader()`.
2. The connection has an open transaction, and the second command does not belong to it. Its `ExecuteNonQuery()` throws an `InvalidOperationException`. `Commit` is never reached, so the first change is rolled back when the `using` block ends.
3. The `?` marks are matched by order. The id goes into `Due`, and the due is used as the student number. A wrong student may get a wrong due, or no row changes at all.

**Your turn:** `AVG` returns one row with NULL, so `ExecuteScalar()` returns `DBNull.Value`, not `null`.

```csharp
// Try 6.3 - add to class StudentDb
public static void ShowAverageDue(int deptId)
{
    using (SqlConnection conn = new SqlConnection(ConnStr))
    using (SqlCommand cmd = new SqlCommand(
        "SELECT AVG(Due) FROM Student WHERE DeptId = @dept", conn))
    {
        cmd.Parameters.Add("@dept", SqlDbType.Int).Value = deptId;
        conn.Open();
        object result = cmd.ExecuteScalar();
        if (result == DBNull.Value)
            Console.WriteLine("no students");
        else
            Console.WriteLine($"Average due: Rs. {Convert.ToDecimal(result):F2}");
    }
}
```

Expected: for department 1, `Average due: Rs. 6500.00`, because $(12000 + 0 + 7500) / 3 = 6500$. For department 9, `no students`.

### 6.4 Working with Dataset
1. By default `Fill` does not bring the primary key, and `Find` needs one, so it throws `MissingPrimaryKeyException`. Set `adapter.MissingSchemaAction = MissingSchemaAction.AddWithKey` before `Fill`, or set `table.PrimaryKey` yourself.
2. A DataReader. The rows are read once, in order, without changes. The reader keeps one row in memory at a time; a DataSet would load all two million first.
3. The old due. Her DataSet is a copy made at 10:00. She sees the new value only after she fills it again.

### 6.5 Adding, Deleting and Modifying records in Dataset
1. Nothing. Deleting an `Added` row makes it `Detached`, and it leaves the table.
2. The loop reached a row with the state `Deleted`, which has no current values. Skip such rows, or read `row["Name", DataRowVersion.Original]`.
3. To notice that another user has changed the row since it was loaded. Then no row matches, and `Update` throws `DBConcurrencyException` instead of silently overwriting the other change.

**Your turn:** Rows 1 and 4 stay `Unchanged`. Row 3 is first `Modified` and then `Deleted`. Row 2 is `Deleted`. Row 6 is `Added`. `Update` sends two `DELETE` commands (2 and 3) and one `INSERT` (6, with due 500).

```csharp
// Try 6.5
using System;
using System.Data;

class Program
{
    static void Main()
    {
        DataTable st = SampleData.Create().Tables["Student"];
        st.Rows.Add(6, "Nima", 1, 0m, 1);
        st.Rows.Find(6)["Due"] = 500m;
        DataRow asha = st.Rows.Find(3);
        asha["Semester"] = 7;
        asha.Delete();
        st.Rows.Find(2).Delete();
        foreach (DataRow r in st.Rows)
            Console.WriteLine(r.RowState);
    }
}
```

```text
Unchanged
Deleted
Deleted
Unchanged
Added
```

### 6.6 Using DataView
1. `RowFilter = "Semester IN (6, 8)"` (or `"Semester = 6 OR Semester = 8"`) and `Sort = "Name"`.
2. A `WHERE` in the SQL. `RowFilter` works only after all 200,000 rows have travelled over the network and filled the memory. Use `RowFilter` for different views of rows that you need anyway.

**Your turn:**

```csharp
// Try 6.6
using System;
using System.Data;

class Program
{
    static void Main()
    {
        DataView view = new DataView(SampleData.Create().Tables["Student"]);
        view.RowFilter = "DeptId = 1 AND Due >= 5000";
        view.Sort = "Due";
        foreach (DataRowView r in view)
            Console.WriteLine($"{r["Name"]}: {r["Due"]}");
    }
}
```

```text
Bikash: 7500
Sita: 12000
```

### 6.7 Working with DataGridView
1. `RemoveAt` removes the row from memory without marking it `Deleted`, so `Update` sends no `DELETE` and the database keeps the row. With a filter, `bs.Position` counts the *visible* rows, but `table.Rows` counts all rows, so the wrong student may be removed.
2. Replace the early `return` with an `if` for each column. For the column `Due`, convert `e.FormattedValue` with `decimal.TryParse`. If the value is below 0, set `e.Cancel = true` and show a message.
3. Both **Reload** and closing the form throw away the DataTable. In both cases unsaved edits would be lost without a question.

### Practice questions
**Q1.** A .NET data provider is a set of classes that lets ADO.NET work with one kind of data source, such as SQL Server or Access. Its four main objects are the Connection (link to the database), the Command (runs SQL or a stored procedure), the DataReader (forward-only, read-only rows) and the DataAdapter (fills a DataSet and saves its changes). For SQL Server they are `SqlConnection`, `SqlCommand`, `SqlDataReader` and `SqlDataAdapter`.

**Q2.** First, ADO is a COM library of unmanaged code, while ADO.NET is part of the .NET Framework and is managed code. Second, the main object of ADO is the Recordset, which holds one result and is usually used while connected. ADO.NET has separate objects: the DataReader for connected reading and the DataSet, with many tables and relations, for disconnected work. (The DataSet also has built-in XML support.)

**Q3.** A connection string is text with `key=value` pairs separated by semicolons. It tells the provider which server and database to use and how to log in, for example `Server=.\SQLEXPRESS;Database=CollegeDb;Integrated Security=True`. It is kept in App.config because the server often changes between computers. You then edit one text file, the code stays the same, and nothing is recompiled. Code reads it with `ConfigurationManager`.

**Q4.** `ExecuteScalar()` returns the first column of the first row of the result, as an `object`. The other columns and rows are ignored. It returns `null` if there is no row, and `DBNull.Value` if the value is NULL. Use it when a query gives one value, for example `int n = Convert.ToInt32(cmd.ExecuteScalar());` with the SQL `SELECT COUNT(*) FROM Student`.

**Q5.** Both methods work in memory and do not contact the database. `AcceptChanges()` makes the current values the new original values. Added and modified rows become `Unchanged`, and deleted rows leave the table. `RejectChanges()` goes back to the original values: added rows are removed, modified rows get their old values, and deleted rows return. If you call `AcceptChanges()` before `Update`, nothing is saved.

**Q6.** Output: `3 2`. After `AcceptChanges()` both rows are `Unchanged`. `Delete()` only marks "Pen" as `Deleted`; the row stays in `Rows`. Adding "Bag" gives a third row with the state `Added`. So `Rows.Count` is 3. `GetChanges()` copies only the changed rows, one deleted and one added, so its count is 2. "Book" is unchanged.

**Q7.** The programmer can write a method with a parameter of type `IDbConnection` that uses only the members of the interface, such as `Open()` and `CreateCommand()`. Any provider's connection object can be passed, because each class implements the interface. This is run-time polymorphism. Changing from Access to SQL Server then needs few changes. The SQL text and the parameter style may still differ.

**Q8.** Marking points:

- Two parts named: provider and DataSet (1 mark)
- Diagram (1 mark)
- The four provider objects explained (2 marks)
- DataSet and the disconnected path (1 mark)

Model answer: ADO.NET is the data access part of the .NET Framework. Its architecture has two parts: the **.NET data provider**, which is connected to the database, and the **DataSet**, which is disconnected.

```text
Database <--> Connection --> Command --> DataReader ------> Program
                                |
                           DataAdapter <--Fill/Update--> DataSet --> DataView --> Program
```

**Data provider.** Each kind of database has its own provider. For SQL Server it is in `System.Data.SqlClient`. It has four main objects:

1. The *Connection* (`SqlConnection`) opens and closes the link to the database. It uses a connection string.
2. The *Command* (`SqlCommand`) runs an SQL statement or a stored procedure, with parameters.
3. The *DataReader* (`SqlDataReader`) gives the result rows one by one. It is forward only and read only, and needs an open connection.
4. The *DataAdapter* (`SqlDataAdapter`) joins the two parts. `Fill` copies rows into a DataSet, and `Update` sends the changes back.

**DataSet.** It is in `System.Data` and is the same for every provider. It holds `DataTable` objects with rows, columns and keys, and `DataRelation` objects that link the tables. It does not know the database. The program can search, change and filter its data, through a `DataView` if needed, while the connection is closed. It can also be written as XML.

**Two ways of working.** In the connected way the program uses Connection, Command and DataReader. It is fast and uses little memory, so it suits reports. In the disconnected way the adapter opens the connection for a moment, fills the DataSet and closes it. This suits editing screens with many users, because connections are free most of the time.

**Q9.** Marking points:

- Four correct differences (3 marks)
- Choice for the report with reason (1 mark)
- Choice for the screen with reason (1 mark)

Model answer: A **DataReader** is a provider object that gives the rows of a query one at a time. A **DataSet** is an in-memory store of tables and relations, filled by a data adapter.

| Point | DataReader | DataSet |
|---|---|---|
| Connection | Must stay open while reading | Needed only for `Fill` and `Update` |
| Direction | Forward only, once | Any row, any number of times |
| Changes | Read only | Rows can be added, modified and deleted |
| Memory | One row at a time | All rows are in memory |
| Tables | One result at a time | Many tables with relations |
| Belongs to | The provider, e.g. `SqlDataReader` | `System.Data`, every provider |

**Printed fee report: DataReader.** The program reads each student once, in order, prints a line and goes on. It changes nothing and never goes back. The reader starts printing at once and keeps only one row in memory, even for thousands of students. The connection is open only while the report is being made.

```csharp
// Answer 9 - add to class StudentDb
public static void PrintFeeReport()
{
    using (SqlConnection conn = new SqlConnection(ConnStr))
    using (SqlCommand cmd = new SqlCommand("SELECT Name, Due FROM Student", conn))
    {
        conn.Open();
        using (SqlDataReader reader = cmd.ExecuteReader())
            while (reader.Read())
                Console.WriteLine($"{reader.GetString(0)}: {reader.GetDecimal(1)}");
    }
}
```

**Editing screen: DataSet** (or a single DataTable). The clerk moves up and down, changes some rows and saves later. This may take many minutes, and an open connection for so long would waste server resources. The DataTable remembers which rows changed, so `Update` can save them together, and it can be bound to a `DataGridView`.

The cost is memory and old data: the DataSet is a copy, so another user's changes are not seen until the next `Fill`. For this reason, load only the rows that the clerk needs, with a `WHERE` in the query.

**Q10.** Marking points:

- Definition (1 mark)
- Vulnerable string and the attack explained (2 marks)
- Correct code with a parameter and why it is safe (2 marks)

Model answer: **SQL injection** is an attack in which text typed by a user becomes part of an SQL statement and changes its meaning. It is possible when a program joins user input into the SQL text:

```text
"SELECT * FROM Student WHERE Name = '" + txt + "'"      // wrong
```

If the user types `x' OR '1'='1`, the server receives:

```text
SELECT * FROM Student WHERE Name = 'x' OR '1'='1'
```

The typed quote ended the string, and the rest became SQL. The condition `'1'='1'` is always true, so every student is returned. In the same way an attacker may pass a login form without a password or change data. Even an honest name such as O'Neil causes a syntax error.

The cure is a **parameter**. The SQL text contains only a placeholder, and the value is sent separately:

```csharp
// Answer 10 - add to class StudentDb
public static int CountByName(string name)
{
    const string sql = "SELECT COUNT(*) FROM Student WHERE Name = @name";
    using (SqlConnection conn = new SqlConnection(ConnStr))
    using (SqlCommand cmd = new SqlCommand(sql, conn))
    {
        cmd.Parameters.Add("@name", SqlDbType.NVarChar, 50).Value = name;
        conn.Open();
        return Convert.ToInt32(cmd.ExecuteScalar());
    }
}
```

With the same input this method should return 0. The server already knows the structure of the statement. It treats the whole typed text as one value, compares it with the names and finds no such student. Quotes in the value do no harm. `O'Neil` works too.

A parameter also has a type, so text cannot be sent where a number is expected. A text longer than the given size is cut, so check the length in the form. But a parameter can stand only for a value. A table or column name cannot be a parameter; choose it from a fixed list in the code. Checking input in the form is useful, but it does not replace parameters.

**Q11.** Marking points:

- Definition (1 mark)
- How it works with the adapter, with code (2 marks)
- Any four limits (2 marks)

Model answer: A **SqlCommandBuilder** is a class that writes the `INSERT`, `UPDATE` and `DELETE` commands of a `SqlDataAdapter` automatically from its `SELECT` command.

A data adapter has four commands. `Fill` uses the `SelectCommand`. `Update` needs the other three. Writing them by hand takes time: each has many parameters. With a builder you give only the `SELECT`:

```csharp
// Answer 11 - add to class StudentDb
public static int SaveDepartments(DataTable table)
{
    using (SqlConnection conn = new SqlConnection(ConnStr))
    using (SqlDataAdapter adapter = new SqlDataAdapter(
        "SELECT DeptId, DeptName FROM Department", conn))
    using (SqlCommandBuilder builder = new SqlCommandBuilder(adapter))
    {
        return adapter.Update(table);
    }
}
```

How it works:

1. The builder is connected to the adapter through its constructor.
2. When `Update` runs, the builder asks the server about the columns and the key of the table, and creates the commands it needs.
3. `Update` looks at the `RowState` of each row. An `Added` row gives an `INSERT`, a `Modified` row an `UPDATE` and a `Deleted` row a `DELETE`.
4. The `WHERE` of `UPDATE` and `DELETE` also compares the original values. If another user has changed the row, no row matches and a `DBConcurrencyException` is thrown. This is optimistic concurrency.

Limits:

- The `SELECT` must use a single table, not a join.
- It must include a primary key or a unique column. Otherwise `UPDATE` and `DELETE` cannot be created.
- It needs an extra request to the server to learn about the columns.
- It does not return values created by the server, such as an `IDENTITY` number.
- It cannot call stored procedures.

So the builder suits simple screens for one table. For joins, stored procedures or heavy use, set `InsertCommand`, `UpdateCommand` and `DeleteCommand` yourself.

**Q12.** Marking points:

- DataTable with columns and rows (2 marks)
- `RowFilter` and `Sort` correct (2 marks)
- Output or explanation (1 mark)

Model answer: The program keeps the products in a `DataTable` and shows them through a `DataView`. No database is needed.

```csharp
// Answer 12
using System;
using System.Data;

class Program
{
    static void Main()
    {
        DataTable products = new DataTable("Product");
        products.Columns.Add("Code", typeof(string));
        products.Columns.Add("Name", typeof(string));
        products.Columns.Add("Stock", typeof(int));
        products.PrimaryKey = new[] { products.Columns["Code"] };

        products.Rows.Add("P1", "Soap", 25);
        products.Rows.Add("P2", "Rice 5 kg", 4);
        products.Rows.Add("P3", "Tea", 9);
        products.Rows.Add("P4", "Oil 1 l", 2);

        DataView low = new DataView(products);
        low.RowFilter = "Stock < 10";
        low.Sort = "Stock ASC";

        Console.WriteLine("Products to order: " + low.Count);
        foreach (DataRowView row in low)
            Console.WriteLine($"{row["Name"]}: {row["Stock"]}");
    }
}
```

```text
Products to order: 3
Oil 1 l: 2
Rice 5 kg: 4
Tea: 9
```

Explanation:

- **`RowFilter`** is a condition written like an SQL `WHERE`. Only rows for which it is true are in the view. Soap has 25 pieces, so it is not shown.
- **`Sort`** gives the column and the direction. `ASC` means smallest first and is the default; `DESC` means largest first. Several columns are separated by commas.
- **`Count`** is the number of rows in the view, here 3, while `products.Rows.Count` is still 4.
- Each item of the view is a **`DataRowView`**. Its values are read by column name.

The view is not a copy. If the shop buys rice and the stock becomes 40, the row leaves the view automatically. The shopkeeper can have a second view of the same table, for example sorted by name, at the same time. In a Windows form the view could be shown directly by `dataGridView1.DataSource = low;`. In a large shop it would be better to put `WHERE Stock < 10` in the SQL, so that only these rows travel from the server.

**Q13.** Marking points:

- Any three problems explained (3 marks)
- Correct version (2 marks)

Model answer: The method has these problems:

1. **SQL injection.** The text `id` is joined into the SQL. The input `5 OR 1=1` would delete every student. Use a parameter, and take the id as an `int`.
2. **Wrong Execute method.** `ExecuteReader()` is for `SELECT`. A `DELETE` needs `ExecuteNonQuery()`, which also tells how many rows were deleted.
3. **The connection may stay open.** If the command throws an exception, `conn.Close()` is skipped. After many errors the pool has no free connection. A `using` block closes it in every case.
4. **The error is hidden.** The empty `catch (Exception)` hides everything: a wrong password, a stopped server, a foreign key error. The user thinks that the student was deleted. Catch `SqlException` only for cases you can handle, and let the others go to the caller.
5. **No result.** The caller cannot know whether a student with that number existed.

Correct version:

```csharp
// Answer 13 - add to class StudentDb
public static bool DeleteStudent(int id)
{
    const string sql = "DELETE FROM Student WHERE StudentId = @id";
    using (SqlConnection conn = new SqlConnection(ConnStr))
    using (SqlCommand cmd = new SqlCommand(sql, conn))
    {
        cmd.Parameters.Add("@id", SqlDbType.Int).Value = id;
        try
        {
            conn.Open();
            return cmd.ExecuteNonQuery() == 1;
        }
        catch (SqlException ex) when (ex.Number == 547)
        {
            throw new InvalidOperationException(
                "This student has payments and cannot be deleted.", ex);
        }
    }
}
```

The method returns `true` if a student was deleted and `false` if the number does not exist. Error 547 means that rows in `Payment` still refer to the student. The method gives this a clear message and keeps the original exception as the inner exception. All other errors reach the caller unchanged. The form that calls the method can show them in a message box, as Unit 2 recommends: handle an error where you can do something useful about it.

**Q14.** Marking points:

- Steps in the correct order, explained (4 marks)
- Insert with parameters (2 marks)
- Reading with a DataReader (2 marks)
- Closing and error handling (2 marks)

Model answer: In connected mode the connection stays open while the program works with the data. The steps are:

1. **Import the namespaces** `System.Data` and `System.Data.SqlClient`.
2. **Get the connection string.** It names the server, the database and the login. It is kept in App.config and read with `ConfigurationManager`.
3. **Create and open a `SqlConnection`.** Open it as late as possible.
4. **Create a `SqlCommand`** with the SQL text and the connection. Put every user value in a parameter, which prevents SQL injection.
5. **Execute the command.** Use `ExecuteNonQuery()` for `INSERT`, `UPDATE` and `DELETE`, `ExecuteScalar()` for one value, and `ExecuteReader()` for rows.
6. **Read the result.** `Read()` moves the `SqlDataReader` to the next row and returns `false` after the last one.
7. **Close everything.** A `using` block calls `Dispose()` even if an exception occurs.

```csharp
// Answer 14 - uses ConnStr of class StudentDb
using System;
using System.Data;
using System.Data.SqlClient;

namespace CollegeApp
{
    class DepartmentProgram
    {
        static int Insert(int id, string name)
        {
            const string sql =
                "INSERT INTO Department (DeptId, DeptName) VALUES (@id, @name)";
            using (SqlConnection conn = new SqlConnection(StudentDb.ConnStr))
            using (SqlCommand cmd = new SqlCommand(sql, conn))
            {
                cmd.Parameters.Add("@id", SqlDbType.Int).Value = id;
                cmd.Parameters.Add("@name", SqlDbType.NVarChar, 50).Value = name;
                conn.Open();
                return cmd.ExecuteNonQuery();
            }
        }

        static void ListAll()
        {
            const string sql = "SELECT DeptId, DeptName FROM Department ORDER BY DeptId";
            using (SqlConnection conn = new SqlConnection(StudentDb.ConnStr))
            using (SqlCommand cmd = new SqlCommand(sql, conn))
            {
                conn.Open();
                using (SqlDataReader reader = cmd.ExecuteReader())
                {
                    while (reader.Read())
                        Console.WriteLine($"{reader.GetInt32(0)} {reader.GetString(1)}");
                }
            }
        }

        static void Main()
        {
            try
            {
                Console.WriteLine("Rows added: " + Insert(3, "BIT"));
                ListAll();
            }
            catch (SqlException ex) when (ex.Number == 2627)
            {
                Console.WriteLine("This department number already exists.");
            }
            catch (SqlException ex)
            {
                Console.WriteLine($"Database error {ex.Number}: {ex.Message}");
            }
        }
    }
}
```

Expected result on the first run:

```text
Rows added: 1
1 BCA
2 BBA
3 BIT
```

**Explanation.** `Insert` returns the number of affected rows, which is 1. `ListAll` opens its own connection. This is cheap, because connection pooling gives back a connection that was closed a moment ago. The columns are read by position with `GetInt32` and `GetString`. Both columns are `NOT NULL`, so `IsDBNull` is not needed here.

**Error handling.** The server reports errors by a `SqlException`. Its `Number` tells the kind of error. On a second run the number 3 exists already, so the server reports 2627 and the first `catch` shows a clear message. The second `catch` handles other problems, for example 4060 (the database cannot be opened) or 18456 (login failed). In all cases the `using` blocks have already closed the connection before the `catch` block runs.

Connected mode is fast and uses little memory, because only one row at a time is in memory. It suits reports and short commands. For a screen where a user edits for a long time, the disconnected mode with a DataSet is better.

**Q15.** Marking points:

- Disconnected idea, `Fill` (2 marks)
- Adding, modifying and deleting with code (3 marks)
- RowState table (2 marks)
- Saving with `Update` and a command builder (2 marks)
- `AcceptChanges` or `Remove` trap (1 mark)

Model answer: A DataSet is a copy of database rows in memory. A `SqlDataAdapter` fills it with `Fill` and the connection is then closed. The program changes the copy. Later the adapter connects again and sends only the changes with `Update`.

**1. Adding.** Create a row with `NewRow()`, set its columns and add it with `Rows.Add(row)`, or give all the values to `Rows.Add(…)` directly. Until it is added, a new row is `Detached`.

**2. Modifying.** Find the row by its primary key with `Rows.Find(key)` and assign new values. The row keeps its original values too, as a second version.

**3. Deleting.** Call `Delete()` on the row. It is only marked; it stays in the table until the changes are accepted.

```csharp
// Answer 15
using System;
using System.Data;

class Program
{
    static void Main()
    {
        DataTable t = new DataTable("Book");
        t.Columns.Add("Id", typeof(int));
        t.Columns.Add("Title", typeof(string));
        t.PrimaryKey = new[] { t.Columns["Id"] };
        t.Rows.Add(1, "C Basics");
        t.Rows.Add(2, "DBMS");
        t.Rows.Add(3, "Networks");
        t.AcceptChanges();                     // as after Fill

        t.Rows.Add(4, "C# Notes");             // add
        t.Rows.Find(1)["Title"] = "C Primer";  // modify
        t.Rows.Find(2).Delete();               // delete

        foreach (DataRow r in t.Rows)
            Console.WriteLine(r.RowState);
        Console.WriteLine("To save: " + t.GetChanges().Rows.Count);
    }
}
```

```text
Modified
Deleted
Unchanged
Added
To save: 3
```

**RowState.** Every `DataRow` remembers what happened to it. `Update` chooses the SQL command from this state:

| RowState | Reason | Command sent |
|---|---|---|
| `Unchanged` | Nothing happened since `Fill` | none |
| `Added` | `Rows.Add` | `INSERT` |
| `Modified` | A value was changed | `UPDATE` |
| `Deleted` | `Delete()` was called | `DELETE` |
| `Detached` | Not in the table | none |

**Saving.** The adapter needs an insert, an update and a delete command. For a single table with a primary key, a `SqlCommandBuilder` writes them from the `SELECT`:

```text
using (SqlDataAdapter adapter = new SqlDataAdapter("SELECT Id, Title FROM Book", conn))
using (SqlCommandBuilder builder = new SqlCommandBuilder(adapter))
{
    int saved = adapter.Update(t);      // 3 for the program above
}
```

`Update` opens the connection if it is closed, sends one command for each changed row and closes the connection. After each success it accepts that row, so its state becomes `Unchanged`. The original values are used in the `WHERE`. If another user has changed the row meanwhile, no row matches and `Update` throws a `DBConcurrencyException`. The program should then load the data again and tell the user.

**Cautions.**

- Do not call `AcceptChanges()` before `Update`. It marks all rows as `Unchanged`, so nothing is sent and no error appears.
- `Rows.Remove(row)` takes the row out of memory only. The database keeps it. Use `Delete()` when the row must go from the database.
- `RejectChanges()` cancels all changes since the last accept. It is useful for an **Undo** button.
- A deleted row has no current values. Read them with `DataRowVersion.Original`.

**Q16.** Marking points:

- (a), (b) and (e): fault and cure (1.5 marks each)
- (c): fault, cure and code (2 marks)
- (d): fault, cure and transaction code (3.5 marks)

Model answer:

**(a) Connection open all day.** Each form holds a connection even while the user only looks at the screen. An idle connection uses server memory, may hold locks, and fails if the network drops. This does not scale to many users. Use the disconnected style: open the connection only inside `using` blocks for loading and for saving. The form works on a `DataTable` between them. Connection pooling makes the repeated opening cheap.

**(b) Joined SQL.** The search is open to SQL injection, and a name with a quote gives a syntax error. Send the text as a parameter: `WHERE Name LIKE @name`, with the value `"%" + txtSearch.Text + "%"`. If the rows are already loaded, filter them in memory with the `Filter` of the BindingSource, after escaping the text.

**(c) `AcceptChanges` before `Update`.** `AcceptChanges()` marks every row as `Unchanged`. `Update` then finds nothing to send, so nothing is saved and no error appears. Delete that line. `Update` itself accepts each row after it is saved. Also finish the edit in the grid first with `dgv.EndEdit()` and `bs.EndEdit()`.

```csharp
// Answer 16 - MedicineDb.cs
using System;
using System.Data;
using System.Data.SqlClient;

static class MedicineDb
{
    public static int Save(string connStr, DataTable table)          // for (c)
    {
        using (SqlConnection conn = new SqlConnection(connStr))
        using (SqlDataAdapter adapter = new SqlDataAdapter(
            "SELECT MedId, Name, Stock FROM Medicine", conn))
        using (SqlCommandBuilder builder = new SqlCommandBuilder(adapter))
            return adapter.Update(table);
    }

    public static bool Sell(string connStr, int medId, int qty)      // for (d)
    {
        if (qty <= 0) throw new ArgumentException("Quantity must be more than 0");
        using (SqlConnection conn = new SqlConnection(connStr))
        {
            conn.Open();
            using (SqlTransaction tran = conn.BeginTransaction())
            using (SqlCommand reduce = new SqlCommand(
                "UPDATE Medicine SET Stock = Stock - @qty " +
                "WHERE MedId = @id AND Stock >= @qty", conn, tran))
            using (SqlCommand insert = new SqlCommand(
                "INSERT INTO Sale (MedId, Qty) VALUES (@id, @qty)", conn, tran))
            {
                foreach (SqlCommand cmd in new[] { reduce, insert })
                {
                    cmd.Parameters.Add("@id", SqlDbType.Int).Value = medId;
                    cmd.Parameters.Add("@qty", SqlDbType.Int).Value = qty;
                }
                if (reduce.ExecuteNonQuery() == 0)
                {
                    tran.Rollback();          // not enough stock
                    return false;
                }
                insert.ExecuteNonQuery();
                tran.Commit();
                return true;
            }
        }
    }
}
```

**(d) Two separate commands.** The power cut came between them, so one table changed and the other did not. A sale is one unit of work, so both commands must be in one **transaction**. In `Sell`, each command receives `tran`. `Commit` makes both changes permanent. If an exception or a power cut comes before `Commit`, the database cancels the first change. The condition `Stock >= @qty` also stops the stock from becoming negative when two users sell the last box at the same moment: the second `UPDATE` changes 0 rows, and the sale is refused.

**(e) Letters in the Stock cell.** The column `Stock` has the type `int`, so the grid cannot store the letters and raises its `DataError` event. Without a handler the grid shows its own technical message. Handle this event and show a clear message, such as "Type a whole number, or press Esc". The user can then correct the cell, and the other edits stay. For a rule such as "not negative", use the event `CellValidating`, set `e.Cancel = true` and show the reason, like the `Validating` event of Unit 5. Also keep a `CHECK (Stock >= 0)` in the table, so that the rule holds for every program.

With these changes the form uses a connection only for moments, loses no edits, and the stock always agrees with the sales.

## Further reading
- Evangelos Petroutsos, *Mastering Visual Basic .NET* (BPB Publications): database programming with ADO.NET, DataSets and data-bound controls from the VB.NET side (Sections 6.2 to 6.5).
- Bill Evjen and others, *Professional ASP.NET 2.0 Special Edition* (Wrox): working with ADO.NET, data readers, DataSets and connection strings in web applications (Sections 6.3 and 6.4, and Unit 7).
- Jose Mojica, *C# & VB.NET Conversion Pocket Reference* (O'Reilly Media): the matching C# and VB.NET syntax when you convert a listing.
