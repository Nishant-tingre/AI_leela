"""
Part 1: Basic GET Request
========================
Difficulty: Beginner

Learn: How to make a simple GET request and view the response.
We'll use JSONPlaceholder - a free fake API for testing.
"""

import requests


# Example 1: Fetch a Single Post


print("=== Example 1: Fetch Post #1 ===\n")

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)

print(f"URL: {url}")
print(f"Status Code: {response.status_code}")
print(f"Response Object: {response}")

print("\nPost Data:")
print(response.json())

print("\n" + "=" * 50 + "\n")



# Exercise 1: Fetch Post #5


print("=== Exercise 1: Fetch Post #5 ===\n")

url = "https://jsonplaceholder.typicode.com/posts/5"

response = requests.get(url)

print(f"URL: {url}")
print(f"Status Code: {response.status_code}")

print("\nPost Details:")

for key, value in response.json().items():
    print(f"{key}: {value}")

print("\n" + "=" * 50 + "\n")



# Exercise 2: Fetch All Users
# 

print("=== Exercise 2: Fetch All Users ===\n")

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

if response.status_code == 200:

    users = response.json()

    for user in users:
        print(f"User ID : {user['id']}")
        print(f"Name : {user['name']}")
        print(f"Username : {user['username']}")
        print(f"Email : {user['email']}")
        print("-" * 30)

else:
    print(f"Error: {response.status_code}")

print("\n" + "=" * 50 + "\n")



# Exercise 3: Fetch a Non-Existing Post
# ==========================================================

print("=== Exercise 3: Fetch Post #999 ===\n")

url = "https://jsonplaceholder.typicode.com/posts/999"

response = requests.get(url)

print(f"URL: {url}")
print(f"Status Code: {response.status_code}")
print(f"Response Object: {response}")

data = response.json()

print("\nResponse Data:")
print(data)

if not data:
    print("\nPost does not exist.")

print("\n" + "=" * 50)