# Django-Study

[日本語](../../README.md) | English

Django Learning Repository

This project was created as a preliminary study for developing an automated video production system using Django.

## Features

- Hello Form Page (`/hello/`)
  - Input form (name, email, age, birthday, preferred contact time, event start date/time) that sends the entered content to the address configured in the environment variable file

## Implemented UI (2025.10.05)

<div style="display: flex; flex-wrap: wrap; gap: 16px;">
  <figure style="flex: 1 1 45%; min-width: 250px; margin: 0;">
    <img src="../images/ui-1.png" alt="Hello Form Page" style="width: 100%;" />
    <figcaption>Hello Form Page</figcaption>
  </figure>
  <figure style="flex: 1 1 45%; min-width: 250px; margin: 0;">
    <img src="../images/ui-2.png" alt="After clicking 'Submit' button" style="width: 100%;" />
    <figcaption>After clicking 'Submit' button</figcaption>
  </figure>
  <figure style="flex: 1 1 45%; min-width: 250px; margin: 0;">
    <img src="../images/ui-3.png" alt="Received email content" style="width: 100%;" />
    <figcaption>Received email content</figcaption>
  </figure>
</div>

## Setup Instructions

```bash
sudo apt update && sudo apt install -y python3.12-venv
```

### 1 Create and Activate Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

(Optional but recommended) Update pip to the latest version.

```bash
python -m pip install -U pip setuptools wheel
```

### 2 Install Required Libraries (using `requirements.txt`)

The project dependencies are defined in `requirements.txt`. Install them all at once with the following command.

```bash
python -m pip install -r requirements.txt
```

### 3 Email Configuration (if using email functionality)

To use the email functionality, you need to configure the email settings in `study_django_app/settings.py`.

#### 3.1 Gmail Account Setup

1. **Enable 2-Factor Authentication on Gmail Account**

   - Google Account Settings → Security → 2-Step Verification Process
   - Reference: [Google "Turn on 2-Step Verification"](https://support.google.com/accounts/answer/185839?sjid=16625761633848820473-NC)

2. **Generate App Password**
   - Google Account Settings → Security → App Passwords
   - Select "Mail" and generate password
   - Reference: [Google "Sign in with App Passwords"](https://support.google.com/accounts/answer/185833?hl=en)
   - ![App Password](../images/setup-1.png)

#### 3.2 Environment Variable File Configuration

1. **Copy `.env.sample` file to create `.env` file**:

   ```bash
   cp .env.sample .env
   ```

2. **Edit `.env` file and set actual values**:

   ```bash
   # Example .env file content
   EMAIL_HOST_USER=your-email@gmail.com
   EMAIL_HOST_PASSWORD=your-app-password
   DEFAULT_FROM_EMAIL=your-email@gmail.com
   ```

**Note**:

- App password is a 16-character string (without spaces)
- `.env` file contains sensitive information and will not be committed to Git
- Replace with actual values

### 4 Database Initialization (Migration)

```bash
python manage.py migrate
```

### 5 Start Development Server

```bash
python manage.py runserver 0.0.0.0:8000
```

Access `http://127.0.0.1:8000/` in your browser.
(If using WSL2, you can access from Windows browser at `http://localhost:8000/`.)

## Email Functionality Usage

1. **Access the form**: `http://127.0.0.1:8000/hello/`
2. **Enter information in the form**:
   - Name (required)
   - Email address (required) ※Recipient
   - Age (required)
   - Birthday (optional)
   - Preferred contact time (optional)
   - Event start date/time (optional)
3. **Click Submit button**
4. **Confirmation email is sent**: A confirmation email will be sent to the entered email address

### Email Content

- **Subject**: "Form Submission: Inquiry from [Name]"
- **Body**: Contains all entered information

### 6 Shutdown

- Stop server: Press `Ctrl + C` in the terminal
- Deactivate virtual environment:

```bash
deactivate
```
