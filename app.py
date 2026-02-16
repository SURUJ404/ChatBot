from flask import Flask , render_template , request , jsonify
from flask_core import CORS ##imp
from chat import get_response

app = Flask(__name__)
CORS(app)

@app.get("/")  ##render tghhe template 
def index_get():
    return render_template("base.html")


@app.post("/predict")
def predict():
    text = request.get_json().get("message")
    # error checking
    response = get_response(text)
    message = {"answer": response}

    return jsonify

if __name__ == "__main__":
    app.run(debug=True)

    