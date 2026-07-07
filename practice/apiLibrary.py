import requests
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
data = response.json()

print("Status Code:", response.status_code)
print("User ID:", data["userId"])
print("Post ID:", data["id"])
print("Title:", data["title"])
print("Body:", data["body"])


# get all posts
response = requests.get("https://jsonplaceholder.typicode.com/posts")

posts = response.json()

print("Status Code:", response.status_code)
print("Total Posts:", len(posts))

print("\nFirst 5 Posts\n")

for post in posts[:5]:
    print(f"ID: {post['id']}")
    print(f"Title: {post['title']}")
    print("-")