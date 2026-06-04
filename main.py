# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
"""
Git Commands:

# to push:
1. git pull origin main (pull first before pushing, main is the name of the branch)
2. git add . (stage changes)
3. git commit -m 'message' (commit changes to local repository with a message)
    - To un-commit: git reset --soft HEAD~1 (HEAD and ~ specifies which commit to un-commit)
    - to un-commit and un-stage: git reset HEAD~1 
    - to un-commit and un-stage and delete the code that was staged and commited: git reset --hard HEAD~1
4. git push (push to remote repository)


"""