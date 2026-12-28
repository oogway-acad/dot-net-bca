# Unit 7: Web Application — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 7.1a The web: request and response | 60 min | Easy | thinking POST means encrypted | GET or POST for four forms |
| 7.1b Web Forms, postback, life cycle | 60 min | Hard | "`Page_Load` runs once, like `Form_Load`" | Fix the Add 500 counter |
| 7.2a Query string and cookies | 60 min | Medium | deleting a cookie on the server | Remember the last semester |
| 7.2b Session, Application, Cache | 60 min | Medium | "session data is in the cookie" | Course basket and timeout table |
| 7.3 Client and server validation | 60 min | Medium | a wrong value does not stop `Click` | Validators for mobile and amount |
| 7.4a Accounts and login | 60 min | Hard | why a salt makes equal passwords differ | Register and log in on `CollegeDb` |
| 7.4b Protected page, security, deployment | 60 min | Hard | "I hid the link, so the page is safe" | `TopDue.aspx` for logged-in users |

**Needs from before:** HTML forms; events and `ErrorProvider` validation (Unit 5); `SqlConnection`, parameters and `CollegeDb` (Unit 6). **Sets up:** the students' major project; the same ideas carry over to ASP.NET Core.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.1a The web: request and response

*60 min · Session 1 · Easy*

::: keyidea
The browser sends an HTTP **request**; the server sends one **response**. HTTP is **stateless**: each request stands alone. A dynamic page is made by a program on the server for each request; the browser only ever sees HTML.
:::

**Open with.** The principal wants 2,000 students to see the list from their phones. You cannot install a WinForms program on 2,000 phones, but every phone has a browser. Then open a real site with F12, **Network** tab, and point at the status codes.

**Board example.** Write the request `GET /Search.aspx?semester=8` and the response `HTTP/1.1 200 OK`, headers, empty line, HTML. Add the status codes: 200 OK, 302 after `Response.Redirect`, 404 wrong file name, 500 uncaught exception. Draw Figure 7.2: `about.html` sent unchanged; `Students.aspx` runs a page class that asks the database. Then demo: create `CollegeWeb` (Empty, Web Forms, HTTPS) and `Greet`; view the page source: no C#, but a `__VIEWSTATE` field.

**Ask the class.**

1. "GET or POST for a login?" → **POST, over HTTPS**. "POST is enough" means they think POST encrypts; it only hides the data from the address bar.
2. "A search uses POST. Can you send the result for semester 8 as a link?" → **No; the value is in the body. Use GET.** A wrong answer means they do not know where each method puts the data.
3. "Why can the server send `about.html` faster than `Students.aspx`?" → **it only reads the file; the `.aspx` page needs a page object, the life cycle and the database.**

::: misconception
"The browser runs my C# code." Show the page source: only HTML arrives. The C# runs on the server and is gone before the browser draws anything.
:::

**Check before moving on.** "Who produces a dynamic page, and when?" (a program on the server, for each request)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** For search, login, next page and upload, choose GET or POST and give one reason from the GET/POST table. *Rubric: right method (1 each), reason (1 each).*
- **Stretch:** Open three sites in the browser tools and find one 302 and one 404. Explain what caused each.

**Use.** Notes 7.1, Figures 7.1, 7.2, status code and GET/POST tables · Lab: web application development · Exam: Q1.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.1b Web Forms, postback, life cycle

*60 min · Session 2 · Hard (the idea behind every later page)*

::: keyidea
Each request builds a **new** page object, runs its events in a fixed order, sends HTML and forgets everything. `Page_Load` runs on **every** request, **before** `Click`; only what you store (ViewState, posted values) survives.
:::

**Open with.** Compare each request with a new exam paper: the old answers are not on it. ViewState is a note the student carries along.

**Board example.** Listing 7.2 (`Greet`): `if (!IsPostBack)` sets "Guest" and `ViewState["Clicks"] = 0`; `Click` adds one. Type Asha, click twice: "Hello, Asha!", "Clicks: 2" [verify]. Then draw Figure 7.3 and run `LifeCycle` (Listing 7.4). Students write the three lines first: `PreInit; Init; Load False; PreRender;` then `… Load True; TextChanged; Click; PreRender;` then `… Load True; Click; PreRender;` [verify].

**Ask the class.**

1. ConcepTest 1: "Remove `if (!IsPostBack)`. Type Asha, click three times. A: Asha, 3 · B: Guest, 1 · C: Asha, 1 · D: Guest, 3?" → **B**. A: thinks `Page_Load` runs once. C: thinks posted text arrives after `Page_Load`. D: thinks code cannot overwrite ViewState.
2. "When is `IsPostBack` `false`?" → **on the first request**.
3. "Why no `TextChanged` on line 3?" → **the posted text equals the text in ViewState**.

::: misconception
"My variable is always 0." An ordinary field like `private int clicks;` lives in one page object, and each request makes a new one. Ask: how many page objects were made? Then move the value into ViewState.
:::

**Check before moving on.** "Which runs first, `Load` or `Click`?" (`Load`)

**Assign.**

- **Easy:** Practice Q2, Q3.
- **Core:** "Your turn" of 7.1: the Add 500 button shows 1500 after every click. Explain why, then fix it with ViewState so it shows 1500, 2000, 2500. *Rubric: reason names new page object (2), ViewState used (2), null on first click handled (1).*
- **Stretch:** Practice Q7: the life cycle with a diagram, using the `LifeCycle` output as evidence.

**Use.** Notes 7.1, Figure 7.3, life cycle table, Listings 7.1-7.5 · Interactive: Postback, ViewState and the page life cycle · Lab: Windows and Web Forms · Exam: Q2, Q3, Q7.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.2a Query string and cookies

*60 min · Session 3 · Medium*

::: keyidea
HTTP forgets, so state must be kept somewhere. Client-side stores (ViewState, hidden field, query string, cookie) cost the server nothing, but the **user can read them**, and all except ViewState can be changed freely.
:::

**Open with.** A shopping site still knows your name and cart after five pages. But HTTP is stateless. Where is your name kept? Show the state table with the last column covered and let students guess.

**Board example.** `Details.aspx?id=3` with `int.TryParse(Request.QueryString["id"], out id)`; `?id=x` gives "Wrong address." [verify]. Then Listing 7.7 (`Prefs`): **read** from `Request.Cookies` and test `null`; **create** with `Expires = DateTime.Now.AddDays(30)`, `HttpOnly`, `Secure`, added to `Response.Cookies`; **delete** by sending the same name with a past date. Watch the cookie in the browser tools (**Application** or **Storage**).

**Ask the class.**

1. "How do you delete a cookie?" → **send it again with a past date**. "`Request.Cookies.Remove`" means they think the server can reach into the browser; that changes only the server's copy.
2. "What does `HttpOnly` do?" → **hides the cookie from JavaScript**. `Secure` is the one for HTTPS only.
3. "A cookie with no `Expires`?" → **a session cookie; gone when the browser closes**.

::: misconception
"A cookie is safe storage." The user can open and edit it. Never keep a password, a price or `IsAdmin=true` in one; check every value you read back, as the "last semester" answer checks 1 to 8.
:::

**Check before moving on.** "Theme colour wanted again next month; record number for `Details.aspx`: which technique?" (persistent cookie; query string, checked by the page)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** "Your turn" of 7.2: store `txtSemester.Text` in cookie `LastSemester` for 7 days; on the first visit put it back only if it is 1 to 8. *Rubric: cookie written with expiry (2), `null` test (1), range check (1), only on first visit (1).*
- **Stretch:** Break `Details.aspx` through the address in three ways and show each is handled.

**Use.** Notes 7.2, state table, Listings 7.6, 7.7 · Interactive: Cookies and Session: who keeps what? · Lab: web application development · Exam: Q5, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.2b Session, Application, Cache

*60 min · Session 4 · Medium*

::: keyidea
Session keeps objects for **one visitor on the server**, found by an ID that the `ASP.NET_SessionId` cookie carries. The timeout counts from the **last** request. Application and Cache are shared by **all** users.
:::

**Open with.** Project Figure 7.4: only `ASP.NET_SessionId=k3x9` travels; `UserName = asha` stays on the server.

**Board example.** Listing 7.8 (`Courses`): `Session["Courses"] as List<string>`, create the list if `null`, set the label in `PreRender` so it is not one click behind. Timeout: limit 20, login 10:00, pages 10:15 and 10:33, so the session ends at 10:53. Then `Clear` (empty, session goes on) vs `Abandon` (end it: use for logout). Last: `InProc`, `StateServer`, `SQLServer`; `Application.Lock()` in Listing 7.10; Cache may drop items, so test `null`.

**Ask the class.**

1. ConcepTest 2: "Timeout 20. Login 9:00, pages 9:15, 9:30, click 9:45. A: ended 9:20 · B: ended 9:35 · C: yes, until 9:50 · D: yes, until the browser closes?" → **C**. A: counts from login. B: only one restart. D: thinks a session has no server limit.
2. "What does `ASP.NET_SessionId` contain?" → **only the session ID**.
3. "After each publish, everyone must log in again. Why?" → **`InProc` loses sessions at a restart; use `StateServer` or `SQLServer`**.

::: misconception
"Session data is in a cookie, so it is in the browser." Ask what the user could edit. The cookie holds only the ID; the values stay on the server.
:::

**In-class activity (13 min, pairs, no computer).** "Whose basket?": fill the label column for Asha and Bikash from 10:00 to 10:32. Key lines: 10:03 another session ID; 10:30 is 25 minutes idle, so a new basket; 10:32 `InProc` lost at restart. Ask which changes with `StateServer` (only 10:32: `AI, Networks`).

**Check before moving on.** "Logout: `Clear` or `Abandon`?" (`Abandon`)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** Practice Q8: cookies vs session; choose for cart and language. *Rubric: four differences (2), cart = Session with reason (1.5), language = cookie with reason (1.5).*
- **Stretch:** Practice Q11, using Listings 7.7 to 7.11 as code examples.

**Use.** Notes 7.2, Figure 7.4, session mode table, Listings 7.8-7.11 · Interactive: Cookies and Session: who keeps what? · Lab: web application development · Exam: Q6, Q8, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.3 Client and server validation

*60 min · Session 5 · Medium*

::: keyidea
Validate in the browser to **help the user**, and on the server to **protect the data**. A wrong value does not stop the `Click` handler: only `if (!Page.IsValid) return;` does.
:::

**Open with.** Retrieval: how did `ErrorProvider` and `ValidateChildren()` work? Then: one student leaves the semester empty, one types 80, one sends the form from a program. Help the first two at once, stop all three.

**Board example.** Figure 7.5, then the validator table; cover the "Empty input" column: only `RequiredFieldValidator` fails on empty, so a compulsory semester needs Required **and** Range. Let students meet the jQuery `ScriptResourceMapping` error, then add `UnobtrusiveValidationMode` = `None` to Web.config. Build `Register.aspx` (Listing 7.12) and predict users A, B, C: **4, 3, 2 messages** [verify].

**Ask the class.**

1. ConcepTest 3: "Only a `RangeValidator` 1-8; box empty; handler checks `Page.IsValid`, then `int.Parse`. A: range message · B: returns · C: exception · D: saves 0?" → **C**. A/B: they think empty is out of range. D: thinks empty becomes 0.
2. "Range 1 to 8, no `Type`. Why is 10 accepted?" → **default `String`: "10" sorts between "1" and "8". Set `Type="Integer"`.**
3. "A `CustomValidator` is never called for an empty box. Fix?" → **`ValidateEmptyText="true"`**.

::: misconception
"The browser stopped me, so the server check is a waste." Set `EnableClientScript="false"` and remove the `Page.IsValid` line: wrong data reaches the table. Put the line back and the same messages come after a postback.
:::

**Check before moving on.** "Why check on the server too?" (the browser check can be avoided)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** "Your turn" of 7.3: validators for `txtMobile` (10 digits, starting 9) and `txtAmount` (whole number above 0). *Rubric: Required on both (1), regex `9[0-9]{9}` (2), `CompareValidator` `GreaterThan` with `Type="Integer"` (2).*
- **Stretch:** Practice Q12: event registration form, with the Submit code.

**Use.** Notes 7.3, Figure 7.5, validator table, Listings 7.12-7.15 · Interactive: Client and server validation · Lab: controls and validations · Exam: Q4, Q9, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.4a Accounts and login

*60 min · Session 6 · Hard*

::: keyidea
Never store a password. Store a **salted PBKDF2 hash**: a new random salt per user, many rounds, the salt and count stored beside the hash. The login puts `Session["UserName"]` as the mark "logged in".
:::

**Open with.** A thief copies a table of plain passwords and enters every account, and many people reuse the password for their e-mail. What could we store instead that cannot be read back?

**Board example.** Restore `CollegeDb`, add `WebUser` (Listing 7.16), complete Web.config (Listing 7.17). Run Listing 7.19 twice: `76`, `False`, `True`, `False`. Explain 76 = 6 + 1 + 24 + 1 + 44, and why `first == second` is `False`. Add `UserStore` (Listing 7.20) and find every parameter. Build `Login` (Listings 7.21, 7.22). At the end look at `WebUser`: two users, same password, different hashes.

**Ask the class.**

1. "Why does each user get a different salt?" → **equal passwords give different hashes**, so equal passwords are not visible and ready-made hash lists are useless.
2. "Then how can `Verify` still work?" → **the salt is stored beside the hash; `Verify` reuses it**. A wrong answer means they think hashing can be reversed.
3. "Why does the login message not say *which* is wrong?" → **harder to find which names exist**.

::: misconception
"The login is forgotten at once." The address begins with `http://` while `requireSSL` is on, so the session cookie is not returned. Use `https://`.
:::

**Check before moving on.** "What marks a visitor as logged in on our site?" (`Session["UserName"]`)

**Assign.**

- **Easy:** In your own words, explain each of the four output lines of Listing 7.19.
- **Core:** Register two users with the same password and log in as each. Submit a screenshot of `WebUser` and a paragraph on why the hashes differ. *Rubric: both accounts work (2), hashes shown (1), salt explained (2).*
- **Stretch:** Explain why `Verify` compares every byte instead of stopping at the first difference.

**Use.** Notes 7.4, Figure 7.6, Listings 7.16-7.22 · Lab: database connectivity · Exam: Q13 (b), (c).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.4b Protected page, security, deployment

*60 min · Session 7 · Hard*

::: keyidea
On **every** request, a protected page checks the session first. Then check the input, use parameters and **encode the output**. A `Label` does not encode; `Server.HtmlEncode` does.
:::

**Open with.** "I hid the link to `Students.aspx`." Type its address in a fresh browser. Anybody can.

**Board example.** Listing 7.24: `Session["UserName"] as string`, redirect if `null`, *outside* `if (!IsPostBack)`; `DataBind()` or nothing appears. Run the 7 test steps [verify]. Then Listing 7.25: `<script>` printed raw vs `&lt;script&gt;…`. Logout: `Abandon()` plus expiring `ASP.NET_SessionId`. Session fixation: the ID does not change at login; real sites use Forms Authentication or ASP.NET Identity. Demo **Publish > Folder**: `.aspx`, Web.config, `bin`, no `.cs`.

**Ask the class.**

1. ConcepTest 4: "`lblName.Text = Server.HtmlEncode(txtName.Text);` with `<b>Asha</b>`. What does the user *see*? A: bold Asha · B: `<b>Asha</b>` · C: `&lt;b&gt;…` · D: plain Asha?" → **B**. C mixes the page source with the screen; D thinks encoding removes tags.
2. "The session check sits inside `if (!IsPostBack)`. Asha times out, then changes semester. What goes wrong?" → **the check is skipped and students are shown to a visitor no longer logged in**.
3. "What prevents XSS?" → **encoding the output**.

::: misconception
"Our login is good enough for a real site." It shows the idea but allows session fixation. Use Forms Authentication or ASP.NET Identity.
:::

**Check before moving on.** "Where must a protected page check the session?" (in `Page_Load`, on every request)

**Assign.**

- **Easy:** Practice Q10 (find four faults).
- **Core:** "Your turn" of 7.4: `TopDue.aspx` with `DueFrom(decimal min)`, validators and a session check. For 7000: Sita, then Bikash. *Rubric: parameter used (2), session check (2), `Page.IsValid` (1), right rows (1).*
- **Stretch:** Practice Q13: design the whole Butwal results site.

**Use.** Notes 7.4, danger table, Listings 7.23-7.25 · Lab: web application development, error handling · Exam: Q10, Q13.
