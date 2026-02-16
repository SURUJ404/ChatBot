Chatbot Deployment with Flask and JavaScript


This gives two deployment options:

Deploy within a Flask app using a Jinja2 template.

Serve only the Flask prediction API. The HTML and JavaScript files can be included in any frontend application (with only a slight modification) and can run completely separate from the Flask app.

Initial Setup:
This repo currently contains the starter files.

Clone the repo and create a virtual environment:

bash
Copy
Edit
$ git clone https://github.com/SURUJ404/ChatBot.git
$ cd chatbot-deployment
$ python3 -m venv venv
$ . venv/bin/activate
Install dependencies:

bash
Copy
Edit
$ (venv) pip install Flask torch torchvision nltk
Install the nltk package:

bash
Copy
Edit
$ (venv) python
>>> import nltk
>>> nltk.download('punkt')
Modify intents.json with different intents and responses for your chatbot.

Run the training script:

bash
Copy
Edit
$ (venv) python train.py
This will dump a data.pth file.

To test the chatbot in the console:

bash
Copy
Edit
$ (venv) python chat.py
Deployment
Follow my tutorial to implement app.py and app.js.

Watch the Tutorial


📺 https://www.youtube.com/@hacksprints

Note
In the video, we implement the first approach using Jinja2 templates within our Flask app. Only slight modifications are needed to run the frontend separately. I’ve included the final frontend code for a standalone frontend application in the standalone-frontend folder.

Credits
This repo was used for the frontend code:
https://github.com/SURUJ404/front-end-chatjs

DEPLOY REFERENCE :

https://buffml.com/web-based-chatbot-using-flask-api/