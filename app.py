from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# -----------------------------
# Dummy Users
# -----------------------------
users = [
    {
        "id": 1,
        "username": "huzaifa",
        "name": "Huzaifa Ejaz",
        "followers": 1240,
        "following": 310,
        "posts": 6,
        "bio": "Python Developer | Flask Learner 🚀"
    }
]

# -----------------------------
# Dummy Posts
# -----------------------------
posts = [
    {
        "id": 1,
        "user": "huzaifa",
        "caption": "Welcome to HuzaGram ❤️",
        "image": "https://picsum.photos/600/500?random=1",
        "likes": 120,
        "liked": False
    },
    {
        "id": 2,
        "user": "huzaifa1",
        "caption": "Learning Flask is fun 😍",
        "image": "https://picsum.photos/600/500?random=2",
        "likes": 95,
        "liked": False
    },
    {
        "id": 3,
        "user": "huzaifa2",
        "caption": "Coding all night 💻",
        "image": "https://picsum.photos/600/500?random=3",
        "likes": 210,
        "liked": False
    },
    {
        "id": 4,
        "user": "huzaifa3",
        "caption": "Beautiful sunset 🌇",
        "image": "https://picsum.photos/600/500?random=4",
        "likes": 80,
        "liked": False
    },
    {
        "id": 5,
        "user": "huzaifa4",
        "caption": "Python + HTML + CSS ❤️",
        "image": "https://picsum.photos/600/500?random=5",
        "likes": 340,
        "liked": False
    }
]

# -----------------------------
# Home
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html", posts=posts)

# -----------------------------
# Profile
# -----------------------------
@app.route("/profile")
def profile():
    return render_template("profile.html", user=users[0], posts=posts)

# -----------------------------
# Search
# -----------------------------
@app.route("/search")
def search():

    query = request.args.get("q", "").lower()

    result = []

    usernames = [
        "huzaifa",
        "huzaifa1",
        "huzaifa2",
        "huzaifa3",
        "huzaifa4",
        "huzaifa5",
        "huzaifa6",
        "huzaifa7",
        "huzaifa8",
        "huzaifa9"
    ]

    for name in usernames:
        if query in name:
            result.append(name)

    return jsonify(result)

# -----------------------------
# Like Button
# -----------------------------
@app.route("/like/<int:id>", methods=["POST"])
def like(id):

    for post in posts:

        if post["id"] == id:

            if post["liked"]:

                post["likes"] -= 1
                post["liked"] = False

            else:

                post["likes"] += 1
                post["liked"] = True

            return jsonify({
                "likes": post["likes"],
                "liked": post["liked"]
            })

    return jsonify({"error": "Post not found"})

# -----------------------------
# Notifications
# -----------------------------
@app.route("/notifications")
def notifications():

    notifications = [
        "❤️ huzaifa1 liked your photo",
        "💬 huzaifa2 commented",
        "👤 huzaifa3 followed you",
        "📷 huzaifa uploaded a post"
    ]

    return render_template(
        "notifications.html",
        notifications=notifications
    )

# -----------------------------
# Messages
# -----------------------------
@app.route("/messages")
def messages():

    chats = [
        {"user": "huzaifa1", "message": "Hello!"},
        {"user": "huzaifa2", "message": "How are you?"},
        {"user": "huzaifa3", "message": "Let's code."},
        {"user": "huzaifa4", "message": "Good Morning!"}
    ]

    return render_template(
        "messages.html",
        chats=chats
    )

# -----------------------------
# Settings
# -----------------------------
@app.route("/settings")
def settings():
    return render_template("settings.html")

# -----------------------------
# Login
# -----------------------------
@app.route("/login")
def login():
    return render_template("login.html")

# -----------------------------
# Run
# -----------------------------
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)