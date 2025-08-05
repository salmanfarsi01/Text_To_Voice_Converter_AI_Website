# Text to Voice Web App

A simple yet modern Text to Voice web application built with Django that converts text input into speech audio (.wav). This project demonstrates integrating a Python TTS engine with a clean, responsive AI-themed frontend UI.

<img width="802" height="575" alt="image" src="https://github.com/user-attachments/assets/1bba9f20-2b1d-45aa-86ac-d307cd3c31ef" />

---

## Features

- User-friendly interface with a dark theme and smooth interactions inspired by AI chat applications.
- Text input converted into high-quality speech audio (.wav) using a Python-based TTS engine (`pyttsx3`).
- Generated audio can be played directly in the browser.
- Fully local and self-contained — no third-party cloud APIs needed for TTS.

---

## Tech Stack

- **Backend:**  
  - Python 3.x  
  - Django 5.2.4  
- **Frontend:**  
  - HTML5, CSS3 
  - Responsive and minimalistic AI-themed design  
- **AI / Speech Processing:**  
  - Text-to-Speech using [`pyttsx3`](https://pypi.org/project/pyttsx3/) (offline TTS engine)  

---

## Installation and Setup


1. **Create and activate a Python virtual environment:**

    ```bash
    python -m venv venv
    source venv/bin/activate    # On Windows: venv\Scripts\activate
    ```

2. **Install required Python packages:**

    ```bash
    pip install -r requirements.txt
    ```

3. **Run Django migrations:**

    ```bash
    python manage.py migrate
    ```

4. **Run the development server:**

    ```bash
    python manage.py runserver
    ```

5. **Open your browser and navigate to** `http://127.0.0.1:8000/`  

---

## Project Structure Overview

