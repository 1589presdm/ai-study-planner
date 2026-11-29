# AI Study Planner

## About the project

AI Study planner is web-application based on AI, which helped students turn complex tasks into a small menageable steps.

User describes their task, AI genereics a structured plan. User can edit tasks , mark them as complet, saves plans and return to them later.

The project was developed for practising Python, JavaScript, REAS API developing and AI services integration.

## Features 

- Generation of study plan with Google Gemini API.
- Hierarchical structure of tasks and subtasks.
- Editing generated tasks.
- Marking completed tasks.
- Saving and downloading plans.
- Saving progress between sessions.
- Validation of input data and error handling.

## Project Architecture 

Application is separated into several components:
- `Entry.py` - recursive data model representing tasks and subtasks
- `EntryManager.py` - managing the saving and loading fo study plans
- `ai_service.py` - interation with the Google Gemini API, prompt construction and processing of the model response
- `main.py` - Flask-server, REST API, request validation and error handling
- `templates` - HTML-templates
- `static` - JS and CSS

The client side component interacts with the server via HTTP requests and JSON.

## Installation and Setup

```bash
git clone https://github.com/1589presdm/ai-study-planner.git
cd ai-study-planner
``` 
### Create virtual environmment and activate 

```bash
python -m vevn .venv
```

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Set up API key

Get API key in [Google AI Studio](https://aistudio.google.com/api-keys)

Create a .env file in the project root directory, based on `.env.example`

Add your API key.

### Launch the application

```bash
python main.py
```

The directory for storing plans is created automatically when the app is launched.

## Screenshots

### Home Screen

![Home Screen](screenshots/home_screen.png)

### Generated study plan

![Generated study plan](screenshots/plan.png)

### Completed Tasks 

![Completed tasks](screenshots/completed_tasks.png)

### Saved Plans 

![Saved plans](screenshots/saved_plans.png)

### Mobile Version

<img src="screenshots/mobile.png" alt="Mobile version" width="350">

 