from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Lista početnih članaka
articles = [
    {"id": 1, "title": "Stari Egipat", "content": "Egipat je drevna civilizacija poznata po piramidama."},
    {"id": 2, "title": "Rimsko Carstvo", "content": "Rim je bio moćno carstvo koje je trajalo stoljećima."},
    {"id": 3, "title": "Srednji vijek", "content": "Srednji vijek je razdoblje od 5. do 15. stoljeća."}
]

# Naslovnica
@app.route("/")
def home():
    return render_template("index.html", articles=articles)

# Pojedinačni članak
@app.route("/article/<int:id>")
def article(id):
    for a in articles:
        if a["id"] == id:
            return render_template("article.html", article=a)
    return "Članak nije pronađen", 404

# Forma za dodavanje novog članka
@app.route("/new", methods=["GET", "POST"])
def new_article():
    if request.method == "POST":
        title = request.form.get("title")
        content = request.form.get("content")
        if title and content:
            new_id = max([a["id"] for a in articles]) + 1 if articles else 1
            articles.append({"id": new_id, "title": title, "content": content})
            return redirect(url_for("home"))
    return render_template("new_article.html")

if __name__ == "__main__":
    app.run(debug=True)
