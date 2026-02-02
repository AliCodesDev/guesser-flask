from flask import Flask, render_template
import datetime
import requests


app = Flask(__name__)

@app.route('/')
def home():
    date = datetime.datetime.now().year
    return render_template("index.html", year=date)


@app.route('/guess/<name>')
def name_guess(name):
    genderize_response = requests.get(f"https://api.genderize.io?name={name}").json()
    gender = genderize_response['gender']

    agify_response = requests.get(f"https://api.agify.io?name={name}").json()
    age = agify_response['age']
    return render_template("guess_page.html", name=name, age=age, gender=gender)

@app.route('/blog')
def get_blog():
    response = requests.get("https://api.npoint.io/c790b4d5cab58020d391")
    data = response.json()
    return render_template('blog.html', all_posts=data)

if __name__ == "__main__":
    app.run(debug=True)


