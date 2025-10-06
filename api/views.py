import sqlite3
from django.http import HttpResponse
import json

def book_api(request):
    conn = sqlite3.connect("db.sqlite3")
    cursor = conn.cursor()

 
    cursor.execute("SELECT title, author FROM test_app_book")
    rows = cursor.fetchall()

    data = []
    for title, author in rows:
        data.append({"title": title, "author": author})

    conn.close()
    json_data = json.dumps(data)
    return HttpResponse(json_data, content_type="application/json")
