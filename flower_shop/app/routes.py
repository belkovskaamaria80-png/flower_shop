from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app import db
from app.models import Flower

main = Blueprint('main', __name__)

@main.route('/')
def home():
    return render_template('home.html')

@main.route('/about')
def about():
    return render_template('about.html')

@main.route('/shop')
def shop():
    flowers = Flower.query.all()
    return render_template('shop.html', flowers=flowers)

@main.route('/contact')
def contact():
    return render_template('contact.html')

@main.route('/admin', methods=['GET', 'POST'])
@login_required
def admin():
    flowers = Flower.query.all()
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        price = request.form.get('price')
        image = request.form.get('image')
        if name and price:
            flower = Flower(name=name, description=description, price=float(price), image=image)
            db.session.add(flower)
            db.session.commit()
            flash("Цветок добавлен", "success")
            return redirect(url_for('main.admin'))
        else:
            flash("Заполните все поля", "danger")
    return render_template('admin.html', flowers=flowers)

@main.route('/delete/<int:id>')
@login_required
def delete_flower(id):
    flower = Flower.query.get_or_404(id)
    db.session.delete(flower)
    db.session.commit()
    flash("Цветок удалён", "success")
    return redirect(url_for('main.admin'))
