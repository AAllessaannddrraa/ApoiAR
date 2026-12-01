from flask import render_template, redirect, url_for, request, flash
from .models import db, User
from . import create_app

app = create_app()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        # Processar o formulário de registro
        pass
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # Processar o formulário de login
        pass
    return render_template("login.html")
