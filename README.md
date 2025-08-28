# Books API - Python

A simple and RESTful Books API built with Python and Flask, designed to manage a collection of books. This project was developed as a learning exercise to practice backend development fundamentals.

## Features

- **RESTful Design**: Follows REST conventions for clear and predictable endpoints.
- **CRUD Operations**: Full Create, Read, Update, and Delete functionality for book resources.
- **JSON Responses**: All endpoints accept and return JSON data.
- **Error Handling**: Comprehensive HTTP error codes and descriptive JSON error messages.
- **Lightweight & Simple**: Built with Flask, making it easy to understand and extend.

## Technologies Used

- **Python**: The core programming language.
- **Flask**: The lightweight web framework.
- **Flask-RESTful**: Extension for building REST APIs.
- **Postman**: Used extensively for testing API endpoints during development.

## Installation & Setup

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/PedroBRB/Api-books---Python.git
    cd Api-books---Python
    ```

2.  **(Recommended) Create a virtual environment**:
    ```bash
    # On Windows
    python -m venv venv
    .\venv\Scripts\activate

    # On macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the application**:
    ```bash
    python app.py
    ```
    The API server will start on `http://localhost:5000`.

## API Endpoints

| Method | Endpoint | Description | Request Body |
| :--- | :--- | :--- | :--- |
| **GET** | `/books` | Retrieves the list of all books. | - |
| **GET** | `/books/<int:book_id>` | Retrieves details of a specific book. | - |
| **POST** | `/books` | Adds a new book to the collection. | `{"title": "string", "author": "string"}` |
| **PUT** | `/books/<int:book_id>` | Updates the details of a specific book. | `{"title": "string", "author": "string"}` |
| **DELETE** | `/books/<int:book_id>` | Deletes a specific book from the collection. | - |

### Example Usage with `curl`

**Get all books:**
```bash
curl http://localhost:5000/books
Get a specific book (ID = 1):

bash:
curl http://localhost:5000/books/1
Add a new book:

bash:
curl -X POST http://localhost:5000/books \
  -H "Content-Type: application/json" \
  -d '{"title": "1984", "author": "George Orwell"}'
Update a book (ID = 1):

bash:
curl -X PUT http://localhost:5000/books/1 \
  -H "Content-Type: application/json" \
  -d '{"title": "Animal Farm", "author": "George Orwell"}'
Delete a book (ID = 1):

bash:
curl -X DELETE http://localhost:5000/books/1
Project Structure
text
Api-books---Python/
├── app.py          # Main application file containing routes and logic
├── books.py        # Module with the Book resource and data structure
├── requirements.txt # Project dependencies
└── README.md       # This file
Development Notes
This project was started as part of my university studies to learn Python and backend development.

Postman was a crucial tool for testing each endpoint and ensuring the API behaved as expected before finalizing the code.

The in-memory list (BOOKS) is used for simplicity and is reset on every application restart. A future improvement would be to integrate a real database like SQLite or PostgreSQL.

License
This project is open source and available under the MIT License.
