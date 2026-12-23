from flask import Flask, abort, redirect, render_template, request, url_for


def create_app():
    app = Flask(__name__)
    tracks = [
        {"id": 1, "title": "Свет утра", "artist": "Линии", "genre": "Поп", "seconds": 205, "plays": 0},
        {"id": 2, "title": "Тихий берег", "artist": "Маяк", "genre": "Джаз", "seconds": 248, "plays": 0},
        {"id": 3, "title": "Дорога", "artist": "Линии", "genre": "Рок", "seconds": 191, "plays": 0},
    ]

    @app.template_filter("duration")
    def duration(seconds):
        minutes, rest = divmod(seconds, 60)
        return f"{minutes}:{rest:02d}"

    def find_track(track_id):
        for track in tracks:
            if track["id"] == track_id:
                return track
        abort(404)

    @app.route("/")
    def index():
        return render_template("playlist.html", heading="Плейлист", tracks=tracks)

    @app.route("/user/<username>")
    def user(username):
        return render_template("greeting.html", username=username)

    @app.route("/track/<int:track_id>")
    def track_detail(track_id):
        return render_template("track.html", track=find_track(track_id))

    @app.route("/track/<int:track_id>/play", methods=["POST"])
    def play(track_id):
        track = find_track(track_id)
        track["plays"] += 1
        return redirect(url_for("track_detail", track_id=track_id))

    @app.route("/genre/<genre>")
    def genre(genre):
        matches = [t for t in tracks if t["genre"].casefold() == genre.casefold()]
        return render_template("playlist.html", heading=f"Жанр: {genre}", tracks=matches)

    @app.route("/search")
    def search():
        query = request.args.get("q", "").strip()
        matches = [
            t for t in tracks
            if query.casefold() in t["title"].casefold()
            or query.casefold() in t["artist"].casefold()
        ]
        return render_template("playlist.html", heading=f"Поиск: {query}", tracks=matches)

    @app.route("/add", methods=["GET", "POST"])
    def add():
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            artist = request.form.get("artist", "").strip()
            genre = request.form.get("genre", "").strip()
            seconds = request.form.get("seconds", type=int)
            if not title or not artist or not genre or seconds is None or seconds <= 0:
                return render_template("add.html", error="Заполните поля и укажите длительность больше нуля."), 400
            track_id = max((t["id"] for t in tracks), default=0) + 1
            tracks.append({"id": track_id, "title": title, "artist": artist, "genre": genre, "seconds": seconds, "plays": 0})
            return redirect(url_for("track_detail", track_id=track_id))
        return render_template("add.html")

    return app


app = create_app()

if __name__ == "__main__":
    app.run()
