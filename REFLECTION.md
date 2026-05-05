# Part C - Reflection

APIs improve efficiency in Limkokwing services by creating one structured channel for communication between systems and staff tools. In a library context, the API allows search, borrowing, returns, and overdue tracking to happen in real time without manual spreadsheet updates. This reduces repetitive work, minimizes mistakes, and gives staff instant access to current book availability. A clear API also makes training easier for non-technical staff because the interface is consistent and predictable.

This assignment aligns with **SDG 4: Quality Education**. A reliable library system improves access to learning resources by helping students find and borrow books faster, while fair overdue tracking keeps circulation balanced for more users.

One challenge during design and coding was handling multiple requests at the same time. If two users borrow the same book concurrently, stock data can become inconsistent. I handled this using asynchronous functions and a lock around shared records. Another challenge was defining JSON structures that are simple but still complete enough to include due dates and fines.

If the library expands, I would add user authentication with role-based access (staff/admin/student) to improve security and control who can perform sensitive actions.
