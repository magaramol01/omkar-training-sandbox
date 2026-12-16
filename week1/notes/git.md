# Week 1 - Git Fundamentals



## 1. What is Git?

Git is a opensource tool that helps you track and maintain different versions of your files, it allows you to make commits, make branches then merge them to the main. you can go back and check previous versions of the files and etc.

## 2. Shell Fundamentals

shell commands let you move through your computer without having to use your mouse. 

cd - go in a folder/ directory 

ls - list files in a folder / directory 

pwd - shows where you are currently, your current directory

grep - grep "xxxx" filename - this searches the file for xxxx which you mentioned in the ""

cat - used to read a file in a terminal - cat xxxx <- file name.

find - find . -name "*Omkar" - finds all files that end with Omkar, basically helps find files based on some filters

pipes - | this allows you to use 2 commands at once for example (ls | grep "omkar") basically what happens here is that first it lists all files then the those values are the input for the grep "omkar" command so it lists all files that have the word omkar in it.


redirection  > when you you use redicretion it puts the output of a  command into a file, for example 

ls > list.txt this will replace what ever value is in the file with the value of ls 

and 

ls >> list.txt this will just put the outut of ls at the end of the txt file. 

environment variables are variables which are used by your code while running which you don't want to be hard coded into the code directly since they could be a sensitive or secret foro example passwords or api keys, they are usually stored in a .env file which have all the important and sensitive keys and passwords, which is later put in a git ignore file.




## 3. Git Configuration

Git configuration is where you initially put your user name and email so git can identify you with your name and email when ever you make a commit, or anything for your commit history.

## 4. Branches

branch is a light weight pointer you can make when you want to work on a new independent part of code, you can point it to commits and hwen you are ready to add the new feature or part of code you can merge it to main, or rebase it.

## 5. Commits and Staging

when you are usign git there are 3 stages, development, staging and pushing. developemnt is when you are working on a branch ( like writing code ) , staging is basically picking what all files you want to push to the repo and commit. Usually what you do in this stage it use git add or gitignore, git add basically adds files to teh staging and then git ignore removes them from the stagging when you are done with that then you do git commit, it then gets added to the history. 


## 6. Merge vs Rebase

      merge                    rebase  c1
 
        c0                         c0
        |                           |
       / \                         / \
    c1      c2                    c1   c2
      \    /                         c0
                                      |
         main                         c1
                                      |
                                    c2'
                                    





## 7. HEAD and Relative References

    Head is a pointer which is pointing at the commmit that you are on, lets say you use git switch --detach bugfix, then lets say you are currently at main then you would move head to the branch bug fix.

    relative references, suppose you are bug fixes we can you the branch bugfix since we are there or main as relative points to move to different commits, for example we do git switch main^ (this will take us to the commit right before main) or if we do git switch main~4 it will take us to 4 commites before main. 


## 8. Undoing Changes

git reset 

git reset --soft HEAD~1 - moevs the head back by 1 and keeps the changes in the staging area.

git reset --hard HEAD~1 - moves the head back by 1 and gets rid of all changes from staging area

git revert - when you use git revert it does not go back one head or anything, it creates a new commit but the new commit has the changes and data from the previous commit eg 

a1 -> a2 -> (git revert HEAD) -> a1`


## 9. Git Ignore and Secrets

git ignore is used to remove files from being entered into the staging area for example, we have an env file this has all our api keys which you do not want to share with anyone, espicially not on your git hub, and files like venv like your pythong environment files whicha re not needed. So you used the .gitignore file what ever rules you put in their, it will ignore those file swhen you do git add . and add all files into the staging are to push. 

but it only works on new files, for example if you have already committed a .env file then if you put it in the .gitignore file it will still track the history of it and etc. so you have to do git rm -cached .env



## 10. Useful Commands

git restore --staged  xxxx (this removes files from the stagging area that you do not want to commit )

git restore xxx if you have some files in your working directory it will remove the uncommitted changes. 

git commit -m "asfasfa" - this allows you to commit and put some note along with your commit

git branch bugfix  - creates a branch called bugfix

git switch bugfix - this moves the * to the bugfix branch, basically you are here now 

git rebase a, if im on branch b then i do this command they are parallel, then it will become a -> b 

git cherry pick x y z - when I do this then and for example we had 1 -> 2* we will get 1 -> 2 -> x` -> y` -> z` 

git status - this shows whats happening right now, forexample if you added some files it will show you what files are staged.

git branch -f main - brings the main pointer to which eve branch you currently are at. 

git stash - suppose you are working on a file and then you immediately stop and work on anothe rbranch you can stash your current changes using stash, then when you do stash pop after you are back to the same branch the changes are changed back adn then the value in the stash it removed, if you do stash apply then the changes are put back and the stash value is not removed. 

stash list - shows whats stashed 

git diff --staged - shows all the changed lines, red means removed and green means added. 

git show - shows all information about a commit 

git log - shows all information of commit history 
