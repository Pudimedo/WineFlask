from flask import Flask, render_template, redirect, url_for, request, flash, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user

app = Flask(__name__)
app.secret_key = "wineflask_secret"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///wineflask.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

login_manager = LoginManager(app)
login_manager.login_view = "login"

class Usuario(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    senha = db.Column(db.String(100), nullable=False)

class Produto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    preco = db.Column(db.Float, nullable=False)
    descricao = db.Column(db.String(200), nullable=False)

@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(int(user_id))

# ---------------- Rotas ----------------

@app.route("/")
def index():
    return render_template("index.html")

# Usuários: cadastro/login/logout
@app.route("/cadastro", methods=["GET","POST"])
def cadastro():
    if request.method == "POST":
        nome = request.form["nome"]
        email = request.form["email"]
        senha = request.form["senha"]
        if Usuario.query.filter_by(email=email).first():
            flash("Email já cadastrado!", "danger")
            return redirect(url_for("cadastro"))
        novo_usuario = Usuario(nome=nome,email=email,senha=senha)
        db.session.add(novo_usuario)
        db.session.commit()
        flash("Usuário cadastrado com sucesso!", "success")
        return redirect(url_for("login"))
    return render_template("cadastro.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        senha = request.form["senha"]
        usuario = Usuario.query.filter_by(email=email, senha=senha).first()
        if usuario:
            login_user(usuario)
            flash("Login realizado com sucesso!", "success")
            return redirect(url_for("index"))
        else:
            flash("Email ou senha incorretos.", "danger")
    return render_template("login.html")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Você saiu da conta.", "info")
    return redirect(url_for("index"))

# Produtos
@app.route("/produtos")
def produtos():
    lista = Produto.query.all()
    return render_template("produtos.html", produtos=lista)

# ---------------- Carrinho ----------------
# Inicializar carrinho na sessão
def carrinho_session():
    if "carrinho" not in session:
        session["carrinho"] = []
    return session["carrinho"]

@app.route("/adicionar_carrinho/<int:produto_id>")
@login_required
def adicionar_carrinho(produto_id):
    carrinho = carrinho_session()
    if produto_id not in carrinho:
        carrinho.append(produto_id)
    session["carrinho"] = carrinho
    flash("Produto adicionado ao carrinho!", "success")
    return redirect(url_for("produtos"))

@app.route("/carrinho")
@login_required
def ver_carrinho():
    carrinho_ids = carrinho_session()
    produtos_carrinho = Produto.query.filter(Produto.id.in_(carrinho_ids)).all() if carrinho_ids else []
    total = sum(p.preco for p in produtos_carrinho)
    return render_template("carrinho.html", produtos=produtos_carrinho, total=total)

@app.route("/remover_carrinho/<int:produto_id>")
@login_required
def remover_carrinho(produto_id):
    carrinho = carrinho_session()
    if produto_id in carrinho:
        carrinho.remove(produto_id)
    session["carrinho"] = carrinho
    flash("Produto removido do carrinho.", "info")
    return redirect(url_for("ver_carrinho"))

# ---------------- Inicialização ----------------
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        # Produtos fixos
        if Produto.query.count() == 0:
            produtos_fixos = [
                Produto(nome="Vinho Tinto Reserva", preco=89.90, descricao="Vinho encorpado, ideal para carnes vermelhas."),
                Produto(nome="Vinho Branco Seco", preco=69.50, descricao="Refrescante, perfeito para frutos do mar."),
                Produto(nome="Espumante Brut", preco=119.00, descricao="Clássico para celebrações especiais."),
                Produto(nome="Rosé Suave", preco=59.90, descricao="Aromático, combina bem com pratos leves."),
            ]
            db.session.add_all(produtos_fixos)
            db.session.commit()
    app.run(debug=True)