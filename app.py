import requests
from numpy import random
from flask import Flask, render_template

app = Flask(__name__)
URL = "https://jsonplaceholder.typicode.com/posts"

@app.route('/')
def index():
    # The Index page (Home)
    return render_template('index.html')

@app.route('/posts')
def show_posts():
    random_posts = []
    response = requests.get(URL)
    
    if response.status_code == 200:
        all_posts = response.json()
        for _ in range(5):
            x = random.randint(len(all_posts))
            random_posts.append(all_posts[x])
            
    # Send the list of 5 random posts to the webpage
    return render_template('posts.html', posts=random_posts)

if __name__ == '__main__':
    app.run(debug=True)
