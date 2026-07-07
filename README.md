# Website Status Checker

A simple Python command-line application that sends an HTTP request to a website and displays useful information about the response.

## Features

* Send a GET request to any website
* Display:

  * URL
  * HTTP Status Code
  * Response Time
  * Server
  * Content-Type
  * Date
* Handles invalid or unreachable websites gracefully
* Simple and modular project structure

## Technologies Used

* Python 3
* Requests library

## Project Structure

```
Website-Status-Checker/
│── main.py
│── request_tools.py
│── display_tools.py
│── other_tools.py
│── requirements.txt
│── .gitignore
```

## Installation

1. Clone the repository.

```bash
git clone <repository-url>
```

2. Move into the project directory.

```bash
cd Website-Status-Checker
```

3. Install the required package.

```bash
pip install -r requirements.txt
```

## Usage

Run the program:

```bash
python main.py
```

Example:

```
=====Website Status Checker=====

Enter 'q' to exit.
Enter URL: https://www.google.com
```

Output:

```
Information:

URL: https://www.google.com
Status Code: 200
Time Taken: 0.12 seconds
Headers:
    server: ...
    content-type: ...
    date: ...
```

## Learning Objectives

This project helped me practice:

* Python modules
* Functions
* Exception handling
* HTTP requests using the Requests library
* Working with HTTP response headers
* Organizing a Python project

## Future Improvements

* Validate URLs before sending requests
* Support different HTTP methods
* Display additional response headers
* Save results to a file
* Add colored terminal output
* Add unit tests

## Author

**Shivam Ghatwari**

GitHub: https://github.com/GhatwariShivam
