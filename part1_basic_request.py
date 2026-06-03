"""
Part 1: Basic GET Request
=========================
Difficulty: Beginner

Learn: How to make a simple GET request and view the response.

We'll use JSONPlaceholder - a free fake API for testing.
"""

import requests

# Step 1: Define the API URL
url = "https://jsonplaceholder.typicode.com/posts/1"

# Step 2: Make a GET request
response = requests.get(url)

# Step 3: Print the response
print("=== Basic API Request ===\n")
print(f"URL: {url}")
print(f"Status Code: {response.status_code}")
print(f"\nResponse Data:")
print(response.json())
print("\n" + "-" * 20)

# Exercise 1
# change the url and fetch post number 5 
import requests
url = "https://jsonplaceholder.typicode.com/posts/5"
response = requests.get(url)
print(f"Response of url: {response}")
print(f"Status Code: {response.status_code}")
print(f"\n Response Done")
for key , value in response.json().items():
    print(f"{key} : {value}")

print("-" * 20 )
# Excercise 2 
import requests

# step 1 : Define the API
url = "https://jsonplaceholder.typicode.com/users"
print(f"Url:{url}")
#
response = requests.get(url)


# step 3 : Make a Get Requests 
print(f"Response of url : {response}")

print("=== ALL URL ===\n")
print(f"Status Code: {response.status_code}")

# convert to jason foramt 
users = response.json()
print(f"Json format of response: {users}")

# print Each User details 
for user in users:
    print(f"User ID: {user['id']}")
    print(f"Name: {user['name']}")
    print(f"Username : {user['username']}")
    print(f"Email: {user['email']}")
    print("-" * 20)



# --- EXERCISES ---
# Try these on your own:
#
# Exercise 1: Change the URL to fetch post number 5
#             Hint: Change /posts/1 to /posts/5
#
# Exercise 2: Fetch a list of all users
#             URL: https://jsonplaceholder.typicode.com/users
#
# Exercise 3: What happens if you fetch a post that doesn't exist?
#             Try: https://jsonplaceholder.typicode.com/posts/999
