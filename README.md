### 🧩 **Project: REST API with Flask**

**Objective:** Create a REST API to manage user data (add, update, get, delete).
**Tools Used:** Python, Flask, Postman or Curl.

---

### 🛠️ **How to Run**

1. Install Flask:

   ```bash
   pip install flask
   ```
2. Run the app:

   ```bash
   python app.py
   ```
3. Open Postman or Curl and test:

   * `GET http://127.0.0.1:5000/users`
   * `POST http://127.0.0.1:5000/users`
   * `PUT http://127.0.0.1:5000/users/1`
   * `DELETE http://127.0.0.1:5000/users/1`

---

### 💬 **Interview Questions (Simple Answers)**

| Question                                         | Simple Answer                                                                                                                                          |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **1. What is Flask?**                            | Flask is a lightweight Python web framework used to build web apps and APIs.                                                                           |
| **2. What is REST?**                             | REST (Representational State Transfer) is an architecture that uses HTTP methods (GET, POST, PUT, DELETE) for communication between client and server. |
| **3. Difference between GET and POST?**          | GET is used to **retrieve** data; POST is used to **send** or **create** data.                                                                         |
| **4. How does a Flask route work?**              | A route links a **URL path** to a **function** that runs when that URL is requested.                                                                   |
| **5. What is request.json?**                     | It is used to get **JSON data** sent by the client in POST or PUT requests.                                                                            |
| **6. What are status codes like 200, 404?**      | They show the result of a request (e.g., 200 = OK, 404 = Not Found, 201 = Created).                                                                    |
| **7. How do you run a Flask app?**               | By running `python app.py` (and the app runs on `http://127.0.0.1:5000`).                                                                              |
| **8. What is JSON?**                             | JSON (JavaScript Object Notation) is a lightweight format for sending and receiving data.                                                              |
| **9. How to test an API?**                       | Using tools like **Postman** or **curl** to send HTTP requests and view responses.                                                                     |
| **10. Can we use a database instead of memory?** | Yes, we can use databases like SQLite, MySQL, or MongoDB instead of an in-memory dictionary.                                                           |

