# Unit 7: Web Application

## Learning objectives
By the end of this unit you will be able to:

1. Explain how a browser and a web server work together, and compare GET with POST and static with dynamic pages. *(Understand)*
2. Create an ASP.NET Web Forms page with code-behind, and predict the order of its events on a first request and on a postback. *(Apply)*
3. Choose a suitable way to keep state: ViewState, query string, cookie, Session, Application or Cache. *(Evaluate)*
4. Write C# code that creates, reads and deletes cookies and session data. *(Apply)*
5. Validate a form with the ASP.NET validator controls, and explain why the server must check again. *(Apply)*
6. Build a small web application with registration, login, a protected page and a list from SQL Server. *(Create)*
7. Find common security faults in a web page and correct them. *(Analyse)*

## Before you start
- HTML forms and a little JavaScript (basic web course).
- Events, handlers and input validation with `ErrorProvider` (Unit 5).
- `SqlConnection`, parameters and the database `CollegeDb` (Unit 6).

::: check
1. In a WinForms form, what does `errors.SetError(txtAge, "Age must be a number.")` do, and what does an empty message do?
2. Why do we write `WHERE Name = @name` and not join the text of a text box into the SQL?
3. In HTML, what do the attributes `action` and `method` of a `<form>` element mean?
:::

## The big picture
In Unit 6 the accounts office got a Windows program. Now the principal wants more: every student should see the list from a phone at home. You cannot install a WinForms program on 2,000 phones. But each phone already has a browser. If the program runs on *one* server and sends pages to the browsers, nothing has to be installed.

This changes how you program. Many users share one running program, the server forgets each user after every page, and anybody in the world can send it data. Figure 7.1 shows how the four topics answer these problems.

```mermaid
%% caption: Figure 7.1 — Concept map of Unit 7
mindmap
  root((Web application))
    7.1 Basic concepts
      HTTP, GET and POST
      Web Forms page
      Life cycle, postback
    7.2 State
      ViewState
      Cookies
      Session
    7.3 Validation
      In the browser
      On the server
    7.4 Building
      Login and list
      Security
      Deployment
```

The pages in this unit were compiled for .NET Framework 4.8, but they were not run in a browser; page sketches and page results are *expected* results, so your teacher should run each page once in the lab first. [verify] Console programs and their outputs were run.

## 7.1 Basic Concepts of Web Application Development
You type the address of your college website and a page appears. Who sent it? Was it ready in a file, or was it made for you at that moment?

::: definition
In the **client-server** model, one program, the **client**, asks for something, and another program, the **server**, answers. On the web the client is the browser.

A **web server** is a program that waits for requests from browsers and sends back pages and files. **IIS** (Internet Information Services) is the web server of Windows. **IIS Express** is a small version that Visual Studio uses for testing.

A **web application** is a program that runs on a web server and that users reach with a browser.
:::

### Request and response
**HTTP** (HyperText Transfer Protocol) is the set of rules for the conversation. The browser sends a **request**; the server sends one **response**. **HTTPS** is HTTP inside an encrypted connection.

Suppose a student opens a search page for semester 8. The browser sends:

```text
GET /Search.aspx?semester=8 HTTP/1.1
Host: localhost:44321
```

The server answers with a status line, some headers, an empty line and the page:

```text
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8

<!DOCTYPE html>
<html> ... </html>
```

The number is the **status code**:

| Code | Meaning | When you meet it |
|---|---|---|
| 200 | OK | The page came |
| 302 | Found: go to another address | After `Response.Redirect` |
| 404 | Not found | Wrong file name in the address |
| 500 | Error in the server code | An exception that your page did not catch |

HTTP is **stateless**: each request stands alone, and the server does not remember the one before. Section 7.2 deals with this.

### Static and dynamic pages
::: definition
A **static page** is a file that the server sends unchanged; every user gets the same content. A **dynamic page** is produced by a program on the server for each request, so its content can depend on the user, the time or a database.
:::

Figure 7.2 shows both cases.

```mermaid
%% caption: Figure 7.2 — A static and a dynamic request
sequenceDiagram
  participant B as Browser
  participant S as Web server
  participant A as ASP.NET page
  participant D as Database
  B->>S: GET /about.html
  S-->>B: The file, unchanged
  B->>S: GET /Students.aspx
  S->>A: Run the page class
  A->>D: SELECT students
  D-->>A: Rows
  A-->>S: HTML with the rows
  S-->>B: HTML
```

The browser receives plain HTML in both cases. It never sees your C# code.

### GET and POST
| Point | GET | POST |
|---|---|---|
| Where the data goes | In the address, after `?` | In the body of the request |
| Visible | Yes: address bar, history, server logs | Not in the address |
| Size | Short; ASP.NET accepts 2,048 characters of query string by default | Large; 4 MB by default in ASP.NET |
| Bookmark and share | Yes | No |
| Use for | Reading: search, next page | Changing: login, save, upload |
| Reloading the page | Harmless | The browser warns, because it sends the data again |

POST hides the data from the address bar, but only HTTPS encrypts it on the network.

### ASP.NET Web Forms
::: definition
**ASP.NET** is the part of the .NET Framework for web applications. **Web Forms** is its style of building pages from controls and events, much like WinForms.

A **Web Form** is a page with two parts: the **`.aspx` file** holds the markup (HTML and controls), and the **code-behind file** (`.aspx.cs`) holds a C# class with the event handlers.
:::

::: {.example title="Your first Web Forms project"}
In the Visual Studio Installer, the workload **ASP.NET and web development** must be present, with the component **.NET Framework project and item templates**.

1. Choose **File > New > Project > ASP.NET Web Application (.NET Framework)** for C#. Name it `CollegeWeb` and select **.NET Framework 4.8**.
2. In the next window choose **Empty**, tick **Web Forms**, keep **Configure for HTTPS** ticked, and click **Create**.
3. In Solution Explorer right-click the project, then **Add > Web Form**. Name it `Greet`.
4. Open `Greet.aspx`. The tabs **Design**, **Split** and **Source** show the page in different ways. Drag controls from the Toolbox, or type Listing 7.1 in Source.
5. In Design, double-click the button. Visual Studio writes the handler and the attribute `OnClick`. **F7** opens the code-behind.
6. Press **Ctrl+F5**. IIS Express starts and the browser opens an address such as `https://localhost:44321/Greet.aspx`. If Windows asks whether to trust the IIS Express certificate, choose Yes.
:::

```html
<%@ Page Language="C#" AutoEventWireup="true" CodeBehind="Greet.aspx.cs" Inherits="CollegeWeb.Greet" %>
<%-- Listing 7.1 - Greet.aspx --%>
<!DOCTYPE html>
<html lang="en">
<head runat="server">
    <title>Greeting</title>
</head>
<body>
    <form id="form1" runat="server">
        <asp:Label ID="lblName" runat="server" AssociatedControlID="txtName" Text="Your name:" />
        <asp:TextBox ID="txtName" runat="server" MaxLength="50" />
        <asp:Button ID="btnGreet" runat="server" Text="Greet" OnClick="btnGreet_Click" />
        <p><asp:Label ID="lblMessage" runat="server" /></p>
        <p><asp:Label ID="lblCount" runat="server" /></p>
    </form>
</body>
</html>
```

```csharp
// Listing 7.2 - Greet.aspx.cs
using System;

namespace CollegeWeb
{
    public partial class Greet : System.Web.UI.Page
    {
        protected void Page_Load(object sender, EventArgs e)
        {
            if (!IsPostBack)                        // first visit only
            {
                txtName.Text = "Guest";
                ViewState["Clicks"] = 0;
            }
        }

        protected void btnGreet_Click(object sender, EventArgs e)
        {
            int clicks = (int)ViewState["Clicks"] + 1;
            ViewState["Clicks"] = clicks;
            lblMessage.Text = "Hello, " + Server.HtmlEncode(txtName.Text) + "!";
            lblCount.Text = "Clicks: " + clicks;
        }
    }
}
```

Expected page after the user types Asha and clicks twice:

```text
+-- https://localhost:44321/Greet.aspx -----+
|  Your name: [ Asha        ]  [ Greet ]    |
|  Hello, Asha!                             |
|  Clicks: 2                                |
+-------------------------------------------+
```

1. The first line of the `.aspx` file is the **`@ Page` directive**. `CodeBehind` names the C# file and `Inherits` names the class. `AutoEventWireup="true"` connects methods with names such as `Page_Load` to the page events.
2. `partial` works as in WinForms. Visual Studio keeps the fields `txtName`, `btnGreet` and so on in a third file, `Greet.aspx.designer.cs`.
3. `Server.HtmlEncode` makes the user's text safe to show. Section 7.4 explains why.

Later listings show only the class, or only the markup inside `<form>`. Keep the `using` lines and the namespace that Visual Studio writes.

### Server controls and HTML controls
| Point | Plain HTML element | HTML server control | Web server control |
|---|---|---|---|
| Example | `<input type="text" name="q">` | `<input type="text" id="q" runat="server">` | `<asp:TextBox ID="q" runat="server" />` |
| Can C# use it? | Not by name; only `Request.Form["q"]` | Yes: `q.Value` | Yes: `q.Text` |
| Class | None | `HtmlInputText` | `TextBox` |
| Server events | No | Few, such as `ServerClick` | Many: `Click`, `TextChanged` |
| Keeps its value after a postback | No | Yes, except a password | Yes, except a password |
| Use for | Fixed content | Old HTML that now needs some C# | Most input and data |

::: definition
A **server control** is a page element with `runat="server"`. ASP.NET makes an object for it on the server, and the object writes ordinary HTML for the browser.
:::

For example, `<asp:Button>` becomes `<input type="submit" …>`.

### Postback and ViewState
When the user clicks **Greet**, the browser sends the form by POST to the *same* page:

```text
POST /Greet.aspx HTTP/1.1
Content-Type: application/x-www-form-urlencoded

__VIEWSTATE=...&txtName=Asha&btnGreet=Greet
```

::: definition
A **postback** is a request in which a page sends its form back to itself. The property **`IsPostBack`** is `false` on the first request of a page and `true` on a postback.

**ViewState** is a store for values of one page. ASP.NET writes it into a hidden field named `__VIEWSTATE`; the browser returns it with the next postback.
:::

A button causes a postback by itself; a drop-down list or a text box only with `AutoPostBack="true"`.

For each request ASP.NET creates a *new* object of the page class and discards it after the response. An ordinary field such as `private int clicks;` therefore starts at 0 every time. ViewState carries the value across. The text of `lblMessage` is kept in the same way. The text of a `TextBox` is different: it comes back because the browser posts it. A password box is an exception: for safety ASP.NET sends it back empty, so the user must type the password again.

ViewState is encoded, not encrypted. Anybody can decode it, so do not put secrets in it. ASP.NET does add a check code that detects changes. A large ViewState also makes every page slower, since it travels both ways. Set `EnableViewState="false"` on controls that do not need it.

### The page life cycle
A page object lives for less than a second, but it passes through fixed steps. Figure 7.3 and the table give the order.

```mermaid
%% caption: Figure 7.3 — Page life cycle
flowchart TB
  A["PreInit"] --> B["Init"]
  B --> C{"Postback?"}
  C -- Yes --> D["Restore ViewState<br/>and posted values"]
  C -- No --> E["Load"]
  D --> E
  E --> F{"Postback?"}
  F -- Yes --> G["Changed events,<br/>validation, Click"]
  F -- No --> H["PreRender"]
  G --> H
  H --> I["Save ViewState"]
  I --> J["Render HTML"]
  J --> K["Unload"]
```

| Step | What happens | Your work here |
|---|---|---|
| `PreInit` | The page knows `IsPostBack` | Choose a theme (a set of styles) in code; rare |
| `Init` | Controls exist with the values from the markup | Rare |
| Restore | ViewState, then posted values, go into the controls | None: automatic |
| `Load` | The page and controls are ready | Open data on the first visit |
| Control events | `TextChanged` and similar first, then validation, then `Click` | React to the user |
| `PreRender` | Last chance to change controls | Final totals and messages |
| Save ViewState | Values are packed into the hidden field | None: automatic |
| Render | Each control writes its HTML | None |
| `Unload` | The HTML is complete | Close resources; the page can no longer change |

::: {.example title="Watching the life cycle"}
Add a Web Form `LifeCycle` with this markup inside the form:

```html
<%-- Listing 7.3 - LifeCycle.aspx (inside the form) --%>
<asp:TextBox ID="txtName" runat="server" OnTextChanged="txtName_TextChanged" />
<asp:Button ID="btnSend" runat="server" Text="Send" OnClick="btnSend_Click" />
<p><asp:Label ID="lblLog" runat="server" EnableViewState="false" /></p>
```

```csharp
// Listing 7.4 - LifeCycle.aspx.cs
public partial class LifeCycle : System.Web.UI.Page
{
    private string log = "";
    private void Note(string step) { log += step + "; "; }

    protected void Page_PreInit(object sender, EventArgs e) { Note("PreInit"); }
    protected void Page_Init(object sender, EventArgs e) { Note("Init"); }
    protected void Page_Load(object sender, EventArgs e) { Note("Load " + IsPostBack); }
    protected void txtName_TextChanged(object sender, EventArgs e) { Note("TextChanged"); }
    protected void btnSend_Click(object sender, EventArgs e) { Note("Click"); }

    protected void Page_PreRender(object sender, EventArgs e)
    {
        Note("PreRender");
        lblLog.Text = log;
    }
}
```

Expected text: first visit, then after typing a name and clicking, then after clicking again without a change.

```text
PreInit; Init; Load False; PreRender;
PreInit; Init; Load True; TextChanged; Click; PreRender;
PreInit; Init; Load True; Click; PreRender;
```

1. Line 1: a first visit has no control events.
2. Line 2: typing alone sends nothing. The server learns of the change only when the button posts the form, so `TextChanged` comes just before `Click`.
3. Line 3: the posted text equals the text in ViewState, so there is no `TextChanged`.
:::

::: {.interactive file="postback-viewstate.html"}
Remove `if (!IsPostBack)` from `Page_Load`. Type `Asha` and click **Greet**, then do it once more. Predict the greeting and the number of clicks. Then follow the page object through both requests.
:::

::: {.example title="Same thing in VB.NET"}
The code-behind of Listing 7.2. The words `Handles btnGreet.Click` connect the event, so leave `OnClick` out of the markup; with both, the handler runs twice.

```vb
' Listing 7.5 - Greet.aspx.vb
Public Class Greet
    Inherits System.Web.UI.Page

    Protected Sub Page_Load(sender As Object, e As EventArgs) Handles Me.Load
        If Not IsPostBack Then
            txtName.Text = "Guest"
            ViewState("Clicks") = 0
        End If
    End Sub

    Protected Sub btnGreet_Click(sender As Object, e As EventArgs) Handles btnGreet.Click
        Dim clicks As Integer = CInt(ViewState("Clicks")) + 1
        ViewState("Clicks") = clicks
        lblMessage.Text = "Hello, " & Server.HtmlEncode(txtName.Text) & "!"
        lblCount.Text = "Clicks: " & clicks
    End Sub
End Class
```
:::

::: misconception
**"`Page_Load` runs once, when the page opens, like `Form_Load`."** The names look the same. But `Page_Load` runs on *every* request, and it runs *before* `Click`. Without `if (!IsPostBack)`, Listing 7.2 would write "Guest" over the name "Asha" before the click handler reads it.
:::

::: keyidea
Each request builds a new page object, runs its events in a fixed order, sends HTML and forgets everything; only what you store survives.
:::

::: try
A page has a label `lblTotal`, a button `btnAdd` (`Text="Add 500"`) and this code. (a) What does the label show after three clicks? (b) Correct the code. Start by asking: how many page objects were made, and what was `total` in each one?

```csharp
// Question 7.1 - contains a mistake
private int total = 1000;
protected void btnAdd_Click(object sender, EventArgs e)
{
    total += 500;
    lblTotal.Text = total.ToString();
}
```
:::

::: check
1. A search form uses POST. A student wants to send the result page for "semester 8" to a friend as a link. Why does this fail, and what should change?
2. Put in order for a postback: `Click`, `Init`, restoring posted values, `PreRender`, `Load`.
3. `about.html` has no C# code. Explain why the server can send it faster than `Students.aspx`.
:::

## 7.2 Implementing session and cookies
You log in to a shopping site, open five pages, and the site still knows your name and your cart. But HTTP is stateless: the server forgets you after each response. So where is your name kept?

::: definition
**State** is the data that a web application must remember between requests. **State management** is the set of techniques for keeping it, either in the browser (client side) or on the server (server side).
:::

| Technique | Stored where | Who sees it | How long it lives | Use it for |
|---|---|---|---|---|
| ViewState | Hidden field in the page | One page, one user | Until the user leaves the page | Values of one page, such as a counter |
| Hidden field (`<asp:HiddenField>`) | In the page | One page; the user can change it | Until the user leaves the page | One small value that JavaScript also needs |
| Query string | In the address | Anybody with the link; the user can change it | As long as the link | A page number or record number |
| Cookie | In the browser | One browser, all pages | Until the browser closes, or a date you set | Language, "remember me" |
| Session | On the server | One visitor, all pages | Until 20 minutes without a request (default) | Login name, cart |
| Application | Memory of the server | All users | Until the application restarts | Small shared counters |
| Cache | Memory of the server | All users | Until it expires or memory is short | Copies of slow data, such as a list of departments |

The first four are client-side. They cost the server no memory, but the user can read them, and all except ViewState can be changed freely. The last three are server-side.

### Query string
`<a href="Details.aspx?id=3">` sends one value to another page. The receiving page must expect anything, because a user can edit the address:

```csharp
// Listing 7.6 - Details.aspx.cs
public partial class Details : System.Web.UI.Page
{
    protected void Page_Load(object sender, EventArgs e)
    {
        int id;
        if (!int.TryParse(Request.QueryString["id"], out id))   // null or not a number
        {
            lblInfo.Text = "Wrong address.";
            return;
        }
        lblInfo.Text = "Student number " + id;
    }
}
```

### Cookies
::: definition
A **cookie** is a small piece of text that a server asks the browser to keep. The browser sends it back with every later request to the same site. A **session cookie** has no expiry date and disappears when the browser closes; a **persistent cookie** has an expiry date and stays on the disk until then.
:::

The server sends a cookie in a response header. The browser returns only the name and the value:

```text
Response:  Set-Cookie: Language=ne; expires=Thu, 14-Jan-2027 06:15:00 GMT; path=/; secure; HttpOnly
Request:   Cookie: Language=ne
```

The page below creates, reads and deletes a cookie. Its form has a drop-down list `ddlLanguage` (values `en` and `ne`), a label `lblLanguage`, and the buttons `btnSave` and `btnForget`.

```csharp
// Listing 7.7 - Prefs.aspx.cs
public partial class Prefs : System.Web.UI.Page
{
    protected void Page_Load(object sender, EventArgs e)
    {
        HttpCookie cookie = Request.Cookies["Language"];        // READ: null if not there
        lblLanguage.Text = cookie == null
            ? "No language chosen."
            : "Language: " + Server.HtmlEncode(cookie.Value);
    }

    protected void btnSave_Click(object sender, EventArgs e)
    {
        HttpCookie cookie = new HttpCookie("Language", ddlLanguage.SelectedValue);   // CREATE
        cookie.Expires = DateTime.Now.AddDays(30);              // without this line: session cookie
        cookie.HttpOnly = true;                                 // JavaScript cannot read it
        cookie.Secure = true;                                   // sent over HTTPS only
        Response.Cookies.Add(cookie);
        Response.Redirect("Prefs.aspx");
    }

    protected void btnForget_Click(object sender, EventArgs e)
    {
        HttpCookie cookie = new HttpCookie("Language", "");     // DELETE: same name,
        cookie.Expires = DateTime.Now.AddDays(-1);              // a date in the past
        Response.Cookies.Add(cookie);
        Response.Redirect("Prefs.aspx");
    }
}
```

1. **Read** from `Request`, **write** to `Response`. Always test for `null`: a new visitor has no cookie, and some users delete or block cookies.
2. The server cannot reach into the browser to delete a file. It sends the same cookie with a past date, and the browser removes it. `Request.Cookies.Remove("Language")` would change only the server's copy.
3. `HttpOnly` protects the cookie from scripts, and `Secure` from being read on an open Wi-Fi network.
4. `Response.Redirect` sends status 302. The browser then requests `Prefs.aspx` with the new cookie, so the label is correct.

Browsers accept about 4 KB per cookie and limit the number for each site. A user can open and edit cookies, so never keep a password, a price or `IsAdmin=true` in one.

### Session
::: definition
A **session** is the period in which one visitor uses the application. The object **`Session`** stores values for that visitor on the server, by name. The **session ID** is a long random text that tells the server which session belongs to a request. It travels in a cookie named **`ASP.NET_SessionId`**.
:::

Figure 7.4 shows that only the ID travels; the data stays on the server.

```mermaid
%% caption: Figure 7.4 — A session needs a cookie
sequenceDiagram
  participant B as Browser
  participant S as Server
  B->>S: POST Login.aspx
  Note over S: Session ID k3x9:<br/>UserName = asha
  S-->>B: Set-Cookie: ASP.NET_SessionId=k3x9
  B->>S: GET Students.aspx, Cookie k3x9
  Note over S: Finds session k3x9
  S-->>B: Page for asha
```

| Task | Code |
|---|---|
| Store | `Session["UserName"] = "asha";` |
| Read | `string user = Session["UserName"] as string;` then test for `null` |
| Change the time limit (minutes) | `Session.Timeout = 30;` or `timeout="30"` in Web.config |
| Remove one value | `Session.Remove("UserName");` |
| Remove all values, keep the session | `Session.Clear();` |
| End the session | `Session.Abandon();` |

The operator `as` gives `null` if the value is missing or has another type; a cast such as `(int)Session["Count"]` throws an exception if the value is missing. The **timeout** counts from the *last* request, not from the login.

**Clear or Abandon?** `Clear()` empties the store at once, but the session goes on. `Abandon()` destroys the whole session when the current request ends, and the next request starts a new, empty one. Use `Abandon()` for logout. It does not delete the ID cookie, so the new session gets the same ID again, unless you also expire that cookie, as Listing 7.24 does.

::: {.example title="A course basket in Session"}
Students choose elective courses and may visit other pages in between. The form has a list `ddlCourse`, buttons `btnAdd` and `btnEmpty`, and a label `lblChosen`.

```csharp
// Listing 7.8 - Courses.aspx.cs
public partial class Courses : System.Web.UI.Page
{
    protected void btnAdd_Click(object sender, EventArgs e)
    {
        List<string> chosen = Session["Courses"] as List<string>;
        if (chosen == null)                         // first course, or session timed out
        {
            chosen = new List<string>();
            Session["Courses"] = chosen;
        }
        if (!chosen.Contains(ddlCourse.SelectedValue)) chosen.Add(ddlCourse.SelectedValue);
    }

    protected void btnEmpty_Click(object sender, EventArgs e)
    {
        Session.Remove("Courses");
    }

    protected void Page_PreRender(object sender, EventArgs e)
    {
        List<string> chosen = Session["Courses"] as List<string>;
        lblChosen.Text = chosen == null ? "Nothing chosen." : string.Join(", ", chosen);
    }
}
```

| Action | Label shows |
|---|---|
| First visit | `Nothing chosen.` |
| Add AI | `AI` |
| Add Networks, then AI again | `AI, Networks` |
| Click Empty | `Nothing chosen.` |

1. The label is set in `PreRender`, after the click handler, so it shows the new list. In `Page_Load` it would be one click behind.
2. A second student gets a separate list, because the browser has a different session ID.
:::

**A timeout, step by step.** The limit is 20 minutes. Asha logs in at 10:00, opens a page at 10:15 and another at 10:33. Each request restarts the clock, so the session ends at 10:53, not at 10:20. If she clicks at 10:55, `Session["UserName"]` is `null`, and the page must send her to the login page.

::: {.interactive file="session-cookies.html"}
Log in, wait 15 minutes, open Students.aspx, wait 15 minutes and open it again. Predict: is Asha still logged in, 30 minutes after the login? Then wait 20 minutes and open the page once more.
:::

### Where the session data is kept
The `mode` in Web.config decides:

```xml
<!-- Listing 7.9 - inside <system.web> of Web.config -->
<sessionState mode="InProc" timeout="20" />
```

| Mode | Data is kept in | Lost when the application restarts? | Speed | Objects must be serializable? |
|---|---|---|---|---|
| `InProc` (default) | Memory of the web application | Yes | Fastest | No |
| `StateServer` | A separate Windows service, ASP.NET State Service | No | Slower | Yes |
| `SQLServer` | A SQL Server database | No, and it can survive a restart of the server | Slowest | Yes |

*Serializable* means that the object can be turned into bytes and back. For your own class, write `[Serializable]` above it. Choose `StateServer` or `SQLServer` when several servers share the work, because the next request may reach a different server.

### Application and Cache
Both are shared by *all* users. Right-click the project and choose **Add > New Item > Global Application Class** to get the file `Global.asax`, whose methods run when the application or a session starts:

```csharp
// Listing 7.10 - Global.asax.cs
public class Global : HttpApplication
{
    protected void Application_Start(object sender, EventArgs e)
    {
        Application["Visits"] = 0;
    }

    protected void Session_Start(object sender, EventArgs e)
    {
        Application.Lock();                         // two users may arrive together
        Application["Visits"] = (int)Application["Visits"] + 1;
        Application.UnLock();
    }
}
```

The cache may drop an item at any time, so test for `null` and load the data again:

```csharp
// Listing 7.11 - in a page class; add using System.Data; and using System.Web.Caching;
private DataTable Departments()
{
    DataTable table = Cache["Departments"] as DataTable;
    if (table == null)
    {
        table = StudentStore.Departments();         // slow: goes to the database
        Cache.Insert("Departments", table, null,
            DateTime.UtcNow.AddMinutes(10), Cache.NoSlidingExpiration);
    }
    return table;
}
```

::: misconception
**"Session data is in a cookie, so it is stored in the browser."** They work together, so they are easily mixed up. The cookie holds only the session ID. The values stay on the server, and the user cannot read or edit them there.
:::

::: keyidea
A cookie keeps small text in the browser; Session keeps objects on the server and finds them with an ID that a cookie carries.
:::

::: try
Change Listing 7.7 so that it remembers the last semester the student searched for. In `btnSearch_Click`, store `txtSemester.Text` in a cookie `LastSemester` for 7 days. On the first visit of the page, put the value back into the text box, but only if it is a number from 1 to 8. The first line is `HttpCookie cookie = new HttpCookie("LastSemester", txtSemester.Text);`.
:::

::: check
1. Which technique would you choose for (a) the theme colour a user wants to see again next month, (b) the name of the logged-in user, (c) the number of the record to open in `Details.aspx`? Give a reason for each.
2. After each new version is published, all users must log in again. The mode is `InProc`. Explain why, and give a solution.
3. A student sets `cookie.Expires = DateTime.Now.AddDays(-1)` on a cookie and writes `Response.Cookies.Add(cookie)`. What happens in the browser?
:::

## 7.3 Client and server side validation
A registration form asks for the semester. One student leaves it empty, one types 80, and one sends the form from a program that has never opened your page. You want to help the first two at once, and stop all three. One check is not enough.

::: definition
**Client-side validation** checks the input in the browser, with JavaScript, before the form is sent. **Server-side validation** checks it again in your code on the web server, after it has arrived.
:::

| Point | Client side | Server side |
|---|---|---|
| Runs in | The browser | The web server |
| Language | JavaScript | C# or VB.NET |
| Speed for the user | Immediate, no request | One trip to the server |
| Can the user avoid it? | Yes: turn off JavaScript, edit the page, or send a request with another program | No |
| Can it use the database? | Not directly | Yes, for example "is this name taken?" |
| Purpose | Comfort, less traffic | Correct data and security |

So client-side validation is optional, but server-side validation is essential. ASP.NET gives you both from one control. Figure 7.5 shows the path.

```mermaid
%% caption: Figure 7.5 — One form, two checks
flowchart TB
  U["User clicks Register"] --> C{"JavaScript check OK?"}
  C -- No --> M["Messages at once,<br/>nothing is sent"]
  C -- Yes --> P["POST to the server"]
  X["No JavaScript, or<br/>another program"] --> P
  P --> S{"Page.IsValid?"}
  S -- No --> R["Same page<br/>with messages"]
  S -- Yes --> D["Save in the database"]
```

### The validator controls
::: definition
A **validator control** is a server control that checks one input control and shows a message if the value is wrong. It checks in the browser and again on the server. **`Page.IsValid`** is `true` if every validator that ran on the server was satisfied.
:::

| Control | Checks that | Main properties | Empty input |
|---|---|---|---|
| `RequiredFieldValidator` | Something was entered | `InitialValue` (a value that counts as empty, e.g. `0` for "Select…") | **Fails** |
| `CompareValidator` | The value equals, or is less or greater than, another control or a fixed value, or has a data type | `ControlToCompare` or `ValueToCompare`, `Operator`, `Type` | Passes |
| `RangeValidator` | The value lies between two limits | `MinimumValue`, `MaximumValue`, `Type` | Passes |
| `RegularExpressionValidator` | The whole value fits a pattern | `ValidationExpression` | Passes |
| `CustomValidator` | Your own rule is true | `OnServerValidate`, `ClientValidationFunction` | Passes without asking your rule, unless `ValidateEmptyText="true"` |
| `ValidationSummary` | (checks nothing) Lists all messages in one place | `HeaderText`, `ShowMessageBox` | — |

All five checking controls share these properties:

- **`ControlToValidate`**: the ID of the input control.
- **`ErrorMessage`**: the text for the summary. **`Text`**: the text shown at the validator itself; if `Text` is empty, `ErrorMessage` appears there too.
- **`Display`**: `Static` keeps space for the message, `Dynamic` takes space only when needed, `None` shows it only in the summary.

Look at the last column again. A `RangeValidator` from 1 to 8 accepts an *empty* box. This lets you build optional fields. For a compulsory field, use two validators.

### A registration form
The page checks a user name, an optional e-mail, a semester and a password. The password needs at least 10 characters and must not contain the user name. No ready validator knows that rule, so a `CustomValidator` does it.

```html
<%-- Listing 7.12 - Register.aspx (inside the form) --%>
<asp:ValidationSummary ID="vsAll" runat="server" HeaderText="Please correct:" />

<p>User name: <asp:TextBox ID="txtUser" runat="server" MaxLength="20" />
<asp:RequiredFieldValidator ID="rfvUser" runat="server" ControlToValidate="txtUser"
    ErrorMessage="User name is required." Text="*" Display="Dynamic" />
<asp:RegularExpressionValidator ID="revUser" runat="server" ControlToValidate="txtUser"
    ValidationExpression="[A-Za-z0-9]{4,20}"
    ErrorMessage="User name: 4 to 20 letters or digits." Text="*" Display="Dynamic" /></p>

<p>E-mail (optional): <asp:TextBox ID="txtEmail" runat="server" MaxLength="100" />
<asp:RegularExpressionValidator ID="revEmail" runat="server" ControlToValidate="txtEmail"
    ValidationExpression="(?=.{0,100}$)[^@\s]+@[^@\s]+\.[^@\s]+"
    ErrorMessage="E-mail is not complete." Text="*" Display="Dynamic" /></p>

<p>Semester: <asp:TextBox ID="txtSemester" runat="server" MaxLength="2" />
<asp:RequiredFieldValidator ID="rfvSemester" runat="server" ControlToValidate="txtSemester"
    ErrorMessage="Semester is required." Text="*" Display="Dynamic" />
<asp:RangeValidator ID="rvSemester" runat="server" ControlToValidate="txtSemester"
    Type="Integer" MinimumValue="1" MaximumValue="8"
    ErrorMessage="Semester must be 1 to 8." Text="*" Display="Dynamic" /></p>

<p>Password: <asp:TextBox ID="txtPassword" runat="server" TextMode="Password" MaxLength="100" />
<asp:RequiredFieldValidator ID="rfvPassword" runat="server" ControlToValidate="txtPassword"
    ErrorMessage="Password is required." Text="*" Display="Dynamic" />
<asp:CustomValidator ID="cvPassword" runat="server" ControlToValidate="txtPassword"
    ClientValidationFunction="checkPassword" OnServerValidate="cvPassword_ServerValidate"
    ErrorMessage="Password: 10 or more characters, without the user name."
    Text="*" Display="Dynamic" /></p>

<p>Repeat password: <asp:TextBox ID="txtRepeat" runat="server" TextMode="Password" MaxLength="100" />
<asp:RequiredFieldValidator ID="rfvRepeat" runat="server" ControlToValidate="txtRepeat"
    ErrorMessage="Repeat the password." Text="*" Display="Dynamic" />
<asp:CompareValidator ID="cmpRepeat" runat="server" ControlToValidate="txtRepeat"
    ControlToCompare="txtPassword" Operator="Equal" Type="String"
    ErrorMessage="The passwords are different." Text="*" Display="Dynamic" /></p>

<p><asp:Button ID="btnRegister" runat="server" Text="Register" OnClick="btnRegister_Click" />
<asp:Button ID="btnCancel" runat="server" Text="Cancel" CausesValidation="false"
    OnClick="btnCancel_Click" /></p>
<p><asp:Label ID="lblError" runat="server" EnableViewState="false" /></p>

<script>
    function checkPassword(source, args) {
        var user = document.getElementById('<%= txtUser.ClientID %>').value.toLowerCase();
        args.IsValid = args.Value.length >= 10 &&
            (user === '' || args.Value.toLowerCase().indexOf(user) < 0);
    }
</script>
```

In the first pattern, `[A-Za-z0-9]` means one letter or digit and `{4,20}` means 4 to 20 of them. In the second, `[^@\s]+` means one or more characters that are not `@` or a space, and `\.` is a real dot. `<%= … %>` writes a C# value into the page; `ClientID` is the `id` that the control has in the final HTML.

`MaxLength` is also only a browser check. So the e-mail pattern begins with `(?=.{0,100}$)`, which allows at most 100 characters on the server too.

The same rule on the server is a plain method, which is easy to test:

```csharp
// Listing 7.13 - AccountRules.cs (class file)
public static class AccountRules
{
    public static bool PasswordOk(string user, string password)
    {
        return password.Length >= 10 &&
            (user == "" || password.IndexOf(user, StringComparison.OrdinalIgnoreCase) < 0);
    }
}
```

| Call | Result |
|---|---|
| `AccountRules.PasswordOk("asha", "monsoon-tea-7")` | `True` |
| `AccountRules.PasswordOk("asha", "short7")` | `False` |
| `AccountRules.PasswordOk("asha", "Asha-likes-tea")` | `False` |

The JavaScript function and the C# method gave the same three results when they were run.

```csharp
// Listing 7.14 - Register.aspx.cs
public partial class Register : System.Web.UI.Page
{
    protected void cvPassword_ServerValidate(object source, ServerValidateEventArgs args)
    {
        args.IsValid = AccountRules.PasswordOk(txtUser.Text, args.Value);
    }

    protected void btnRegister_Click(object sender, EventArgs e)
    {
        if (!Page.IsValid) return;                  // the essential line
        bool added = UserStore.Add(txtUser.Text, txtEmail.Text,
            int.Parse(txtSemester.Text), txtPassword.Text);
        if (added) Response.Redirect("Login.aspx");
        lblError.Text = "This user name is taken.";
    }

    protected void btnCancel_Click(object sender, EventArgs e)
    {
        Response.Redirect("Login.aspx");
    }
}
```

`Response.Redirect` ends the request at once, so the last line of the click handler runs only if `added` is `false`. It does this by throwing a `ThreadAbortException`, so do not call it inside a `try` block that has `catch (Exception)`. `UserStore` follows in Section 7.4.

::: {.example title="Three users fill in the form"}
Take each value and ask each of its validators:

| User | User name | E-mail | Semester | Password | Repeat |
|---|---|---|---|---|---|
| A | (empty) | (empty) | (empty) | (empty) | (empty) |
| B | asha | asha@mail | 9 | asha2026xyz | asha2026xyz |
| C | abc | (empty) | 8 | monsoon-tea-7 | monsoon-tea |

1. **User A** sees the 4 messages of the `RequiredFieldValidator` controls: user name, semester, password and repeat. The other validators pass empty input, so there is no message about the e-mail, which is optional.
2. **User B** sees 3 messages. `asha@mail` has no dot after the `@`; 9 is above 8; the password has 11 characters but contains `asha`.
3. **User C** sees 2 messages. `abc` has only 3 characters, and the two passwords differ. The semester 8 is inside the range, because both limits are allowed.

For user B the page should look like this:

```text
+-- Register -------------------------------------------------+
|  Please correct:                                            |
|   - E-mail is not complete.                                 |
|   - Semester must be 1 to 8.                                |
|   - Password: 10 or more characters, without the user name. |
|  User name:         [ asha        ]                         |
|  E-mail (optional): [ asha@mail   ] *                       |
|  Semester:          [ 9           ] *                       |
|  Password:          [ *********** ] *                       |
|  Repeat password:   [ *********** ]                         |
|  [ Register ]  [ Cancel ]                                   |
+-------------------------------------------------------------+
```
:::

### When the server check runs
ASP.NET runs the validators after `Page_Load` and just before the `Click` event of a button whose `CausesValidation` is `true` (the default). Three rules follow:

1. If a value is wrong, **the `Click` handler still runs**. Only your line `if (!Page.IsValid) return;` stops it.
2. Reading `Page.IsValid` in `Page_Load` throws an exception, because nothing has been checked yet. You can call `Page.Validate()` first.
3. A Cancel button needs `CausesValidation="false"`, like the same property in WinForms.

To test the server check, set `EnableClientScript="false"` on the validators for a while. The messages must still appear, now after a postback.

::: {.interactive file="two-validations.html"}
Take user C, turn JavaScript off and remove the line with `Page.IsValid`. Predict what the validators find, and what is in the table `WebUser` at the end. Then put the line back and compare.
:::

### Two forms on one page
A page may have a login box and a search box. A click on **Search** should not complain about the empty password. Give each box a group name; a button checks only the validators with its own `ValidationGroup`:

```html
<%-- Listing 7.15 - two groups on one page --%>
<asp:TextBox ID="txtFind" runat="server" />
<asp:RequiredFieldValidator ID="rfvFind" runat="server" ControlToValidate="txtFind"
    ErrorMessage="Type a name." ValidationGroup="Search" />
<asp:Button ID="btnFind" runat="server" Text="Search" ValidationGroup="Search" />
```

### A common lab error: the missing jQuery mapping
You add the first validator to an Empty project, press Ctrl+F5 and get this:

```text
WebForms UnobtrusiveValidationMode requires a ScriptResourceMapping for 'jquery'.
Please add a ScriptResourceMapping named jquery(case-sensitive).
```

Projects for .NET Framework 4.5 and later use **unobtrusive validation** by default: the rules are written as `data-` attributes in the HTML, and a script that needs jQuery (a JavaScript library) reads them. The Empty template has no jQuery. There are two solutions:

1. **Simple:** use the older script, which needs no jQuery. Add this line inside `<appSettings>` in Web.config (Listing 7.17 has it). Client-side validation still works.

   ```text
   <add key="ValidationSettings:UnobtrusiveValidationMode" value="None" />
   ```

2. **With jQuery:** install the NuGet package `AspNet.ScriptManager.jQuery`, which registers the mapping named `jquery`.

### Compared with ErrorProvider
| Point | WinForms (Section 5.14) | Web Forms |
|---|---|---|
| Tool | One `ErrorProvider` and your own code | One validator control for each rule |
| When | `Validating` event, on leaving the box | In the browser on leaving the box, and on the server before `Click` |
| Final check | `ValidateChildren()` | `Page.IsValid` |
| Who can avoid it? | Nobody outside the program | Anybody, if only the client side checks |

::: misconception
**"The browser did not let me send a wrong value, so the server check is a waste."** It seems so when you test with your own browser. But an attacker does not use your page. A few lines of code can send any POST request to `Register.aspx`. Only the check on the server stands between that request and your database.
:::

::: keyidea
Validate in the browser to help the user and on the server to protect the data; always test `Page.IsValid` before you save.
:::

::: try
A form has `txtMobile` (compulsory, exactly 10 digits, starting with 9) and `txtAmount` (compulsory, a whole number greater than 0). Write the markup for the validators. The first one is `<asp:RequiredFieldValidator ID="rfvMobile" runat="server" ControlToValidate="txtMobile" ErrorMessage="Mobile is required." />`. For the amount, use a `CompareValidator` with `ValueToCompare="0"`.
:::

::: check
1. A `RangeValidator` has `MinimumValue="1"`, `MaximumValue="8"` and no `Type`. The default type is `String`. Explain why the value 10 is accepted.
2. A form has all the right validators, and wrong data still reaches the table when JavaScript is off. Which line is missing?
3. A `CustomValidator` should refuse an empty box, but its function is never called for one. Which property do you set?
:::

## 7.4 Building Web Application
Now we join the parts. The accounts office wants a site where a student registers, logs in and sees the list of students. Nobody may see the list without a login. How do the pages work together?

::: definition
**Authentication** is checking *who* the user is, usually with a name and a password. A **protected page** is a page that sends every visitor who is not logged in to the login page.
:::

Work in this order, also in your major project: pages and flow, tables, settings, data classes, pages, tests, security, deployment. Figure 7.6 shows the flow.

```mermaid
%% caption: Figure 7.6 — Pages of the college site
flowchart LR
  R["Register.aspx"] -- "account saved" --> L["Login.aspx"]
  L -- "password correct" --> S["Students.aspx"]
  S -- "no session, or Log out" --> L
```

After a wrong password the user stays on the login page.

### The table and the settings
The site uses `CollegeDb` from Unit 6 and adds one table. Run this in a query window:

```sql
-- Listing 7.16 - WebUser.sql
USE CollegeDb;
CREATE TABLE WebUser (
    UserName     NVARCHAR(20)  NOT NULL PRIMARY KEY,
    Email        NVARCHAR(100) NULL,
    Semester     INT           NOT NULL CHECK (Semester BETWEEN 1 AND 8),
    PasswordHash VARCHAR(100)  NOT NULL
);
```

**Web.config** does for a web application what App.config does for a Windows program. Keep what Visual Studio wrote and add the missing parts:

```xml
<?xml version="1.0" encoding="utf-8"?>
<!-- Listing 7.17 - Web.config -->
<configuration>
  <connectionStrings>
    <add name="CollegeDb"
         connectionString="Server=(localdb)\MSSQLLocalDB;Database=CollegeDb;Integrated Security=True"
         providerName="System.Data.SqlClient" />
  </connectionStrings>
  <appSettings>
    <add key="ValidationSettings:UnobtrusiveValidationMode" value="None" />
  </appSettings>
  <system.web>
    <compilation debug="true" targetFramework="4.8" />
    <httpRuntime targetFramework="4.8" />
    <sessionState mode="InProc" timeout="20" />
    <httpCookies httpOnlyCookies="true" requireSSL="true" />
  </system.web>
</configuration>
```

`httpCookies` turns on `HttpOnly` and `Secure` for every cookie, including the session ID cookie. Open the site with `https://`; over plain `http://` the browser may not return that cookie, and the login seems to be forgotten.

### Never store a password
If a thief copies a table with plain passwords, he can enter every account, and many people use the same password for their e-mail. So we store something from which the password cannot be read back.

::: definition
A **hash** is a fixed-length value computed from data by a one-way function: the same input gives the same hash, but the input cannot be computed from the hash. A **salt** is a random value, different for each user, that is mixed into the hash. **PBKDF2** is a password-hashing method that repeats a hash function many thousands of times to slow down guessing; in .NET it is the class **`Rfc2898DeriveBytes`**.
:::

```csharp
// Listing 7.18 - PasswordHasher.cs (class file)
using System;
using System.Security.Cryptography;

public static class PasswordHasher
{
    private const int Iterations = 600000;

    public static string Hash(string password)
    {
        byte[] salt = new byte[16];
        using (RandomNumberGenerator rng = RandomNumberGenerator.Create())
        {
            rng.GetBytes(salt);                     // a new salt for every user
        }
        return Iterations + "." + Convert.ToBase64String(salt) + "." +
            Convert.ToBase64String(Derive(password, salt, Iterations));
    }

    public static bool Verify(string password, string stored)
    {
        string[] part = stored.Split('.');          // count . salt . hash
        byte[] expected = Convert.FromBase64String(part[2]);
        byte[] actual = Derive(password, Convert.FromBase64String(part[1]), int.Parse(part[0]));
        int diff = expected.Length ^ actual.Length;
        for (int i = 0; i < expected.Length && i < actual.Length; i++)
        {
            diff |= expected[i] ^ actual[i];        // look at every byte, never stop early
        }
        return diff == 0;
    }

    private static byte[] Derive(string password, byte[] salt, int iterations)
    {
        using (var pbkdf2 = new Rfc2898DeriveBytes(password, salt, iterations, HashAlgorithmName.SHA256))
        {
            return pbkdf2.GetBytes(32);
        }
    }
}
```

A small console program tests the class:

```csharp
// Listing 7.19 - testing PasswordHasher
using System;

class Program
{
    static void Main()
    {
        string first = PasswordHasher.Hash("monsoon-tea-7");
        string second = PasswordHasher.Hash("monsoon-tea-7");
        Console.WriteLine(first.Length);
        Console.WriteLine(first == second);
        Console.WriteLine(PasswordHasher.Verify("monsoon-tea-7", first));
        Console.WriteLine(PasswordHasher.Verify("monsoon-tea-8", first));
    }
}
```

Output:

```text
76
False
True
False
```

1. The stored text has 6 characters for the count, a dot, 24 for the salt, a dot and 44 for the hash: $6 + 1 + 24 + 1 + 44 = 76$. It fits in `VARCHAR(100)`. (`Convert.ToBase64String` writes bytes as ordinary letters.)
2. The salt makes two hashes of one password different, so equal passwords cannot be seen in the table, and ready-made lists of hashes are useless.
3. `^` gives 0 only for equal bytes, and `|=` collects any difference. The loop takes the same time wherever the first difference is. This is a **constant-time comparison**: an attacker learns nothing by measuring the time.
4. The security group OWASP recommended 600,000 rounds for PBKDF2 with SHA-256 in 2023. One login may therefore take a noticeable moment, and so does each guess of a thief. The count is stored, so you can raise it later. This constructor needs .NET Framework 4.7.2 or later.

### The data classes
```csharp
// Listing 7.20 - UserStore.cs and StudentStore.cs (class files)
using System;
using System.Configuration;
using System.Data;
using System.Data.SqlClient;

public static class UserStore
{
    public static readonly string ConnStr =
        ConfigurationManager.ConnectionStrings["CollegeDb"].ConnectionString;

    public static bool Add(string user, string email, int semester, string password)
    {
        const string sql = "INSERT INTO WebUser (UserName, Email, Semester, PasswordHash) " +
                           "VALUES (@user, @email, @semester, @hash)";
        using (SqlConnection conn = new SqlConnection(ConnStr))
        using (SqlCommand cmd = new SqlCommand(sql, conn))
        {
            cmd.Parameters.Add("@user", SqlDbType.NVarChar, 20).Value = user;
            cmd.Parameters.Add("@email", SqlDbType.NVarChar, 100).Value =
                email == "" ? DBNull.Value : (object)email;
            cmd.Parameters.Add("@semester", SqlDbType.Int).Value = semester;
            cmd.Parameters.Add("@hash", SqlDbType.VarChar, 100).Value = PasswordHasher.Hash(password);
            try
            {
                conn.Open();
                return cmd.ExecuteNonQuery() == 1;
            }
            catch (SqlException ex) when (ex.Number == 2627)
            {
                return false;                       // the name exists already
            }
        }
    }

    public static bool Check(string user, string password)
    {
        const string sql = "SELECT PasswordHash FROM WebUser WHERE UserName = @user";
        using (SqlConnection conn = new SqlConnection(ConnStr))
        using (SqlCommand cmd = new SqlCommand(sql, conn))
        {
            cmd.Parameters.Add("@user", SqlDbType.NVarChar, 20).Value = user;
            conn.Open();
            string stored = cmd.ExecuteScalar() as string;      // null: no such user
            return stored != null && PasswordHasher.Verify(password, stored);
        }
    }
}

public static class StudentStore
{
    public static DataTable Find(int semester)                  // 0 means all semesters
    {
        const string sql =
            "SELECT s.StudentId, s.Name, d.DeptName, s.Semester, s.Due " +
            "FROM Student s JOIN Department d ON d.DeptId = s.DeptId " +
            "WHERE @semester = 0 OR s.Semester = @semester ORDER BY s.Name";
        using (SqlDataAdapter adapter = new SqlDataAdapter(sql, UserStore.ConnStr))
        {
            adapter.SelectCommand.Parameters.Add("@semester", SqlDbType.Int).Value = semester;
            DataTable table = new DataTable();
            adapter.Fill(table);
            return table;
        }
    }

    public static DataTable Departments()
    {
        using (SqlDataAdapter adapter = new SqlDataAdapter(
            "SELECT DeptId, DeptName FROM Department ORDER BY DeptName", UserStore.ConnStr))
        {
            DataTable table = new DataTable();
            adapter.Fill(table);
            return table;
        }
    }
}
```

### The login page
```html
<%-- Listing 7.21 - Login.aspx (inside the form) --%>
<p>User name: <asp:TextBox ID="txtUser" runat="server" MaxLength="20" />
<asp:RequiredFieldValidator ID="rfvUser" runat="server" ControlToValidate="txtUser"
    ErrorMessage="User name is required." Display="Dynamic" /></p>
<p>Password: <asp:TextBox ID="txtPassword" runat="server" TextMode="Password" MaxLength="100" />
<asp:RequiredFieldValidator ID="rfvPassword" runat="server" ControlToValidate="txtPassword"
    ErrorMessage="Password is required." Display="Dynamic" /></p>
<p><asp:Button ID="btnLogin" runat="server" Text="Log in" OnClick="btnLogin_Click" />
<asp:Label ID="lblError" runat="server" EnableViewState="false" /></p>
<p><a href="Register.aspx">New user? Register</a></p>
```

```csharp
// Listing 7.22 - Login.aspx.cs
public partial class Login : System.Web.UI.Page
{
    protected void btnLogin_Click(object sender, EventArgs e)
    {
        if (!Page.IsValid) return;
        if (UserStore.Check(txtUser.Text, txtPassword.Text))
        {
            Session["UserName"] = txtUser.Text;     // the mark "this visitor is logged in"
            Response.Redirect("Students.aspx");
        }
        lblError.Text = "Wrong user name or password.";
    }
}
```

The message does not say *which* of the two is wrong. This makes it harder to find out which names exist, but not impossible: the register page and the response time can still reveal a name. Large sites also limit the number of attempts.

### The protected page
**`GridView`** is the web control for tables, as `DataGridView` is in WinForms. You set `DataSource` and then call **`DataBind()`**, which writes the rows into the HTML. Without `DataBind()` nothing appears.

```html
<%-- Listing 7.23 - Students.aspx (inside the form) --%>
<p>Logged in as <asp:Label ID="lblUser" runat="server" />
<asp:Button ID="btnLogout" runat="server" Text="Log out" OnClick="btnLogout_Click" /></p>
<p>Semester:
<asp:DropDownList ID="ddlSemester" runat="server" AutoPostBack="true"
    OnSelectedIndexChanged="ddlSemester_SelectedIndexChanged">
    <asp:ListItem Value="0">All</asp:ListItem>
    <asp:ListItem>4</asp:ListItem>
    <asp:ListItem>6</asp:ListItem>
    <asp:ListItem>8</asp:ListItem>
</asp:DropDownList></p>
<asp:GridView ID="gvStudents" runat="server" AutoGenerateColumns="false"
    EmptyDataText="No students found.">
    <Columns>
        <asp:BoundField DataField="StudentId" HeaderText="Roll" />
        <asp:BoundField DataField="Name" HeaderText="Name" />
        <asp:BoundField DataField="DeptName" HeaderText="Department" />
        <asp:BoundField DataField="Semester" HeaderText="Semester" />
        <asp:BoundField DataField="Due" HeaderText="Due (Rs.)" DataFormatString="{0:0.00}" />
    </Columns>
</asp:GridView>
```

```csharp
// Listing 7.24 - Students.aspx.cs
public partial class Students : System.Web.UI.Page
{
    protected void Page_Load(object sender, EventArgs e)
    {
        string user = Session["UserName"] as string;
        if (user == null) Response.Redirect("Login.aspx");      // every request, first of all
        if (!IsPostBack)
        {
            lblUser.Text = Server.HtmlEncode(user);
            ShowStudents();
        }
    }

    private void ShowStudents()
    {
        gvStudents.DataSource = StudentStore.Find(int.Parse(ddlSemester.SelectedValue));
        gvStudents.DataBind();
    }

    protected void ddlSemester_SelectedIndexChanged(object sender, EventArgs e)
    {
        ShowStudents();
    }

    protected void btnLogout_Click(object sender, EventArgs e)
    {
        Session.Abandon();
        HttpCookie cookie = new HttpCookie("ASP.NET_SessionId", "");
        cookie.Expires = DateTime.Now.AddDays(-1);              // the next visitor gets a new ID
        Response.Cookies.Add(cookie);
        Response.Redirect("Login.aspx");
    }
}
```

The expected results in this section, also in the exercises, need the *original* rows of Unit 6. The program of Listing 6.10 changed them: it added Gita and lowered Sita's due. So first recreate the database: close programs that use it, run `USE master; DROP DATABASE CollegeDb;`, and then run Listings 6.1 and 7.16 again. This also deletes the accounts, so register again.

Expected page with the four students, for **All**:

```text
Logged in as asha                      [ Log out ]
Semester: [ All v ]
| Roll | Name   | Department | Semester | Due (Rs.) |
| 3    | Asha   | BBA        | 8        | 5000.00   |
| 4    | Bikash | BCA        | 4        | 7500.00   |
| 2    | Ram    | BCA        | 6        | 0.00      |
| 1    | Sita   | BCA        | 8        | 12000.00  |
```

If the user chooses 8, only Asha and Sita remain.

::: {.example title="Testing the whole application"}
Set `Students.aspx` as the start page (right-click it, **Set As Start Page**) and press Ctrl+F5.

| Step | Action | Expected result |
|---|---|---|
| 1 | Open `Students.aspx` without a login | Login page |
| 2 | Register `asha`, semester 8, password `monsoon-tea-7` | Login page; one new row in `WebUser` |
| 3 | Register `asha` again | "This user name is taken." |
| 4 | Log in with the password `monsoon` | "Wrong user name or password." |
| 5 | Log in with the correct password | Four students |
| 6 | Choose semester 8 | Two students |
| 7 | Log out, then type the address of `Students.aspx` | Login page |
:::

**A weakness of this login.** The session ID in Listing 7.22 stays the same before and after the login. This allows **session fixation**: an attacker plants a session ID that he knows in the victim's browser and waits. After the victim logs in, the attacker uses the same ID and is logged in too.

A real site does not use `Session` as the proof of login. It uses a tested part, such as ASP.NET **Forms Authentication** or **ASP.NET Identity**. After a correct password these send a *separate*, protected authentication cookie, which the attacker does not have, and protected pages check that cookie. They do not change `ASP.NET_SessionId`. If the site also keeps private data in `Session`, it must itself end the old session at login and start one with a new ID.

### Security basics
::: definition
**Cross-site scripting (XSS)** is an attack in which text from one user is written into a page as HTML, so that a script in it runs in the browser of another user. **Output encoding** prevents it: special characters are replaced by codes that the browser shows as text.
:::

A `Label` does *not* encode its `Text`. So `lblMessage.Text = txtName.Text;` is a fault. This console program shows what `HtmlEncode` does; in a page you write `Server.HtmlEncode`, or `<%: value %>` in the markup.

```csharp
// Listing 7.25 - output encoding
using System;
using System.Web;                                   // reference System.Web

class Program
{
    static void Main()
    {
        string name = "<script>alert('Hi')</script>";
        Console.WriteLine("Hello, " + name);
        Console.WriteLine("Hello, " + HttpUtility.HtmlEncode(name));
    }
}
```

Output:

```text
Hello, <script>alert('Hi')</script>
Hello, &lt;script&gt;alert(&#39;Hi&#39;)&lt;/script&gt;
```

The browser would *run* the first line and only *show* the second. A `BoundField` encodes its values by default. ASP.NET also refuses many requests that contain tags ("A potentially dangerous Request.Form value was detected"), but this is an extra net, not a replacement for encoding.

| Danger | Protection |
|---|---|
| XSS | Encode every value from users when you write it into a page |
| SQL injection | Parameters (Section 6.3) |
| Stolen password table | Salted PBKDF2 hashes, never plain text |
| Stolen session ID cookie | HTTPS, `HttpOnly`, `Secure`, `Abandon()` at logout |
| Session fixation | A separate authentication cookie; a new session ID at login |
| Input that avoids the browser check | `Page.IsValid` on the server |
| Error pages that show code | `debug="false"` and `<customErrors mode="On" />` on the real server |

### Deployment
::: definition
**Deployment** is putting the finished application on the server where real users reach it.
:::

1. In Web.config set `debug="false"` and the connection string of the real SQL Server. LocalDB is meant for development only.
2. Right-click the project, choose **Publish > Folder**, and publish. The folder gets the `.aspx` files, Web.config and a `bin` folder with the compiled DLL, but no `.cs` files.
3. On the server turn on IIS and ASP.NET 4.8 in the Windows features. In **IIS Manager** choose **Add Website** and give the folder, a name and an HTTPS certificate. Add `Students.aspx` under **Default Document**, so that the bare address of the site works.
4. An **application pool** is a group of one or more sites that run in their own worker process. Its account needs permission to use the database.

### What comes after Web Forms
Web Forms exists only in the .NET Framework. In modern .NET its place is taken by **ASP.NET Core**, which runs on Windows, Linux and macOS and has no `.aspx` pages or ViewState. HTTP, cookies, sessions, two-sided validation and safe SQL stay the same there.

::: misconception
**"I hid the link to `Students.aspx`, so only logged-in users can open it."** But anybody can type the address. Each protected page must check the session itself, on every request, before it shows anything.
:::

::: keyidea
Build a site from small pages over separate data classes, and on every request check the session, check the input, use parameters and encode the output.
:::

::: try
Add a page `TopDue.aspx` for logged-in users. The user types a minimum amount in `txtMin` and clicks `btnShow`; `gvDue` shows the name and due of the students who owe at least that much, highest first. Write the method `DueFrom(decimal min)` for `StudentStore` and the code-behind. The SQL is `SELECT Name, Due FROM Student WHERE Due >= @min ORDER BY Due DESC`. Also write the markup, with validators for `txtMin`. Which students appear for 7000? (Use the original rows, as explained before the expected page.)
:::

::: check
1. Two users choose the same password. Why are their values in `PasswordHash` different, and how can `Verify` still work?
2. `gvStudents.DataSource = table;` is correct, but the page shows no table. What is missing?
3. A student puts the session check inside `if (!IsPostBack)`. Asha's session times out while her page is open, and she then chooses another semester. What goes wrong?
:::

## Connections
This unit brings the course together. The code-behind class is a `partial` class that inherits from `Page`, as a form inherits from `Form` (Units 4 and 5). Events and validation return from Unit 5, but with a network in the middle. The data classes are the ADO.NET of Unit 6, and `try … catch … when` comes from Unit 2. Because the rules and the data access are outside the pages, a console or Windows program could use the same classes.

## Summary
- A browser sends an HTTP request and the web server sends a response. HTTP is stateless. GET puts data in the address; POST puts it in the body.
- A Web Form is an `.aspx` file with markup and a code-behind class. Server controls are objects on the server and HTML in the browser.
- Page order: PreInit, Init, restore values (postback), Load, control events (postback), PreRender, save ViewState, Render, Unload. Use `IsPostBack` to do first-visit work once.
- ViewState keeps values of one page; a cookie keeps small text in the browser; Session keeps objects for one visitor on the server; Application and Cache are shared by all.
- Delete a cookie by sending it again with a past date. Test every cookie and session value for `null`.
- Client-side validation helps the user; server-side validation protects the data. Check `Page.IsValid` before saving.
- Validators other than `RequiredFieldValidator` accept empty input (a `CustomValidator` can be told not to).
- Store salted PBKDF2 hashes, use SQL parameters, encode output, and check the session on every protected page.

## Key terms
| Term | Meaning |
|---|---|
| Client-server | Model in which a client asks and a server answers |
| Web server | Program that receives requests and sends pages; IIS on Windows |
| HTTP | Stateless protocol of requests and responses between browser and server |
| Static / dynamic page | File sent unchanged / page produced by a program for each request |
| Web Form | Page made of an `.aspx` file and a code-behind class |
| Server control | Element with `runat="server"` that is an object on the server |
| Postback | Request in which a page sends its form back to itself |
| ViewState | Values of one page, kept in the hidden field `__VIEWSTATE` |
| State management | Techniques for keeping data between requests |
| Cookie | Small text kept by the browser and sent with each request |
| Session | Server-side store for one visitor, found by a session ID |
| Client-side validation | Check in the browser before the form is sent |
| Server-side validation | Check in code on the web server; cannot be avoided |
| Validator control | Control that checks one input in the browser and on the server |
| Authentication | Checking who the user is |
| Hash and salt | One-way value of a password, with a random value mixed in |
| XSS | Attack in which a user's text runs as a script in another browser |
| Deployment | Putting the application on the real server |

## Practice questions

### Short answer
**Q1.** Differentiate between a static and a dynamic web page. *[2 marks · Understand]*

**Q2.** What is a postback? What is the use of the `IsPostBack` property? *[2 marks · Understand]*

**Q3.** What is ViewState? Where is it stored? *[2 marks · Remember]*

**Q4.** Name any four ASP.NET validation controls and write what each one checks. *[2 marks · Remember]*

**Q5.** Write C# code that creates a cookie `Theme` with the value `dark` that lasts 7 days and cannot be read by JavaScript. *[2 marks · Apply]*

**Q6.** The session timeout is 15 minutes. A user sends requests at 9:00, 9:10 and 9:22. When does the session end? Is the user still logged in at 9:35? *[2 marks · Apply]*

### Medium answer
**Q7.** Explain the life cycle of an ASP.NET page with a diagram. *[5 marks · Understand]*

**Q8.** Differentiate between cookies and session. Which would you use for a shopping cart, and which for the language of the site? *[5 marks · Evaluate]*

**Q9.** Compare input validation in a Windows Forms program with validation in an ASP.NET Web Form. Why is server-side validation necessary on the web? *[5 marks · Analyse]* *(links Unit 5)*

**Q10.** The page below has a text box `txtName`, a button and a label. Find four faults and write a correct version. *[5 marks · Analyse]* *(links Unit 6)*

```csharp
// Question 10 - contains mistakes
protected void Page_Load(object sender, EventArgs e)
{
    txtName.Text = "Type a name";
}

protected void btnFind_Click(object sender, EventArgs e)
{
    SqlConnection conn = new SqlConnection(UserStore.ConnStr);
    conn.Open();
    SqlCommand cmd = new SqlCommand(
        "SELECT Due FROM Student WHERE Name = '" + txtName.Text + "'", conn);
    object due = cmd.ExecuteScalar();
    lblResult.Text = txtName.Text + " owes " + due;
}
```

### Long answer
**Q11.** What is state management? Why is it needed in a web application? Explain the client-side and server-side techniques of ASP.NET with code examples. *[10 marks · Understand]*

**Q12.** Explain the ASP.NET validation controls. Design a form for an event registration with name, age (16 to 60), mobile number and a password typed twice, and write the markup and the code of the Submit button. *[10 marks · Apply]*

**Q13.** *Case study.* A campus in Butwal has a results website. (a) `Result.aspx?roll=15` shows the marks of student 15, and students find that they can change the number to see the marks of others. (b) The table `Login` holds user names and plain passwords. (c) The login SQL is built by joining strings. (d) After logout, the **Log out** button only hides the menu. (e) A comment box shows the comments of all students exactly as they were typed. (f) The marks form for teachers checks the range 0 to 100 with JavaScript only. Explain each fault and design a better site: pages, tables, state and the important C# code. *[10 marks · Create]* *(links Unit 6)*

## Answers

### Before you start
1. It shows a small red error icon beside `txtAge`, with the message as its tooltip. An empty message removes the icon.
2. With a parameter the server receives the text as a value, never as part of the statement. Joined text can break the SQL (`O'Neil`) or change its meaning (SQL injection).
3. `action` is the address that receives the form. `method` is the HTTP method used to send it, `get` or `post`.

### 7.1 Basic Concepts of Web Application Development
1. With POST the search value travels in the body of the request, so the link does not contain it. The friend opens an empty form. Use GET for a search, so that the address is `Search.aspx?semester=8`.
2. `Init`, restoring posted values, `Load`, `Click`, `PreRender`.
3. The server only reads the file and sends it. For `Students.aspx` it must create a page object, run the life cycle, ask the database and build the HTML.

**Your turn:** (a) The label shows 1500 after every click, including the third. Each request makes a new page object in which `total` starts at 1000 again. (b) Keep the value in ViewState:

```csharp
// Answer 7.1
protected void btnAdd_Click(object sender, EventArgs e)
{
    int total = ViewState["Total"] == null ? 1000 : (int)ViewState["Total"];
    total += 500;
    ViewState["Total"] = total;
    lblTotal.Text = total.ToString();
}
```

The label now shows 1500, 2000 and 2500.

### 7.2 Implementing session and cookies
1. (a) A persistent cookie: the choice is small, not secret, and must last after the browser closes. (b) Session: it must be available on all pages, and the user must not be able to change it. (c) The query string: a link can carry it. The page must check the value.
2. `InProc` keeps the sessions in the memory of the application. Publishing restarts the application, so they are lost. Use `StateServer` or `SQLServer`; objects of your own classes in Session must then be serializable.
3. The browser receives a cookie whose date is already past and deletes its copy.

**Your turn:**

```csharp
// Answer 7.2
protected void Page_Load(object sender, EventArgs e)
{
    if (IsPostBack) return;
    HttpCookie cookie = Request.Cookies["LastSemester"];
    int semester;
    if (cookie != null && int.TryParse(cookie.Value, out semester)
        && semester >= 1 && semester <= 8)
    {
        txtSemester.Text = semester.ToString();
    }
}

protected void btnSearch_Click(object sender, EventArgs e)
{
    HttpCookie cookie = new HttpCookie("LastSemester", txtSemester.Text);
    cookie.Expires = DateTime.Now.AddDays(7);
    cookie.HttpOnly = true;
    cookie.Secure = true;
    Response.Cookies.Add(cookie);
}
```

The check is needed because a user can edit a cookie. Without `if (IsPostBack) return;` the old cookie would overwrite the new text at each click.

### 7.3 Client and server side validation
1. As text, "10" is compared character by character. It comes after "1" and before "8", because its first character is `1`. So it lies in the range. Set `Type="Integer"`.
2. `if (!Page.IsValid) return;` at the start of the click handler. The validators ran on the server and found the mistakes, but the handler still ran and saved.
3. `ValidateEmptyText="true"`.

**Your turn:**

```html
<%-- Answer 7.3 --%>
<asp:TextBox ID="txtMobile" runat="server" MaxLength="10" />
<asp:RequiredFieldValidator ID="rfvMobile" runat="server" ControlToValidate="txtMobile"
    ErrorMessage="Mobile is required." Display="Dynamic" />
<asp:RegularExpressionValidator ID="revMobile" runat="server" ControlToValidate="txtMobile"
    ValidationExpression="9[0-9]{9}" ErrorMessage="Mobile: 10 digits, first digit 9." Display="Dynamic" />
<asp:TextBox ID="txtAmount" runat="server" />
<asp:RequiredFieldValidator ID="rfvAmount" runat="server" ControlToValidate="txtAmount"
    ErrorMessage="Amount is required." Display="Dynamic" />
<asp:CompareValidator ID="cmpAmount" runat="server" ControlToValidate="txtAmount"
    ValueToCompare="0" Operator="GreaterThan" Type="Integer"
    ErrorMessage="Amount must be a whole number above 0." Display="Dynamic" />
```

With `Type="Integer"` the `CompareValidator` also refuses text such as `abc` or `2.5`.

### 7.4 Building Web Application
1. `Hash` makes a new random salt each time, and the salt changes the result. The salt is stored beside the hash, so `Verify` uses the same salt and gets the same hash for the right password.
2. `gvStudents.DataBind();` after setting `DataSource`.
3. On a postback the check is skipped, so the page still reads the database and shows students to a visitor who is no longer logged in. The check must run on every request.

**Your turn:** With the original rows of Listing 6.1, Sita (12000.00) and Bikash (7500.00), in this order, appear for 7000. (If you did not recreate the database after Listing 6.10, Sita owes only 7000 and comes after Bikash.)

```csharp
// Answer 7.4 - add to class StudentStore
public static DataTable DueFrom(decimal min)
{
    const string sql = "SELECT Name, Due FROM Student WHERE Due >= @min ORDER BY Due DESC";
    using (SqlDataAdapter adapter = new SqlDataAdapter(sql, UserStore.ConnStr))
    {
        adapter.SelectCommand.Parameters.Add("@min", SqlDbType.Decimal).Value = min;
        DataTable table = new DataTable();
        adapter.Fill(table);
        return table;
    }
}
```

```html
<%-- Answer 7.5 - TopDue.aspx (inside the form) --%>
<asp:TextBox ID="txtMin" runat="server" />
<asp:RequiredFieldValidator ID="rfvMin" runat="server" ControlToValidate="txtMin"
    ErrorMessage="Amount is required." Display="Dynamic" />
<asp:CompareValidator ID="cmpMin" runat="server" ControlToValidate="txtMin"
    Operator="DataTypeCheck" Type="Currency" ErrorMessage="Amount must be a number." Display="Dynamic" />
<asp:Button ID="btnShow" runat="server" Text="Show" OnClick="btnShow_Click" />
<asp:GridView ID="gvDue" runat="server" />
```

```csharp
// Answer 7.6 - TopDue.aspx.cs
public partial class TopDue : System.Web.UI.Page
{
    protected void Page_Load(object sender, EventArgs e)
    {
        if (Session["UserName"] == null) Response.Redirect("Login.aspx");
    }

    protected void btnShow_Click(object sender, EventArgs e)
    {
        if (!Page.IsValid) return;
        decimal min;
        if (!decimal.TryParse(txtMin.Text, out min)) return;    // a second guard
        gvDue.DataSource = StudentStore.DueFrom(min);
        gvDue.DataBind();
    }
}
```

### Practice questions
**Q1.** A static page is a file that the web server sends unchanged, so every user sees the same content. An example is `about.html`. A dynamic page is produced by a program on the server for each request. Its content can depend on the user, the time or a database. An example is `Students.aspx`, which lists rows from SQL Server. The browser receives HTML in both cases.

**Q2.** A postback is a request in which a page sends its own form back to itself, for example when the user clicks a button. `IsPostBack` is `false` on the first request and `true` on a postback. We use it in `Page_Load` to do first-visit work only once, such as filling a list. Without it, the user's input could be overwritten on each click.

**Q3.** ViewState is a store that keeps values of one page between postbacks, such as the text of a label or a counter written with `ViewState["Clicks"] = 1`. It is stored in the page itself, in a hidden field named `__VIEWSTATE`, so the browser sends it back with each postback. It is encoded but not encrypted, so it must not hold secrets.

**Q4.** Any four: `RequiredFieldValidator` checks that a value was entered. `RangeValidator` checks that a value is between a minimum and a maximum. `CompareValidator` compares a value with another control or a fixed value, or checks its data type. `RegularExpressionValidator` checks that the whole value fits a pattern. `CustomValidator` runs your own rule.

**Q5.**

```csharp
// Answer 5
HttpCookie cookie = new HttpCookie("Theme", "dark");
cookie.Expires = DateTime.Now.AddDays(7);
cookie.HttpOnly = true;
Response.Cookies.Add(cookie);
```

`Expires` makes the cookie persistent. `HttpOnly` hides it from JavaScript. `Response.Cookies.Add` sends it to the browser with the page. Add `cookie.Secure = true;` on an HTTPS site.

**Q6.** The timeout counts from the last request, not from the login. The last request is at 9:22, so the session ends at 9:37 if no other request comes. At 9:35 the session is still alive, so the user is logged in. That request starts the 15 minutes again, and the new end is 9:50.

**Q7.** Marking points:

- Meaning of the life cycle: new page object for each request (1 mark)
- Diagram with the correct order (2 marks)
- Explanation of at least four steps, including the difference on a postback (2 marks)

Model answer: For each request ASP.NET creates an object of the page class, takes it through fixed steps, sends the HTML and discards the object. These steps are the **page life cycle**. (Draw Figure 7.3.)

1. **PreInit.** The page begins. `IsPostBack` is known. A theme can be chosen here in code.
2. **Init.** The controls exist and have the values from the markup.
3. **Restore.** This happens only on a postback. ViewState is loaded into the controls, and then the values that the browser posted.
4. **Load.** `Page_Load` runs on every request. First-visit work, such as filling a list from a database, is placed inside `if (!IsPostBack)`.
5. **Control events.** This also happens only on a postback. First come events such as `TextChanged`. Then the validators are checked. Last comes the `Click` event of the button.
6. **PreRender.** This is the last chance to change a control.
7. **Save ViewState.** The values are packed into the hidden field `__VIEWSTATE`.
8. **Render.** Each control writes its HTML into the response.
9. **Unload.** The page is complete. Resources are closed, and the page object is discarded.

The order explains common mistakes. `Page_Load` runs before `Click`, so code in `Page_Load` without `IsPostBack` can overwrite the user's text before the click handler reads it. A label that is filled in `Page_Load` from a list in Session is one click behind, because the click handler changes the list later. Such work belongs in `PreRender`. A field of the class loses its value between two requests, because the next request gets a new object.

**Q8.** Marking points:

- Meaning of both (1 mark)
- At least four differences (2 marks)
- Choice for the cart with reason (1 mark)
- Choice for the language with reason (1 mark)

Model answer: HTTP is stateless, so a web application must keep the user's data itself. A **cookie** is a small text that the browser keeps and sends back with each request. A **session** is a store on the server for one visitor.

| Point | Cookie | Session |
|---|---|---|
| Stored in | The browser | The server |
| Size | About 4 KB | Limited by the memory of the server |
| Data | Text only | Objects, such as a `List<string>` |
| Life | Until the browser closes or the date in `Expires` | Until 20 minutes without a request, by default |
| Can the user read or change it? | Yes | No |
| Cost | Travels with each request | Uses server memory |
| Code | `Response.Cookies.Add(cookie)` | `Session["Cart"] = cart` |

The two work together. The session ID travels in the cookie `ASP.NET_SessionId`, and the server uses it to find the right session.

**Shopping cart: Session.** The cart is a list of objects, it can grow, and it belongs to one visit. The user must not be able to edit it, for example to change a price. The code must test for `null`, since the session can time out. If the shop uses several servers, the mode should be `StateServer` or `SQLServer`, because the next request may reach another server.

**Language: cookie.** The value is very small (`en` or `ne`) and not secret. It should still be there next month, when the session is long gone. If the user changes it by hand, no harm is done. A persistent cookie with `Expires = DateTime.Now.AddDays(30)` fits. The page still checks that the value is one of the languages that it knows.

**Q9.** Marking points:

- Validation in WinForms: events and `ErrorProvider` (1 mark)
- Validation in Web Forms: validator controls, client and server (1 mark)
- Comparison of at least three points (1 mark)
- Why the server check is needed, with an example (2 marks)

Model answer: In a **Windows Forms** program the form and the code run on the same PC. When the user leaves a text box, the `Validating` event comes. Our code checks the value and shows an icon with `ErrorProvider`. Before saving, `ValidateChildren()` checks all boxes again.

In an **ASP.NET Web Form** we put validator controls beside the inputs, for example a `RequiredFieldValidator` and a `RangeValidator` for the semester. Each one works twice: as JavaScript in the browser, and again on the server after the form arrives.

| Point | WinForms | Web Forms |
|---|---|---|
| Where the check runs | In the program | In the browser and on the server |
| How a rule is written | C# code in a handler | Properties of a control, or code in a `CustomValidator` |
| Where the message appears | Icon beside the box | Text beside the box and in a `ValidationSummary` |
| Final check | `ValidateChildren()` | `Page.IsValid` |

**Why the server must check.** In WinForms the user can enter data only through our form. On the web the browser belongs to the user. He can turn off JavaScript or edit the page. He can also write a small program that sends a POST request straight to `Register.aspx`. In these cases the JavaScript check never runs. For example, a semester of 80 would reach the database, although the form shows the rule "1 to 8".

Every request passes through the server check. The click handler must therefore begin with `if (!Page.IsValid) return;`. Some rules are also possible only on the server, such as "is this user name taken?", which needs the database. The client check is still useful, because the user sees a mistake at once.

**Q10.** Marking points: four faults (2 marks), correct code (3 marks).

Model answer:

1. **No `IsPostBack`.** `Page_Load` runs on every request, before `Click`. It writes "Type a name" over the user's text, so the search always looks for "Type a name".
2. **SQL injection.** The text is joined into the SQL. `O'Neil` gives a syntax error, and `x' OR '1'='1` changes the meaning of the query. A parameter solves both.
3. **The connection is never closed.** A web server has many users, so the connections soon run out. `using` closes it even after an error.
4. **XSS.** The label shows the user's text without encoding. A name that contains a `<script>` tag would become part of the page.

There is also no test for a student who does not exist; `ExecuteScalar` then returns `null`.

```csharp
// Answer 10
protected void Page_Load(object sender, EventArgs e)
{
    if (!IsPostBack) txtName.Text = "Type a name";
}

protected void btnFind_Click(object sender, EventArgs e)
{
    object due;
    using (SqlConnection conn = new SqlConnection(UserStore.ConnStr))
    using (SqlCommand cmd = new SqlCommand("SELECT Due FROM Student WHERE Name = @name", conn))
    {
        cmd.Parameters.Add("@name", SqlDbType.NVarChar, 50).Value = txtName.Text;
        conn.Open();
        due = cmd.ExecuteScalar();
    }
    lblResult.Text = due == null
        ? "No such student."
        : Server.HtmlEncode(txtName.Text) + " owes " + due;
}
```

With the original rows of Unit 6, the label now shows `Sita owes 12000.00` for Sita. It would be better to move the SQL to a method of `StudentStore`, so that the page contains no data access.

**Q11.** Marking points:

- Definition, and need: HTTP is stateless (2 marks)
- Client-side techniques: ViewState, hidden field, query string, cookies, with code (4 marks)
- Server-side techniques: Session, Application, Cache, with code (3 marks)
- Comparison or advice on the choice (1 mark)

Model answer: **State management** is the set of techniques that keep data between the requests of a web application. It is needed because HTTP is **stateless**: each request stands alone. ASP.NET also makes a new page object for each request, so a field of the class loses its value. Without state management the server would not know who has logged in or what is in a cart.

**Client-side techniques** keep the data in the browser. They use no server memory, but the user can read the data.

1. **ViewState** keeps values of one page in the hidden field `__VIEWSTATE`. It lives until the user leaves the page. It is encoded, not encrypted, and a large ViewState makes the page slow.

```csharp
// Answer 11.1
ViewState["Clicks"] = 1;
int clicks = (int)ViewState["Clicks"];
```

2. **Hidden field.** The control `<asp:HiddenField>` keeps one small value in the page. JavaScript can also use it, and the user can change it.
3. **Query string.** A value is added to the address, as in `Details.aspx?id=3`, and read with `Request.QueryString["id"]`. It is good for links. It is visible and easy to change, so the page must check it, for example with `int.TryParse`.
4. **Cookie.** A cookie is a small text, about 4 KB at most, that the browser keeps and sends with each request. With `Expires` it stays after the browser closes.

```csharp
// Answer 11.2
HttpCookie cookie = new HttpCookie("Language", "ne");   // create
cookie.Expires = DateTime.Now.AddDays(30);
Response.Cookies.Add(cookie);

HttpCookie saved = Request.Cookies["Language"];         // read on a later request
string language = saved == null ? "en" : saved.Value;
```

**Server-side techniques** keep the data on the server, where the user cannot change it. They use server resources.

5. **Session** stores objects for one visitor. The server finds them with the session ID, which travels in the cookie `ASP.NET_SessionId`. The session ends after 20 minutes without a request by default, or when the code calls `Session.Abandon()`. Its mode can be `InProc`, `StateServer` or `SQLServer`.

```csharp
// Answer 11.3
Session["UserName"] = "asha";
string user = Session["UserName"] as string;            // null after a timeout
if (user == null) Response.Redirect("Login.aspx");
```

6. **Application** stores values that all users share, such as a visit counter. Two requests can change a value at the same time, so the code calls `Application.Lock()` before and `Application.UnLock()` after.
7. **Cache** is also shared by all. Its items can expire or be dropped when memory is short. It is used for copies of slow data, such as a list of departments, and the code must be able to load the data again.

**Choice.** Use ViewState for values of one page, the query string for a record number in a link, a cookie for a small preference that must last, and Session for the login name and the cart. Use Application and Cache only for data that is the same for everybody. Passwords belong in none of them.

**Q12.** Marking points:

- Purpose of validators, client and server (1 mark)
- Explanation of the six controls (3 marks)
- Markup with suitable validators for the four fields (4 marks)
- Button code with `Page.IsValid` (1 mark)
- Note on empty input or on the need for the server check (1 mark)

Model answer: A validator control checks one input control and shows a message. It checks in the browser with JavaScript, which is quick for the user, and again on the server, which is needed because a user can avoid the browser check.

1. **RequiredFieldValidator**: a value must be entered.
2. **RangeValidator**: the value must be from `MinimumValue` to `MaximumValue`. `Type` must be set, for example to `Integer`.
3. **CompareValidator**: compares the value with another control or a fixed value.
4. **RegularExpressionValidator**: the whole value must fit the pattern in `ValidationExpression`.
5. **CustomValidator**: runs your own rule, in C# with `OnServerValidate` and in JavaScript with `ClientValidationFunction`.
6. **ValidationSummary**: checks nothing, but lists all messages in one place.

Except for the `RequiredFieldValidator`, the validators accept empty input, so each compulsory field also gets a `RequiredFieldValidator`.

```html
<%-- Answer 12.1 --%>
<asp:ValidationSummary ID="vsAll" runat="server" HeaderText="Please correct:" />
Name: <asp:TextBox ID="txtName" runat="server" MaxLength="50" />
<asp:RequiredFieldValidator ID="rfvName" runat="server" ControlToValidate="txtName"
    ErrorMessage="Name is required." Text="*" />
Age: <asp:TextBox ID="txtAge" runat="server" MaxLength="2" />
<asp:RequiredFieldValidator ID="rfvAge" runat="server" ControlToValidate="txtAge"
    ErrorMessage="Age is required." Text="*" />
<asp:RangeValidator ID="rvAge" runat="server" ControlToValidate="txtAge" Type="Integer"
    MinimumValue="16" MaximumValue="60" ErrorMessage="Age must be 16 to 60." Text="*" />
Mobile: <asp:TextBox ID="txtMobile" runat="server" MaxLength="10" />
<asp:RequiredFieldValidator ID="rfvMobile" runat="server" ControlToValidate="txtMobile"
    ErrorMessage="Mobile is required." Text="*" />
<asp:RegularExpressionValidator ID="revMobile" runat="server" ControlToValidate="txtMobile"
    ValidationExpression="9[0-9]{9}" ErrorMessage="Mobile: 10 digits, first digit 9." Text="*" />
Password: <asp:TextBox ID="txtPassword" runat="server" TextMode="Password" />
<asp:RequiredFieldValidator ID="rfvPassword" runat="server" ControlToValidate="txtPassword"
    ErrorMessage="Password is required." Text="*" />
Repeat: <asp:TextBox ID="txtRepeat" runat="server" TextMode="Password" />
<asp:RequiredFieldValidator ID="rfvRepeat" runat="server" ControlToValidate="txtRepeat"
    ErrorMessage="Repeat the password." Text="*" />
<asp:CompareValidator ID="cmpRepeat" runat="server" ControlToValidate="txtRepeat"
    ControlToCompare="txtPassword" ErrorMessage="The passwords are different." Text="*" />
<asp:Button ID="btnSubmit" runat="server" Text="Submit" OnClick="btnSubmit_Click" />
<asp:Label ID="lblResult" runat="server" />
```

```csharp
// Answer 12.2
protected void btnSubmit_Click(object sender, EventArgs e)
{
    if (!Page.IsValid) return;              // server-side check
    // save here with a parameterised INSERT and a hashed password
    lblResult.Text = "Thank you, " + Server.HtmlEncode(txtName.Text) + ".";
}
```

**How it works.** If the age is 15, the `RangeValidator` shows `*` at the box, and the summary shows "Age must be 16 to 60." The form is not sent. If JavaScript is off, the form is sent, the same validators run on the server just before the `Click` event, and `Page.IsValid` is `false`. The handler returns without saving, and the page comes back with the same messages. In an Empty project for .NET Framework 4.5 or later, Web.config also needs `ValidationSettings:UnobtrusiveValidationMode` set to `None`, or a script mapping for jQuery.

**Q13.** Marking points:

- Six faults explained (3 marks)
- Pages and tables (2 marks)
- State: session and logout (2 marks)
- Code for login, the result page and the marks check (3 marks)

Model answer: **The faults.**

- (a) The page trusts the query string. A user can change it, so it must not decide *whose* marks are shown. The roll number must come from the session.
- (b) Anybody who copies the table has every password. Store a salted PBKDF2 hash.
- (c) Joined SQL allows SQL injection: `x' OR '1'='1` changes the query. Use parameters.
- (d) Hiding a menu protects nothing, because anybody can type the address and the session is still alive. Call `Session.Abandon()`, and check the session on each page.
- (e) This is cross-site scripting. A comment that contains a script would run in the browsers of all readers. Encode the comments when they are shown.
- (f) The JavaScript check can be avoided. A `RequiredFieldValidator`, a `RangeValidator` with `Type="Integer"` and `Page.IsValid` check on the server too.

**Pages.** `Login.aspx`; `Result.aspx` for the logged-in student; `Marks.aspx` for teachers; `Comments.aspx`.

**Tables.**

```sql
-- Answer 13.1
CREATE TABLE Account (
    UserName     NVARCHAR(20) NOT NULL PRIMARY KEY,
    PasswordHash VARCHAR(100) NOT NULL,
    Roll         INT NULL,                 -- NULL for a teacher
    IsTeacher    BIT NOT NULL
);
CREATE TABLE Mark (
    Roll    INT NOT NULL,
    Subject NVARCHAR(50) NOT NULL,
    Score   INT NOT NULL CHECK (Score BETWEEN 0 AND 100),
    PRIMARY KEY (Roll, Subject)
);
```

**State.** After a correct login, `Session` holds the roll number of a student or the mark `IsTeacher`. Nothing about rights is kept in a cookie or in the address, since the user could change it there.

**Login.** A class `AccountStore` reads the row with `WHERE UserName = @user` and compares the password with `PasswordHasher.Verify`. The page then runs `Session["Roll"] = roll;` for a student and redirects to `Result.aspx`. A real site would prove the login with the separate cookie of Forms Authentication or ASP.NET Identity, because a session ID that stays the same at login allows session fixation.

**Result page.** The query uses only the number from the session:

```csharp
// Answer 13.2
protected void Page_Load(object sender, EventArgs e)
{
    if (Session["Roll"] == null) Response.Redirect("Login.aspx");
    if (IsPostBack) return;
    using (SqlDataAdapter adapter = new SqlDataAdapter(
        "SELECT Subject, Score FROM Mark WHERE Roll = @roll", UserStore.ConnStr))
    {
        adapter.SelectCommand.Parameters.Add("@roll", SqlDbType.Int).Value = (int)Session["Roll"];
        DataTable table = new DataTable();
        adapter.Fill(table);
        gvMarks.DataSource = table;
        gvMarks.DataBind();
    }
}

protected void btnLogout_Click(object sender, EventArgs e)
{
    Session.Abandon();
    Response.Redirect("Login.aspx");
}
```

As in Listing 7.24, also expire the cookie `ASP.NET_SessionId`, so that the next visitor gets a new ID.

**Marks page.** It first checks that the visitor is a teacher. Then the server checks the range:

```csharp
// Answer 13.3
protected void Page_Load(object sender, EventArgs e)
{
    if (Session["IsTeacher"] == null) Response.Redirect("Login.aspx");
}

protected void btnSave_Click(object sender, EventArgs e)
{
    if (!Page.IsValid) return;            // Required + Range validators on txtRoll and txtScore
    MarkStore.Save(int.Parse(txtRoll.Text), txtSubject.Text, int.Parse(txtScore.Text));
}
```

`txtRoll` and `txtScore` each have a `RequiredFieldValidator` and a `RangeValidator` (0 to 100 for the score), because a `RangeValidator` alone accepts empty input. `txtSubject` has a `RequiredFieldValidator`. `MarkStore.Save` is an `INSERT` with parameters. The `CHECK` rule in the table is a last guard. **Comments page.** The comments are shown in a `GridView` with a `BoundField`, which encodes its values, or with `Server.HtmlEncode`.

Finally the site uses HTTPS, with `HttpOnly` and `Secure` cookies. Test it with the wrong cases too: another roll number in the address, a page opened after logout, a mark of 150 with JavaScript off, and a comment with a tag.

## Further reading
- *Professional ASP.NET 2.0 Special Edition* (Evjen, Hanselman, Rader, Farhan Muhammad and Sivakumar, Wrox): the topics on the page life cycle, state management, validation server controls and the GridView. It was written for ASP.NET 2.0, so it does not cover unobtrusive validation.
- *ASP.NET Unleashed* (Sams Publishing): the topics on Web Forms controls, validation and data access.
- *ASP.NET for Beginners* (Wrox): the topics on first pages, forms and databases.
- *C# & VB.NET Conversion Pocket Reference* (Jose Mojica, O'Reilly Media): useful for reading the VB.NET version of Listing 7.2.
