# Task Manager Web

This project converts a simple command‑line task manager into a web application.  

## Running locally

1. **Install dependencies.**  The application uses [Flask](https://flask.palletsprojects.com/), a lightweight Python web framework.  Install it with `pip install flask`.  
   
2. **Start the server.**  From the project directory run:

   ```bash
   python3 app.py
   ```
   
   Flask will start a development server on `http://127.0.0.1:5000`.  Visit this URL in your browser to use the task manager.

3. **Adding tasks.**  Use the form at the top of the page to add a new task.  When you submit the form the task appears in the list.

4. **Marking tasks complete.**  Click the *Complete* link next to a task to mark it as complete.

5. **Deleting tasks.**  Click the *Delete* link next to a task to remove it permanently.

All tasks are stored in the `Task.txt` file in the root of the project.  Each line of the file stores a task id, title and status separated by vertical bars (`|`).  The file is recreated whenever the task list changes.

## Note on security and persistence

This example is intended for **personal or local use**.  It stores tasks in a plain text file, which means there is no concurrency control or user authentication.  If you deploy it publicly you should:

* Use a real database (e.g., SQLite, PostgreSQL) to store tasks.  Databases handle concurrency and reduce the risk of data corruption.  According to the SQLite documentation, client/server databases emphasise scalability and concurrency while SQLite is intended for local storage【788178391734430†L33-L41】.
* Escape user input and use templates that auto‑escape HTML.  Unescaped input can lead to cross‑site scripting (XSS) attacks.  Real Python notes that accepting arbitrary input and inserting it into HTML can allow malicious users to inject scripts【685863101082258†L1474-L1504】.  Flask’s Jinja templates escape variables by default, but this protection is only in effect when using templates correctly.
* Enable CSRF protection for forms.  The Snyk blog explains that cross‑site request forgery occurs when an attacker tricks a user into submitting a malicious request, and that Flask‑WTF’s CSRF middleware can mitigate this risk【397298998188310†L470-L548】.

By addressing these points you can turn this simple example into a more robust and secure web application.