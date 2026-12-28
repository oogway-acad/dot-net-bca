# Unit 6: Data Access Using ADO.NET — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 6.1 ADO and ADO.NET | 35 min | Easy | "ADO.NET is the next version of ADO" | Connected or disconnected for five tasks |
| 6.2 Providers and connection strings | 80 min | Medium | thinking the DataSet belongs to the provider | Connection string in App.config, run `TestConnection` |
| 6.3a Connection, Command, DataReader | 60 min | Medium | calling `Read()` late; choosing the Execute method | `ShowAverageDue` with `ExecuteScalar` |
| 6.3b Parameters, transactions, procedures | 60 min | Hard | "a parameter is text joined to the SQL" | Fix the faulty `DeleteStudent` (Q13) |
| 6.3c Other DBMS | 20 min | Medium | `?` parameters matched by order | Same update for Access and SQL Server |
| 6.4 The DataSet | 40 min | Medium | "changing the DataSet changes the database" | DataReader or DataSet for six tasks |
| 6.5 Changing rows and saving | 60 min | Hard | `AcceptChanges` before `Update`; `Remove` vs `Delete` | Explain add, modify, delete and save (Q15) |
| 6.6 DataView | 35 min | Medium | "a view is a filtered copy" | Low-stock product view (Q12) |
| 6.7 DataGridView CRUD form | 90 min | Hard | "deleting in the grid deletes in the database" | Shop stock manager form |

**Needs from before:** SQL (`CREATE TABLE`, `SELECT`, `INSERT`, `UPDATE`, `DELETE`, keys) from the DBMS course; `try … finally` (2.8); interfaces (4.4); forms, events and dialogs (Unit 5). **Sets up:** Unit 7, where web pages use the same connection, command and parameter pattern.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.1 ADO and ADO.NET

*35 min · Session 1 · Easy*

::: keyidea
ADO is a COM library built round the mostly connected **Recordset**. ADO.NET is managed code with **separate classes**: one set for connected work (DataReader), another for disconnected work and XML (DataSet).
:::

**Open with.** Two clerks in a Biratnagar college edit two copies of an Excel fee file; one evening they disagree. Ask: "What can go wrong?" Then the VB6 billing program: 40 users, 40 connections open all day, most of them idle. Could they work on a copy and connect only for a moment? That question shaped ADO.NET.

**Board example.** The ADO vs ADO.NET table with the right column covered; students guess each row (built on, main object, tables held, XML, errors). Then the three tasks: print 5,000 receipts once → connected; clerk edits dues for twenty minutes → disconnected; send fees with their students as a file → DataSet as XML.

**Ask the class.**

1. "Is ADO.NET the next version of ADO, so old code just recompiles?" → **No: a new design with no Recordset; old code must be rewritten**. A "yes" means they are going by the name.
2. "Could ADO work disconnected at all?" → **Yes, with extra settings, but connected was the usual style**. "Never" shows they memorised the table too strongly.
3. "Why does a busy server gain when 40 clerks work disconnected?" → **each uses a connection only for loading and saving, so a few connections serve all**.

::: misconception
"ADO.NET is ADO for .NET." Point to the class names: there is no `Recordset` in ADO.NET at all. A .NET program can still call old ADO, but only through COM interop.
:::

**Check before moving on.** "Name the main data object of ADO, and the two of ADO.NET." (Recordset; DataReader and DataSet)

**Assign.**

- **Easy:** Practice Q2; 6.1 "Check yourself" Q1, Q2.
- **Core:** For five office tasks you choose (a mark sheet print, a hostel booking screen, …), say connected or disconnected, with one reason each. *Rubric: right style (1 each), reason (1 each).*
- **Stretch:** Write four rows of the ADO vs ADO.NET table from memory, then check them against the notes.

**Use.** Notes 6.1, Figure 6.1, ADO vs ADO.NET table · Exam: Q2.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.2 Providers and connection strings

*80 min · Sessions 1–2 (Session 2 in the lab) · Medium*

::: keyidea
A **provider** (Connection, Command, DataReader, DataAdapter) talks to one kind of database. The **DataSet** lives in `System.Data`, works in memory and talks to none.
:::

**Open with.** "SQL Server, Oracle and MySQL each speak their own network language. Must you learn a new library for each?" No: one pattern, and a provider translates.

**Board example.** Draw Figure 6.2 box by box; students name each one. Two paths: command → reader → program, and adapter ↔ DataSet → view → program. In the lab: run Listing 6.1 (explain `GO` and `N'…'`), put the string in App.config (Listing 6.2), add the **System.Configuration** reference, run `TestConnection` (Listing 6.3). Expected `Open: CollegeDb`, then `Closed`. [verify] Then misspell the server, then the database, and read the errors together.

**Ask the class.**

1. "`SqlCommand`, `DataTable`, `SqlDataAdapter`, `DataView`: which belong to a provider?" → **`SqlCommand` and `SqlDataAdapter`**. Picking `DataTable` means they think the adapter owns what it fills.
2. "Home uses LocalDB, the lab SQL Express. What changes? Recompile?" → **only `Server=` in the `.config` file; no recompiling**.
3. "`ConnectionStrings["CollegeDB2"]` gives `NullReferenceException`. Why?" → **no `<add>` with that name, so the indexer returns `null`**.

::: misconception
"The DataSet is part of the SQL Server provider." Show that it can be filled from Access, from an XML file or by hand, as 6.4 does. Also warn: App.config must be in the project that *starts*; a copied `StudentDb.cs` does not bring it.
:::

**Check before moving on.** "Which part of the string asks for a Windows login, and why keep the string in App.config?" (`Integrated Security=True`; change it without recompiling)

**Assign.**

- **Easy:** Practice Q1, Q3.
- **Core:** Build `CollegeApp`, run `TestConnection`, then write the connection string for SQL Express on your own PC. *Rubric: database created (1), string in App.config (1), program prints Open and Closed (2).*
- **Stretch:** Practice Q8: the architecture with a diagram.

**Use.** Notes 6.2, Figure 6.2, Listings 6.1–6.3 · Lab: database connectivity · Exam: Q1, Q3, Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.3a Connection, Command, DataReader

*60 min · Session 3 (lab) · Medium*

::: keyidea
Every connected task is **connect, command, execute, read, close**. Open late, pick the right Execute method, and let `using` close everything.
:::

**Open with.** "A clerk types roll 5 and Gita and clicks **Add**. What must happen between the click and a new row on the disk?" Collect the five steps. Then: a library book you keep all year but read for one hour. That is a connection held open.

**Board example.** The three Execute methods: `ExecuteNonQuery` → rows affected (`int`), `ExecuteScalar` → first column of first row (`object`), `ExecuteReader` → a reader. Students add `CountStudents` and `AddStudent` (Listing 6.4), then add number 5 twice: the second returns `False` (error 2627). Act out Figure 6.3: one student is the reader and hands over one row card per `Read()`.

**Ask the class.**

1. "Which method for: delete semester 8 · highest due · list BCA students?" → **`ExecuteNonQuery`, `ExecuteScalar`, `ExecuteReader`**. Mixing them means they look at the SQL word, not at what comes back.
2. "Why must `Read()` come before the first value?" → **a new reader stands before the first row**.
3. "`AVG(Due)` for department 9 has no rows. What does `ExecuteScalar` return?" → **`DBNull.Value`, not `null`** (one row with NULL).

::: misconception
"The garbage collector will close my connection." It runs at an unknown time. After about 100 unclosed connections (the default pool size), `Open()` waits and fails. Show `using`, and that it differs from `using System;`.
:::

**Check before moving on.** "Which Execute method suits `SELECT COUNT(*)`?" (`ExecuteScalar`)

**Assign.**

- **Easy:** Practice Q4; 6.3 "Check yourself" Q1.
- **Core:** "Your turn": `ShowAverageDue(int deptId)`. Expected: department 1 → `Rs. 6500.00`, department 9 → `no students`. [verify] *Rubric: `ExecuteScalar` with a parameter (2), `DBNull.Value` tested (1), `using` blocks (1).*
- **Stretch:** Practice Q14: insert a department and list all departments, with error handling.

**Use.** Notes 6.3 (using, Execute methods, Reading rows), Figure 6.3, Listings 6.4–6.5 · Lab: database connectivity · Exam: Q4, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.3b Parameters, transactions, procedures

*60 min · Session 4 (lab) · Hard*

::: keyidea
A parameter's **value travels separately** from the SQL text, so typed text can never change the statement. A **transaction** makes several commands succeed or fail as one.
:::

**Open with.** Run Listing 6.6 (it prints SQL, runs none). Students predict the third line before it appears: `… WHERE Name = 'x' OR '1'='1'`. The first query is correct, so testing misses the bug; `O'Neil` breaks it; the third returns all 4 students.

**Board example.** `WHERE Name = @name` with `@name = x' OR '1'='1` finds 0 rows. Then `PayFee` (Listing 6.7): stop at three lines and ask "the power fails here: what is in each table?" Finish with the stored procedure `CountByDept` (Listings 6.8, 6.9): `CountByDept(1)` should return 3. [verify]

**Ask the class.**

1. ConcepTest 1: "`CountByName` uses `@name`. The user types `x' OR '1'='1`. 4 students. Result? A 4 · B 0 · C syntax error · D 1" → **B**. A: they think the parameter is pasted into the SQL. C: they think the quote still breaks it.
2. "Can a table name be a parameter?" → **No, only values**; choose names from a fixed list in code.
3. "Remove `, tran` from the second command. What happens?" → **`InvalidOperationException`; `Commit` is never reached, so the first change is rolled back**.

::: misconception
"A parameter is just a neater way to join text." Show the two lines side by side: joined text becomes part of the statement; a parameter is sent as a value. `AddWithValue` works but guesses the type, so the notes use `Add` with a type.
:::

**Check before moving on.** "What does a rollback do?" (cancels all changes of the transaction)

**Assign.**

- **Easy:** Practice Q10; 6.3 "Check yourself" Q2.
- **Core:** Practice Q13: find the problems in `DeleteStudent` and write a correct version. *Rubric: injection (1), wrong Execute method (1), connection left open / empty catch (1), correct version with parameter and `using` (2).*
- **Stretch:** Practice Q16 (b) and (d): the pharmacy search box and the sale with a transaction.

**Use.** Notes 6.3 (Why parameters, transaction, stored procedure), Listings 6.6–6.10 · Lab: database connectivity · Exam: Q10, Q13, Q16.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.3c Other DBMS

*20 min · Session 5 · Medium*

::: keyidea
The pattern is the same for every database. Only the **class prefix**, the **connection string** and the **parameter style** change.
:::

**Open with.** Show the provider table: SQL Server `SqlConnection`, `@name`; Access `OleDbConnection`, `?`; ODBC `?`; MySQL `@name` (NuGet `MySql.Data`); Oracle `:name`, by order unless `BindByName = true`. "What stays the same in every row?" Connect, command, execute, read, close.

**Board example.** Listing 6.11: `UPDATE Student SET Due = ? WHERE StudentId = ?`, with `due` added first and `id` second. Then Listing 6.12: `DbProviderFactories.GetFactory(provider)` creates the connection and command, so the same `Scalar` call works with `"System.Data.OleDb"` and `"System.Data.SqlClient"`. The factory does not translate SQL or parameter styles. Show the VB.NET box (`Using … End Using`) in one minute.

**Ask the class.**

1. "How are `?` parameters matched?" → **by order**. "By name" means they carried SQL Server's rule over.
2. "In Listing 6.11 a student adds `id` before `due`. No error. What can happen?" → **the id goes into Due and the due is used as the student number: a wrong student gets a wrong due, or no row changes**.
3. "The error says the ACE provider is not registered. Fix?" → **set Platform target to x86 or x64 to match the provider**.

::: misconception
"A different database means a different library to learn." Point to Q7: `SqlConnection` and `OleDbConnection` both implement `IDbConnection`, so one method can serve both (Unit 4 polymorphism).
:::

**Check before moving on.** "Which namespace and connection class for MS Access?" (`System.Data.OleDb`, `OleDbConnection`)

**Assign.**

- **Easy:** Practice Q7; 6.3 "Check yourself" Q3.
- **Core:** Write `SetDue` for SQL Server with `@due` and `@id`, next to the Access version, and list the three things that changed. *Rubric: SQL Server version correct (2), three changes named (1 each).*
- **Stretch:** Write the Access and MySQL connection strings for a `College` database.

**Use.** Notes 6.3 (Connectivity with different DBMS), Listings 6.11–6.13 · Lab: database connectivity with different DBMS · Exam: Q7.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.4 The DataSet

*40 min · Session 5 · Medium*

::: keyidea
`Fill` takes a **snapshot** of database rows into memory. Keys and relations then let you work with it without the server. Nothing reaches the database until `Update`.
:::

**Open with.** The clerk wants to scroll up and down, compare a student with the department and correct three rows before saving. A forward-only reader cannot do this. She needs a small copy of the database in memory.

**Board example.** Figure 6.4 as a path in code: `ds.Tables["Student"].Rows[0]["Name"]`, cast to `string`. Run Listing 6.15 line by line: `Find(3)` → Asha studies BBA; `Find(9)` → `null`; `GetChildRows` lists each department's students; `Compute("SUM(Due)")` → 24500; a duplicate key and department 7 are refused in memory. Then Listing 6.16: no `conn.Open()`, because `Fill` opens and closes it.

**Ask the class.**

1. ConcepTest 2: "`LoadStudents()` has finished; SQL Server is stopped. `table.Rows.Count`? A 4 · B 0 · C `SqlException` · D waits" → **A**. B: they think rows vanish when the connection closes. C/D: they think the table asks the server at each use.
2. "After default `Fill`, `Rows.Find(3)` throws. Why?" → **`Fill` did not bring the primary key; set `MissingSchemaAction.AddWithKey`**.
3. "A colleague changed Sita's due at 10:05. The clerk filled at 10:00. What does she see at 10:10?" → **the old due**, until she fills again.

::: misconception
"When I change a row in the DataSet, the database changes too." Stop the server (as in ConcepTest 2) and keep working with the table: it is a copy.
:::

**Check before moving on.** "Is the connection open after `Fill`, if you did not open it?" (no)

**Assign.**

- **Easy:** 6.4 "Check yourself" Q1–Q3.
- **Core:** Practice Q9: DataReader vs DataSet, with the choice for a printed fee report and for an editing screen. *Rubric: four differences (3), report choice with reason (1), screen choice with reason (1).*
- **Stretch:** Extend Listing 6.15 to print each department with its total due, using `GetChildRows`.

**Use.** Notes 6.4, Figure 6.4, Listings 6.14–6.16, DataReader or DataSet table · Exam: Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.5 Changing rows and saving

*60 min · Session 6 · Hard*

::: keyidea
Each row remembers what happened to it (**RowState**). `Update` turns each state into one SQL command, so never clear the states before you save.
:::

**Open with.** The clerk adds one student, corrects one due, deletes one student, then clicks **Save** once. "How does the adapter know which rows need `INSERT`, `UPDATE` or `DELETE`?"

**Board example.** The RowState table and Figure 6.5. Run Listing 6.17: Ram `Modified`, Bikash `Deleted`, Gita `Added`, "Rows to save: 3". Then Listing 6.18: `SqlCommandBuilder` writes the three commands; `Update` returns 3. Close with Listing 6.20: "After AcceptChanges: 0"; `Remove` leaves "0 to save".

**Ask the class.**

1. ConcepTest 3: "Two unchanged rows. `Rows[0].Delete()`; add Bag; `bag.Delete()`. Print `Rows.Count` and `GetChanges().Rows.Count`? A `1 1` · B `2 1` · C `3 2` · D `1 2`" → **B**. A: they think `Delete` removes a saved row at once. C: they think a deleted new row is kept.
2. "Which state makes `Update` send an `INSERT`?" → **`Added`**.
3. "A colleague changed Ram's due meanwhile. What does `Update` do?" → **throws `DBConcurrencyException`** (optimistic concurrency).

::: misconception
"`AcceptChanges()` saves to the database." It only clears the record of changes; called before `Update`, the changes are lost with no error. Have students say aloud: "`Update` saves and accepts each row itself."
:::

**In-class activity (15 min, "Be the adapter", pairs).** Six actions on `SampleData`: Sita none; Ram due 500; Asha `Rows.Remove`; Bikash due 1 then `Delete()`; Gita `Rows.Add` then semester changed; Hari `Rows.Add` then `Delete()`. Fill RowState and what `Update` sends (*Unchanged/nothing, Modified/UPDATE, Detached/nothing, Deleted/DELETE, Added/INSERT, Detached/nothing*). Then: rows in `Rows`? (4) To save? (3) Gone from screen but kept in the database? (Asha) After `AcceptChanges()`? (3 rows, 0 to save). Check on the interactive page.

**Check before moving on.** "`Delete` or `Remove`, if the row must leave the database?" (`Delete`)

**Assign.**

- **Easy:** Practice Q5, Q6.
- **Core:** Practice Q15. *Rubric: each RowState with its command (4), code for add, modify, delete (3), `Update` and builder (2), AcceptChanges trap (1).*
- **Stretch:** Practice Q11 (SqlCommandBuilder and its limits), or Q16 (c).

**Use.** Notes 6.5, Figure 6.5, Listings 6.17–6.20 · Interactive: RowState: what will Update send? · Exam: Q5, Q6, Q11, Q15, Q16.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.6 DataView

*35 min · Session 7 (lab) · Medium*

::: keyidea
A DataView changes how you **see** one table (`RowFilter`, `Sort`, `RowStateFilter`) without asking the server again. It holds **no rows** of its own and is **live**.
:::

**Open with.** One clerk wants only semester 8, largest due first; another wants only the rows she deleted. "Must each ask the server again?" The rows are already in memory; they need a different view.

**Board example.** Run Listing 6.21 with predictions: "Debtors (3)" Sita, Bikash, Asha. `debtors[0]["Due"] = 0m` → "Debtors now (2)" and the table shows Sita owes 0. Then a `Deleted` view shows Bikash, and `byName.Find("Asha")` → index 0. Draw Figure 6.6: edits go from the view to the table. Filter text: quotes for text, `#` for dates; Listing 6.22 escapes user input.

**Ask the class.**

1. ConcepTest 4: "`RowFilter = "Due > 0"` shows 3. Then `Find(2)["Due"] = 100m`. `view.Count`? A 3 until refiltered · B 4 · C 3 until `Update` · D 1" → **B**. A: they think a view is a copy made once. C: they think a view shows only saved data.
2. "Write `RowFilter` and `Sort` for semester 6 or 8, by name." → **`"Semester IN (6, 8)"`, `"Name"`**.
3. "200,000 rows, the user needs 20. `RowFilter` or SQL `WHERE`?" → **`WHERE`**: `RowFilter` works only after all rows have crossed the network.

::: misconception
"A DataView is a filtered copy of the table." Edit through the view and print the table: the table has changed. A real copy needs `view.ToTable()`.
:::

**Check before moving on.** "Write a `Sort` for the largest due first." (`"Due DESC"`)

**Assign.**

- **Easy:** 6.6 "Check yourself" Q1, Q2; the "Your turn" list (BCA, due at least 5000, smallest first: Bikash 7500, Sita 12000).
- **Core:** Practice Q12: products in a DataTable, a view of stock below 10, smallest stock first. *Rubric: table with columns and rows (2), `RowFilter` and `Sort` correct (2), output or explanation (1).*
- **Stretch:** Add a search box filter with `FilterText.Escape`, and test it with `O'Neil`.

**Use.** Notes 6.6, Figure 6.6, Listings 6.21–6.22 · Interactive: DataView: filter, sort, live view · Exam: Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.7 DataGridView CRUD form

*90 min · Sessions 7–8 (lab) · Hard*

::: keyidea
Bind the grid to a **BindingSource** over a DataTable. The grid edits **memory**; the adapter's `Update` saves it. The grid never meets the database.
:::

**Open with.** "Should we now write code that puts 4 students × 6 columns into text boxes?" No: one control shows and edits a whole table. Draw Figure 6.7 and ask: "Where does a typed value go?"

**Board example.** Students create `CollegeForms`, draw the controls with the names in the table, then enter Listing 6.23 in order: load, save, delete, the rest, running after each part. "One session with the form": add Gita, Ram's due to 1500, delete Bikash, **Save** → "3 row(s) saved", **Reload** → 4 students. [verify] Then add Listing 6.24 (`CellValidating`: semester 1 to 8) and close with a bad value.

**Ask the class.**

1. "Which does the grid change: the DataTable or the database?" → **the DataTable**. "The database" means Figure 6.7 did not land.
2. "Why does Save call `EndEdits()` first?" → **to move the text still being typed into the DataTable**.
3. "Replace `bs.RemoveCurrent()` with `table.Rows.RemoveAt(bs.Position)`. Why does the row come back after Reload?" → **`RemoveAt` does not mark it `Deleted`, so no `DELETE` is sent**; with a filter it may also remove the wrong student.

::: misconception
"When I delete a row in the grid, it is deleted in the database." Close without **Save** and reload: it is back. Ask "Which line sent it to the server?" If there is no `Update`, it was never saved.
:::

**Check before moving on.** "Department 9 is typed and saved. Where is the error caught?" (the table accepts it; Save shows SQL Server's foreign key error 547)

**Assign.**

- **Easy:** 6.7 "Check yourself" Q2, Q3.
- **Core:** *Shop stock manager* (two weeks, pairs): `Product` and `Sale` tables, a grid to add, change and delete products, search, **Low stock**, **Sell**. *Rubric (10): script with keys and `CHECK`, string in App.config (2), grid saves all changes (3), Sell in a transaction passes the test (2), parameters (1), search and low stock in memory (1), clear error messages (1).*
- **Stretch:** Practice Q16, all five faults, in pairs.

**Use.** Notes 6.7, Figure 6.7, Listings 6.23–6.24, properties and events table · Lab: database connectivity; controls and validations · Exam: Q16.
