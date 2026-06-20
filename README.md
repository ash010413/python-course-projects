# Python Course Projects

These are four small projects I built in early 2022 while taking an online
Python course. They were originally separate repositories. I have grouped them
here because they belong to the same stage of learning and make more sense as a
collection than as four standalone portfolio projects.

## Projects

- `rain-alert` checks a weather forecast and sends an SMS through Twilio when
  rain is expected.
- `password-manager` is a Tkinter exercise that generates and stores passwords.
- `pomodoro` is a small Tkinter timer based on the Pomodoro technique.
- `iss-overhead` checks whether the International Space Station is nearby after
  dark and sends an email notification.

These projects helped me practice Python fundamentals, desktop interfaces,
working with JSON, HTTP requests, third-party APIs, environment variables, and
basic automation.

## Running them

Create a virtual environment and install the external packages:

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run a project from its own directory, for example:

```sh
cd pomodoro
python main.py
```

The Tkinter projects need a desktop environment. `rain-alert` and `iss-overhead`
also require credentials and location settings supplied as environment
variables. Read their source before running them to see the required names.

The password manager writes entries to a local `data.json` file in plain text.
It was a course exercise, not a secure password manager, and should not be used
for real credentials.

## Status

Archived learning work. API endpoints and dependencies date from 2022 and may
need updates. No live deployment is available.
