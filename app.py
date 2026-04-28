from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os

# ----------------------------
# APP CONFIG
# ----------------------------
app = Flask(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'petwell.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ============================
# MODELS (WRITE HERE 👇)
# ============================

class Pet(db.Model):
    __tablename__ = 'pet'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    image = db.Column(db.String(200))
    status = db.Column(db.String(50), default='Available')

    def __repr__(self):
        return f"<Pet {self.name}>"

# ============================
# ROUTES (WRITE AFTER MODELS)
# ============================

@app.route('/')
def home():
    pets = Pet.query.all()
    return render_template('index.html', pets=pets)


@app.route('/add', methods=['GET', 'POST'])
def add_pet():
    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        image = request.form['image']

        pet = Pet(
            name=name,
            price=price,
            image=image
        )

        db.session.add(pet)
        db.session.commit()

        return redirect(url_for('home'))

    return render_template('add_pet.html')


# ----------------------------
# CREATE TABLES & RUN
# ----------------------------
if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)
