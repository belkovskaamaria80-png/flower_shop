from app import create_app, db

app = create_app()

with app.app_context():
    db.create_all()  # создаёт таблицы, если их нет
    print("База данных готова и таблицы созданы!")

if __name__ == "__main__":
    app.run(debug=True)
