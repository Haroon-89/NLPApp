# NLPApp: Desktop Natural Language Processing Application

-----

## 🚀 Project Overview

**NLPApp** is a Python-based desktop application that provides a graphical user interface (GUI) for performing various Natural Language Processing (NLP) tasks. The application is built using **Tkinter** for the front-end and leverages the **paralleldots** API for the core NLP functionalities, including Sentiment Analysis, Named Entity Recognition (NER), and Emotion Detection.

### Key Features:

  * **User Authentication:** Secure user login and signup functionality (data stored in a local `db.json` file).
  * **Sentiment Analysis:** Determine the emotional tone (positive, negative, neutral) of a text input.
  * **Named Entity Recognition (NER):** Identify and classify key entities (names, organizations, locations, etc.) in the text.
  * **Emotion Detection:** Analyze the text to detect underlying human emotions (e.g., happy, sad, angry).

-----

## 🛠️ Requirements

The project requires **Python 3.x** and a few external libraries.

### Prerequisites

| Component | Note |
| :--- | :--- |
| **Python** | 3.6 or higher |
| **Tkinter** | Standard library, usually included with Python |
| **ParallelDots API Key** | Required for all NLP features. |

### Dependencies

You need to install the `paralleldots` library.

```bash
pip install paralleldots
```

-----

## ⚙️ Installation and Setup

### 1\. Clone or Download the Project

Assuming you have the project files locally (e.g., extracted from `NLPApp-main.zip`), navigate to the project root directory (`/NLPApp-main`).

### 2\. Configure the API Key

The application relies on the `paralleldots` service. You must update the placeholder API key in `myapi.py`.

1.  Get your API key from [ParallelDots](https://www.paralleldots.com/).
2.  Open the file **`myapi.py`**.
3.  Replace `'YOUR_API_KEY'` in the `__init__` method with your actual key.

<!-- end list -->

```python
# myapi.py

import paralleldots

class API:
    def __init__(self):
        # REPLACE 'YOUR_API_KEY' WITH YOUR ACTUAL PARALLELDOTS API KEY
        paralleldots.set_api_key('YOUR_API_KEY') 
# ... rest of the code
```

### 3\. Run the Application

Execute the main application file:

```bash
python app.py
```

-----

## 💻 Usage

The application will open a GUI window that starts at the Login screen.

### Authentication

1.  **Sign Up:** If you are a new user, click the "Signup" button and enter a name, email, and password. Your credentials will be saved to `db.json`.
2.  **Login:** Use your registered email and password to log in.

### Main Menu

After a successful login, you will be presented with the main menu to choose from the following NLP features:

  * **Sentiment Analysis**
  * **NER** (Named Entity Recognition)
  * **Emotion Detection**

In each feature's window, simply enter the text you wish to analyze and click the "Analyze" button to see the results.

-----

## 📁 Project Structure

```
NLPApp-main/
├── app.py          # Main application file (Tkinter GUI, logic, authentication flow)
├── myapi.py        # API wrapper for ParallelDots NLP services
├── mydb.py         # Database class for handling user credentials in db.json
├── db.json         # Flat-file database storing user credentials
└── resources/
    └── favicon.ico # Application icon file
```
