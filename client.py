
import requests
import csv

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()[:10]

    for post in data:
        print(post["title"])

    with open("posts.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "title", "body"])
        for post in data:
            writer.writerow([post["id"], post["title"], post["body"]])
else:
    print("Помилка запиту")
