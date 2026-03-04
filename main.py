from services.post_service import *


while True:

    print("""
1 Create post
2 List posts
3 Get post
4 Update post
5 Delete post
0 Exit
""")

    choice = input("Choose: ")

    if choice == "1":
        title = input("Title: ")
        content = input("Content: ")
        create_post(title, content)

    elif choice == "2":
        list_posts()
    
    elif choice == "0":
        break

if __name__ == '__main__':
    pass