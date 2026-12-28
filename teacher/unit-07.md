# Unit 7: Web Application — Teacher Guide

## At a glance
**Hours:** 7 (seven 60-minute sessions). Sessions 2 to 7 need the lab with Visual Studio. Sessions 6 and 7 also need LocalDB or SQL Express. Session 1 needs a projector with Visual Studio and a browser.

**Learning objectives**
1. Explain browser and server, GET and POST, static and dynamic pages.
2. Create a Web Form and predict the order of its events.
3. Choose a suitable way to keep state.
4. Create, read and delete cookies and session data.
5. Validate with validator controls, and check again on the server.
6. Build a site with registration, login, a protected page and a list from SQL Server.
7. Find and correct common security faults.

**Hardest ideas**
- **Every request gets a new page object.** Ordinary fields are lost (7.1).
- **`Page_Load` runs before `Click`, on every request** (7.1).
- **A wrong value does not stop the `Click` handler.** Only `Page.IsValid` in the code does (7.3).

## Run this once in the lab before class
The pages were compiled but never run in IIS Express, so the results below are expected, not observed. [verify]

1. **Project.** With a *student* account, create `CollegeWeb` with the steps in 7.1. Check that the template **ASP.NET Web Application (.NET Framework)** exists and that the `https://` page opens.
2. **Small pages.**
   - `Greet`: type Asha and click twice. Expect "Hello, Asha!" and "Clicks: 2".
   - `LifeCycle`: expect the three lines printed in 7.1.
   - `Details.aspx?id=3`, then `?id=x`: expect "Student number 3", then "Wrong address."
   - `Prefs`: save, close the browser, open again. Expect "Language: ne". Then forget it.
   - `Courses`: follow the table in 7.2.
3. **jQuery validation setting.** Open a page with a validator *before* you add the setting. Expect the error text in 7.3. Then use the Web.config of Listing 7.17. The error must go.
4. **Unit 6 database.** Restore the original rows: close programs that use it, run `USE master; DROP DATABASE CollegeDb;`, then Listings 6.1 and 7.16. This deletes all accounts.
5. **Registration.** Enter users A, B and C from 7.3. Expect 4, 3 and 2 messages. Set `EnableClientScript="false"` on the validators and repeat: the same messages now come after a postback, and the password boxes are empty.
6. **Login flow.** Follow the 7 steps of "Testing the whole application". Note how long one login takes; 600,000 rounds may feel slow on an old PC.
7. **`TopDue`** (answer of 7.4): 7000 gives Sita, then Bikash.

Write down any difference and correct the notes before printing.

## Session plan

### Session 1 (60 min): The web and the first page (7.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 3 questions in "Before you start" | Before you start |
| 5-10 | 2,000 phones and one WinForms program: what is the problem? | The big picture, Figure 7.1 |
| 10-25 | Mini-lecture: request, response, status codes, static and dynamic. Open the browser tools (F12, **Network**) on a real site | 7.1, Figure 7.2 |
| 25-33 | Pairs: GET or POST for search, login, next page, upload? Then show the table | 7.1 |
| 33-48 | Live demo: create the project and `Greet` | 7.1, Listings 7.1 and 7.2 |
| 48-55 | View the page source together. Where is the C#? Where is `__VIEWSTATE`? | 7.1 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min, lab): Postback and life cycle (7.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 7.1 "Check yourself" Q1 and Q3 | 7.1 |
| 5-18 | Students build `Greet` | 7.1 |
| 18-30 | Mini-lecture: postback, `IsPostBack`, ViewState; server and HTML controls; step through the interactive page "Postback, ViewState and the page life cycle" | 7.1 |
| 30-37 | ConcepTest 1: vote, pair discussion, re-vote. Then run it | 7.1 misconception |
| 37-48 | Build `LifeCycle`. Students write the three lines *before* they run it | 7.1, Figure 7.3, Listing 7.4 |
| 48-55 | Pairs: "Your turn", the Add 500 button | 7.1 |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min, lab): State and cookies (7.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 7.1 "Check yourself" Q2 | 7.1 |
| 5-20 | Mini-lecture: the state table. Cover the last column and let students guess | 7.2 |
| 20-27 | Students build `Details` and try to break it through the address | 7.2, Listing 7.6 |
| 27-42 | Build `Prefs`. Watch the cookie in the browser tools (**Application** or **Storage**) | 7.2, Listing 7.7 |
| 42-55 | Pairs: "Your turn", the last semester | 7.2 |
| 55-60 | Exit ticket, Session 3 | |

### Session 4 (60 min, lab): Session, Application, Cache (7.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 7.2 "Check yourself" Q1 and Q3 | 7.2 |
| 5-18 | Mini-lecture: what travels and what stays; timeout; `Clear` and `Abandon`; project the interactive page "Cookies and Session: who keeps what?" | 7.2, Figure 7.4 |
| 18-28 | Students build `Courses`, then open it in a second browser | 7.2, Listing 7.8 |
| 28-41 | In-class activity: "Whose basket?" | 7.2 |
| 41-47 | ConcepTest 2: vote, pair discussion, re-vote | 7.2 |
| 47-55 | Mini-lecture: session modes, Application, Cache; "Check yourself" Q2 | 7.2, Listings 7.9 to 7.11 |
| 55-60 | Exit ticket, Session 4 | |

### Session 5 (60 min, lab): Validation (7.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: how did `ErrorProvider` and `ValidateChildren()` work? | Unit 5 |
| 5-17 | Mini-lecture: two checks, the validator table, the column "Empty input" | 7.3, Figure 7.5 |
| 17-23 | Let students meet the jQuery error, then correct Web.config | 7.3 |
| 23-38 | Build `Register.aspx`. Give Listing 7.12 as a file with two validators removed | 7.3, Listings 7.12 to 7.14 |
| 38-45 | Pairs: cover the answers; what do users A, B and C see? | 7.3 |
| 45-55 | ConcepTest 3, then turn client checks off and test again; compare with the interactive page "Client and server validation" | 7.3 |
| 55-60 | Exit ticket, Session 5 | |

### Session 6 (60 min, lab): Accounts and login (7.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 7.3 "Check yourself" Q1-Q3 | 7.3 |
| 5-13 | Students restore the database, create `WebUser`, complete Web.config | 7.4, Listings 7.16 and 7.17 |
| 13-27 | Mini-lecture: hash, salt, many rounds. Run Listing 7.19 twice | 7.4, Listing 7.18 |
| 27-35 | Add `UserStore` and `StudentStore` from a file; find every parameter | 7.4, Listing 7.20 |
| 35-50 | Students build `Login`, register and log in (`Students.aspx` may still be empty) | 7.4, Figure 7.6, Listings 7.21 and 7.22 |
| 50-55 | Look at `WebUser` together: two users, same password, different hashes | 7.4 |
| 55-60 | Exit ticket, Session 6 | |

### Session 7 (60 min, lab): Protected page, security, deployment (7.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 7.4 "Check yourself" Q1 and Q2 | 7.4 |
| 5-20 | Students build `Students.aspx` and test steps 1 to 7 | 7.4, Listings 7.23 and 7.24 |
| 20-30 | Mini-lecture: XSS and encoding; session fixation; the danger table | 7.4, Listing 7.25 |
| 30-36 | ConcepTest 4: vote, pair discussion, re-vote | 7.4 |
| 36-43 | Demo: publish to a folder. What is missing in it? Then ASP.NET Core in two minutes | 7.4 |
| 43-55 | Groups: one fault each from Q13 (a) to (f), then share | Practice questions |
| 55-60 | Exit ticket, Session 7 | |

If time is short, set "Your turn" of 7.4 and Q10 to Q12 as homework. Keep the activity in Session 4.

## ConcepTests
After each answer, the wrong options are listed with the false belief behind them. 1 was run on a small stand-in for ASP.NET, and the encoding in 4 with `HtmlEncode`. 2 and 3 follow from the rules in the notes.

**ConcepTest 1.** In `Greet`, a student removes `if (!IsPostBack)`, so both lines in it run always. A user types Asha and clicks three times. What does the page show?
A. Hello, Asha! Clicks: 3  B. Hello, Guest! Clicks: 1  C. Hello, Asha! Clicks: 1  D. Hello, Guest! Clicks: 3
**Answer: B.** A: `Page_Load` runs only at the first visit. C: posted text is put in after `Page_Load`. D: ViewState cannot be overwritten by code.

**ConcepTest 2.** The timeout is 20 minutes. Asha logs in at 9:00 and opens pages at 9:15 and 9:30. She clicks at 9:45. Is she logged in?
A. No, it ended at 9:20  B. No, it ended at 9:35  C. Yes, until 9:50 if she had not clicked  D. Yes, until she closes the browser
**Answer: C.** A: the time counts from the login. B: only the first request after the login restarts the clock. D: a session has no time limit on the server.

**ConcepTest 3.** The semester box has only a `RangeValidator` from 1 to 8. The user leaves it empty and clicks Register. The handler starts with `if (!Page.IsValid) return;` and then calls `int.Parse(txtSemester.Text)`. What happens?
A. "Semester must be 1 to 8." appears  B. The handler returns  C. `int.Parse` throws an exception  D. Semester 0 is saved
**Answer: C.** A and B: empty is outside the range. D: empty text becomes 0.

**ConcepTest 4.** A user types `<b>Asha</b>`. The code is `lblName.Text = Server.HtmlEncode(txtName.Text);` (assume that the request is accepted). What does the user *see*?
A. Asha in bold  B. `<b>Asha</b>`  C. `&lt;b&gt;Asha&lt;/b&gt;`  D. Asha, not bold
**Answer: B.** A: encoding changes nothing in the browser. C: mixes the page source with the screen. D: encoding removes tags.

## In-class activity
**"Whose basket?"** (13 min, Session 4, pairs)

The page is `Courses`, the mode is `InProc`, and the timeout is 20 minutes. Write the events on the board. Pairs fill the last column without a computer.

| Time | Event | Label shows |
|---|---|---|
| 10:00 | Asha opens the page | `Nothing chosen.` |
| 10:02 | Asha adds AI | `AI` |
| 10:03 | Bikash opens the page on another PC | `Nothing chosen.` |
| 10:05 | Asha adds Networks | `AI, Networks` |
| 10:30 | Asha adds AI | `AI` |
| 10:31 | Asha adds Networks | `AI, Networks` |
| 10:32 | A new version is published; Asha opens the page again | `Nothing chosen.` |

Hide the last column until the end.

**Expected output:** the filled table, and one sentence each for 10:03 (another session ID), 10:30 (25 minutes without a request, so the basket is new) and 10:32 (`InProc` data is lost at a restart). Then ask: "Which answers change with `StateServer`?" (Only 10:32: `AI, Networks`.)

## Exit ticket
**Session 1**
1. Who produces a dynamic page, and when? *(a program on the server, for each request)*
2. GET or POST for a login? *(POST, over HTTPS)*

**Session 2**
1. When is `IsPostBack` `false`? *(on the first request)*
2. Which runs first, `Load` or `Click`? *(`Load`)*

**Session 3**
1. How do you delete a cookie? *(send it again with a past date)*
2. What does `HttpOnly` do? *(hides the cookie from JavaScript)*

**Session 4**
1. What does the cookie `ASP.NET_SessionId` contain? *(only the session ID)*
2. Which method suits logout, `Clear` or `Abandon`? *(`Abandon`)*

**Session 5**
1. Which validator refuses an empty box by default? *(`RequiredFieldValidator`)*
2. Why check on the server too? *(the browser check can be avoided)*

**Session 6**
1. Why does each user get a different salt? *(equal passwords give different hashes)*
2. What marks a visitor as logged in on our site? *(`Session["UserName"]`)*

**Session 7**
1. Where must a protected page check the session? *(in `Page_Load`, on every request)*
2. What prevents XSS? *(encoding the output)*

## Common sticking points
- **"My variable is always 0."** Compare each request with a new exam paper: the old answers are not on it. ViewState is a note that the student carries along.
- **"`MessageBox.Show` would be easier."** The code runs on the server, so the window would open there, if at all. Use a label.
- **The login is forgotten at once.** The address begins with `http://`, but `requireSSL` is on. Use `https://`.
- **Five students instead of four.** The Unit 6 program changed the data. Restore the database, then register again.
- **"Is our login good enough for a real site?"** No. It shows the idea, but it allows session fixation (7.4). Use Forms Authentication or ASP.NET Identity.

## Assignment idea
**Event registration site** (two weeks, pairs). Build a Web Forms site for a college event. Visitors register with name, e-mail, age (16 to 60) and a password. After the login, a user sees the list of participants and can filter it by age. Submit the SQL script, the source without `bin` and `obj`, and a test table.

Test: with client checks off, age 15 and an empty age are both refused. The list page, opened without a login, leads to the login page. The name `<b>Ram</b>` is never shown in bold.

| Criterion | Marks |
|---|---|
| Validation on both sides, with `Page.IsValid` | 3 |
| Login, protected page and logout | 2 |
| Salted hashes; every user value in SQL is a parameter | 2 |
| List in a `GridView` with a filter, output encoded | 2 |
| Test table that includes the wrong cases | 1 |
