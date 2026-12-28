# Unit 6: Data Access Using ADO.NET — Teacher Guide

## At a glance
**Hours:** 8 (eight 60-minute sessions). Sessions 2, 3, 4, 7 and 8 need the lab with Visual Studio and LocalDB or SQL Express. The others need a projector with Visual Studio.

**Learning objectives**
1. Compare classic ADO with ADO.NET.
2. Explain the architecture: provider, disconnected objects, connection strings.
3. Read and change SQL Server data safely.
4. Build and fill a DataSet with keys and relations.
5. Add, modify and delete rows, predict each RowState, and save.
6. Filter and sort with a DataView.
7. Create a form that edits a table through a DataGridView.

**Hardest ideas**
- **The DataSet is a copy.** Changing it does not change the database (6.4, 6.7).
- **`AcceptChanges` does not save.** Called before `Update`, it loses the changes without an error (6.5).
- **A parameter is not text joined to the SQL.** The value travels separately (6.3).

## Run this once in the lab before class
The server and window code was compiled but never run on Windows, so the results below are expected, not observed. [verify]

1. **Database script** (Listing 6.1). Run it in **SQL Server Object Explorer** with a *student* account. Expect 4 students and 2 departments. Then run Listing 6.8.
2. **Console program** (Listing 6.10). Compare with the printed result. It changes the data, so to repeat it run `USE master; DROP DATABASE CollegeDb;` in the query window, then the script again.
3. **CRUD form** (Listings 6.23 and 6.24) on fresh data. Follow the steps of "One session with the form": expect "3 row(s) saved". Also try **Reload** and the search box.
4. **Close with `abc`.** Type `abc` in a Due cell and, without leaving the cell, click X. Expect the `DataError` message, then "Discard unsaved changes?". **No** keeps the window open; Esc restores the old due. Repeat with **Yes**: the window closes.
5. **Close with `9`.** Type `9` in a Semester cell and click X. Expect "Semester must be 1 to 8.", then the same question. **No**, then Esc, restores the old semester. **Yes** closes. Open the form again: no 9 was saved.

Write down any difference and correct the notes before printing.

## Session plan

### Session 1 (60 min): ADO, ADO.NET and the architecture (6.1, 6.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 3 questions in "Before you start" | Before you start |
| 5-12 | The two clerks and the Excel file: what can go wrong? | The big picture, Figure 6.1 |
| 12-27 | Mini-lecture: connected and disconnected; ADO and ADO.NET. Cover the right column of the table and let students guess | 6.1 |
| 27-35 | Pairs: connected or disconnected for each task in the example? | 6.1 example |
| 35-50 | Mini-lecture: draw Figure 6.2 step by step; students name each box | 6.2, Figure 6.2 |
| 50-55 | 6.2 "Check yourself" Q1 | 6.2 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min, lab): Database and connection string (6.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.1 "Check yourself" Q1 and Q2 | 6.1 |
| 5-20 | Students create the sample database. Explain `GO` and `N'…'` | 6.2, Listing 6.1 |
| 20-32 | Mini-lecture: parts of a connection string; the two kinds of login; App.config | 6.2, Listing 6.2 |
| 32-47 | Students build `CollegeApp` and run `TestConnection` | 6.2, Listing 6.3 |
| 47-55 | Break it: misspell the server, then the database. Read the errors together | 6.2, 6.3 error table |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min, lab): Commands and readers (6.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.2 "Check yourself" Q2 and Q3 | 6.2 |
| 5-18 | Mini-lecture: `using`, the three Execute methods | 6.3 |
| 18-30 | Students add and run `CountStudents` and `AddStudent`, then add the same number twice | 6.3, Listing 6.4 |
| 30-42 | Mini-lecture: act out Figure 6.3. One student is the reader and hands over one row card for each `Read()` | 6.3, Listing 6.5, Figure 6.3 |
| 42-55 | Pairs: "Your turn", average due of a department | 6.3 |
| 55-60 | Exit ticket, Session 3 | |

### Session 4 (60 min, lab): Injection, transactions, stored procedures (6.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.3 "Check yourself" Q1 | 6.3 |
| 5-17 | Run Listing 6.6. Students predict the third line before it appears | 6.3 |
| 17-25 | ConcepTest 1: vote, pair discussion, re-vote | 6.3 |
| 25-40 | Mini-lecture: transaction. Ask "the power fails here: what is in each table?" at three lines of `PayFee` | 6.3, Listing 6.7 |
| 40-50 | Stored procedure: create it, then call it | 6.3, Listings 6.8 and 6.9 |
| 50-55 | 6.3 "Check yourself" Q2 | 6.3 |
| 55-60 | Exit ticket, Session 4 | |

### Session 5 (60 min): Other DBMS; the DataSet (6.3, 6.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: name the three Execute methods and what each returns | 6.3 |
| 5-18 | Mini-lecture: provider table and parameter styles; Listing 6.12; the VB.NET box | 6.3 |
| 18-22 | 6.3 "Check yourself" Q3 | 6.3 |
| 22-37 | Mini-lecture: object model; run Listing 6.15 line by line | 6.4, Figure 6.4 |
| 37-45 | `Fill`: who opens the connection, what is not brought? | 6.4, Listing 6.16 |
| 45-55 | ConcepTest 2, then DataReader or DataSet? | 6.4 |
| 55-60 | Exit ticket, Session 5 | |

### Session 6 (60 min): Changing rows and saving (6.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.4 "Check yourself" Q1 and Q3 | 6.4 |
| 5-20 | Mini-lecture: RowState table and Figure 6.5; run Listing 6.17 | 6.5, Figure 6.5 |
| 20-35 | In-class activity: "Be the adapter"; check with the interactive page "RowState: what will Update send?" | 6.5 |
| 35-42 | ConcepTest 3: vote, pair discussion, re-vote | 6.5 |
| 42-55 | Mini-lecture: `SqlCommandBuilder`, its limits, concurrency, the two traps | 6.5, Listings 6.18 and 6.20 |
| 55-60 | Exit ticket, Session 6 | |

### Session 7 (60 min, lab): DataView; start the form (6.6, 6.7)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.5 "Check yourself" Q1-Q3 | 6.5 |
| 5-18 | Mini-lecture: run Listing 6.21, with predictions; then the interactive page "DataView: filter, sort, live view" | 6.6, Figure 6.6 |
| 18-25 | ConcepTest 4: vote, pair discussion, re-vote | 6.6 |
| 25-33 | Pairs: "Your turn", a filtered, sorted list | 6.6 |
| 33-38 | Figure 6.7: where does a typed value go? | 6.7, Figure 6.7 |
| 38-55 | Students create `CollegeForms` and draw the controls, with the names in the table | 6.7 |
| 55-60 | Exit ticket, Session 7 | |

### Session 8 (60 min, lab): The CRUD form and revision (6.7)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.6 "Check yourself" Q1 and Q2 | 6.6 |
| 5-25 | Students enter Listing 6.23 in order: load, save, delete, the rest. Run after each part | 6.7 |
| 25-37 | "One session with the form", steps 1-6 | 6.7 |
| 37-44 | Add Listing 6.24. Close the form with a bad value and explain the question that appears | 6.7 |
| 44-55 | Pairs: one fault each from Q16 (a) to (e), then share | Practice questions |
| 55-60 | Exit ticket, Session 8 | |

If time is short, give students Listing 6.23 as a file, and set Q14 and Q15 as homework. Keep the activity in Session 6.

## ConcepTests
After each answer, the wrong options are listed with the false belief behind them. The results of 3 and 4 were checked by running the code.

**ConcepTest 1.** `CountByName` (answer of Q10) uses `@name`. The user types `x' OR '1'='1`. The table has 4 students. What does it return?
A. 4  B. 0  C. An SQL syntax error  D. 1
**Answer: B.** A: the parameter is pasted into the SQL. C: the quote still breaks the statement. D: the database ignores the part after the quote.

**ConcepTest 2.** `table = StudentDb.LoadStudents();` has finished. Then SQL Server is stopped. What does `table.Rows.Count` give?
A. 4  B. 0  C. A `SqlException`  D. It waits for the server
**Answer: A.** B: rows vanish when the connection closes. C and D: the DataTable asks the server at each use.

**ConcepTest 3.** `t` has two unchanged rows. What does this print?

```csharp
t.Rows[0].Delete();
DataRow bag = t.Rows.Add("Bag");
bag.Delete();
Console.WriteLine(t.Rows.Count + " " + t.GetChanges().Rows.Count);
```

A. `1 1`  B. `2 1`  C. `3 2`  D. `1 2`
**Answer: B.** A: `Delete` removes a saved row at once. C: a deleted new row is also kept and marked. D: deleted rows are not counted but are all saved.

**ConcepTest 4.** With the sample data, `view.RowFilter = "Due > 0"` shows 3 rows. Now `st.Rows.Find(2)["Due"] = 100m;` runs. What is `view.Count`?
A. 3, until `RowFilter` is set again  B. 4  C. 3, until `Update` is called  D. 1
**Answer: B.** A: a view is a copy made once. C: a view shows only saved data. D: the view shows only changed rows.

## In-class activity
**"Be the adapter"** (15 min, Session 6, pairs)

Write the actions on the board. All start from `SampleData.Create()`, table `Student`. Pairs fill the last two columns without a computer. Then run the actions and check.

| Row | Action | RowState | `Update` sends |
|---|---|---|---|
| 1 Sita | none | Unchanged | nothing |
| 2 Ram | due set to 500 | Modified | `UPDATE` |
| 3 Asha | `Rows.Remove(row)` | Detached | nothing |
| 4 Bikash | due set to 1, then `Delete()` | Deleted | `DELETE` |
| 5 Gita | `Rows.Add`, then semester changed | Added | `INSERT` |
| 6 Hari | `Rows.Add`, then `Delete()` | Detached | nothing |

Hide the last two columns until the end.

**Expected output:** the filled table, and three answers. How many rows are in `Rows`? (4, because Bikash is still there.) How many are to save? (3.) Which student is gone from the screen but stays in the database? (Asha.) Then ask: "What if we call `AcceptChanges()` now?" (3 rows remain and 0 are to save.)

## Exit ticket
**Session 1**
1. Name the four main objects of a provider. *(Connection, Command, DataReader, DataAdapter)*
2. Does a DataSet belong to the provider? *(no, to `System.Data`)*

**Session 2**
1. Which part of the string asks for a Windows login? *(`Integrated Security=True`)*
2. Why keep the string in App.config? *(change it without recompiling)*

**Session 3**
1. Which Execute method suits `SELECT COUNT(*)`? *(`ExecuteScalar`)*
2. Why must `Read()` come before the first value? *(the reader starts before the first row)*

**Session 4**
1. Can a table name be a parameter? *(no, only values)*
2. What does a rollback do? *(cancels all changes of the transaction)*

**Session 5**
1. How are `?` parameters matched? *(by order)*
2. Is the connection open after `Fill`, if you did not open it? *(no)*

**Session 6**
1. Which state makes `Update` send an `INSERT`? *(`Added`)*
2. `Delete` or `Remove`, if the row must leave the database? *(`Delete`)*

**Session 7**
1. Write a `Sort` for the largest due first. *(`"Due DESC"`)*
2. Does a DataView hold its own rows? *(no)*

**Session 8**
1. Which object does the grid change: the DataTable or the database? *(the DataTable)*
2. Why does Save call `EndEdits()` first? *(to move typed text into the DataTable)*

## Common sticking points
- **"My change disappeared after Reload."** Ask: "Which line sent it to the server?" If there is no `Update`, it was never saved.
- **`null` and `DBNull.Value`.** An empty box and no box. `null`: there is no row. `DBNull.Value`: the row exists, but its cell is empty.
- **`NullReferenceException` at the connection string.** Check the name, and check that App.config is in the project that *starts*. A copied `StudentDb.cs` does not bring it.
- **A method runs twice, with different results.** The database remembers. Number 5 exists after the first run, so `AddStudent` returns `False`.
- **Delete fails for Sita.** After `PayFee`, a row in `Payment` refers to her. This is the foreign key doing its work.
- **Why not one open connection for the whole program?** Compare it with a library book that you keep all year but read for one hour.

## Assignment idea
**Shop stock manager** (two weeks, pairs). Create a database with `Product(Code, Name, Price, Stock)` and `Sale(SaleId, Code, Qty)`. Build a Windows form with a grid to add, change and delete products, a search box, a **Low stock** button (stock below 10) and a **Sell** button. Submit the SQL script and the source, without `bin` and `obj`.

Test: a product has stock 10. Selling 4 leaves 6 and adds one sale. Selling 7 next is refused: the stock stays 6 and no sale is added.

| Criterion | Marks |
|---|---|
| Script with keys and a `CHECK` on stock; connection string in App.config | 2 |
| Grid saves added, changed and deleted rows | 3 |
| Sell uses a transaction and passes the test | 2 |
| Every user value in SQL is a parameter | 1 |
| Search and Low stock work without asking the server again | 1 |
| Clear messages for `SqlException` and wrong cell values | 1 |
