# Python Projects

Projects I've built in Python, alongside A Level Computer Science.

## 🤖 chatbot/
A chatbot that combines a neural network with sentiment analysis:
- **Intent classification:** a neural network (TensorFlow/TFLearn) trained on example phrases in `chat_bot.json`, using a bag-of-words model with NLTK tokenising and stemming
- **Sentiment-aware replies:** uses NLTK's VADER to detect whether the user sounds positive, negative or neutral, and changes its response to match
- **Live news:** when asked for news, it scrapes current headlines from the web with Requests and BeautifulSoup

**Tech:** Python, TensorFlow, TFLearn, NLTK, NumPy, BeautifulSoup

## 🎮 using_an_engine/
A 2D game engine built on pygame (`engine.py`), with sprites, vectors, physics (velocity and acceleration), collision detection, animation, a scrolling camera, UI labels and buttons, health bars and timers. I built the engine during a programming course and used it for my own projects:
- **tank.py**: a top-down tank game. Steer with the arrow keys and fire lasers with space; UFOs spawn and home in on the tank, and the camera follows it
- **to_do_list.py**: a to-do list app with a menu, clickable buttons and keyboard input for adding and removing tasks. It uses `comp_engine.py`, a version of the engine adapted for text input

**Tech:** Python, pygame

## 📊 math/
- **statistics.py**: [one line on what it does]

## Team project
**[Travel Agent Planner](https://github.com/the-league-students/project2)**: a multi-agent AI trip planner (an orchestrator agent plus travel and destination agents) using the OpenAI API, Docker and a web front end. I set up the Docker environment and worked on the project's security.

## About me
A Level student (Maths, Further Maths, Physics, Computer Science) at The English School, Cyprus. Interested in AI agents and machine learning.
