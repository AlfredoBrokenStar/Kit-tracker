from datetime import datetime, timezone

from flask import Flask, redirect, render_template, request, url_for

from database import db, init_db
from models import Kit

app = Flask(__name__)
app.secret_key = "kit-tracker-dev-key"
init_db(app)

STATUSES = ["Backlog", "In Progress", "Completed"]
GRADES = ["HG", "MG", "RG", "PG", "SD", "EG", "Other"]
SCALES = ["1/144", "1/100", "1/60", "1/48", "Non-scale", "Other"]


@app.route("/")
def index():
    total = Kit.query.count()
    backlog = Kit.query.filter_by(status="Backlog").count()
    in_progress = Kit.query.filter_by(status="In Progress").count()
    completed = Kit.query.filter_by(status="Completed").count()
    recent = Kit.query.order_by(Kit.date_added.desc()).limit(5).all()
    return render_template(
        "index.html",
        total=total,
        backlog=backlog,
        in_progress=in_progress,
        completed=completed,
        recent=recent,
    )


@app.route("/collection")
def collection():
    status_filter = request.args.get("status", "")
    grade_filter = request.args.get("grade", "")
    line_filter = request.args.get("line", "")

    query = Kit.query
    if status_filter:
        query = query.filter_by(status=status_filter)
    if grade_filter:
        query = query.filter_by(grade=grade_filter)
    if line_filter:
        query = query.filter(Kit.line.ilike(f"%{line_filter}%"))

    kits = query.order_by(Kit.date_added.desc()).all()
    return render_template(
        "collection.html",
        kits=kits,
        statuses=STATUSES,
        grades=GRADES,
        status_filter=status_filter,
        grade_filter=grade_filter,
        line_filter=line_filter,
    )


@app.route("/kit/add", methods=["GET", "POST"])
def add_kit():
    if request.method == "POST":
        kit = Kit(
            name=request.form["name"],
            brand=request.form.get("brand", ""),
            line=request.form.get("line", ""),
            grade=request.form.get("grade", ""),
            scale=request.form.get("scale", ""),
            status=request.form.get("status", "Backlog"),
            notes=request.form.get("notes", ""),
        )
        if kit.status == "Completed":
            kit.date_completed = datetime.now(timezone.utc)
        db.session.add(kit)
        db.session.commit()
        return redirect(url_for("collection"))
    return render_template(
        "kit_form.html",
        kit=None,
        statuses=STATUSES,
        grades=GRADES,
        scales=SCALES,
    )


@app.route("/kit/<int:kit_id>/edit", methods=["GET", "POST"])
def edit_kit(kit_id):
    kit = Kit.query.get_or_404(kit_id)
    if request.method == "POST":
        old_status = kit.status
        kit.name = request.form["name"]
        kit.brand = request.form.get("brand", "")
        kit.line = request.form.get("line", "")
        kit.grade = request.form.get("grade", "")
        kit.scale = request.form.get("scale", "")
        kit.status = request.form.get("status", kit.status)
        kit.notes = request.form.get("notes", "")
        if kit.status == "Completed" and old_status != "Completed":
            kit.date_completed = datetime.now(timezone.utc)
        elif kit.status != "Completed":
            kit.date_completed = None
        db.session.commit()
        return redirect(url_for("collection"))
    return render_template(
        "kit_form.html",
        kit=kit,
        statuses=STATUSES,
        grades=GRADES,
        scales=SCALES,
    )


@app.route("/kit/<int:kit_id>/delete", methods=["POST"])
def delete_kit(kit_id):
    kit = Kit.query.get_or_404(kit_id)
    db.session.delete(kit)
    db.session.commit()
    return redirect(url_for("collection"))


if __name__ == "__main__":
    app.run(debug=True)
