

# using the merge on a thorw away brnach as well used below 

PS D:\omkar-training-sandbox\git-practice> git practice2
git: 'practice2' is not a git command. See 'git --help'.
PS D:\omkar-training-sandbox\git-practice> git switch practice2
Switched to branch 'practice2'
PS D:\omkar-training-sandbox\git-practice> git add practice2.txt
PS D:\omkar-training-sandbox\git-practice> git status
On branch practice2
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        new file:   practice2.txt

PS D:\omkar-training-sandbox\git-practice> git branch
  main
  practice
* practice2
  week1/git-basics
  week1/git-collaboration
PS D:\omkar-training-sandbox\git-practice> git commit
Aborting commit due to empty commit message.
PS D:\omkar-training-sandbox\git-practice> git branch
  main
  practice
* practice2
  week1/git-basics
  week1/git-collaboration
PS D:\omkar-training-sandbox\git-practice> git merge practice
Updating 59a5022..533fbbd
Fast-forward
 git-practice/practice1.txt | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 git-practice/practice1.txt
PS D:\omkar-training-sandbox\git-practice> git branch
  main
  practice
* practice2
  week1/git-basics
  week1/git-collaboration
PS D:\omkar-training-sandbox\git-practice> git status
On branch practice2
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        new file:   practice2.txt

PS D:\omkar-training-sandbox\git-practice> git commit
Aborting commit due to empty commit message.
PS D:\omkar-training-sandbox\git-practice> git status
On branch practice2
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        new file:   practice2.txt

PS D:\omkar-training-sandbox\git-practice> git commit -m "merged files "
[practice2 621b7ce] merged files
 1 file changed, 1 insertion(+)
 create mode 100644 git-practice/practice2.txt
PS D:\omkar-training-sandbox\git-practice> git status
On branch practice2
nothing to commit, working tree clean
PS D:\omkar-training-sandbox\git-practice> ^C
PS D:\omkar-training-sandbox\git-practice> git log --oneline --graph --decorate -n 5
* 621b7ce (HEAD -> practice2) merged files
* 533fbbd (practice) $env:Path += ";C:\Users\omkar\AppData\Local\Programs\Git\cmda
* 59a5022 (origin/main, origin/HEAD, week1/git-collaboration, main) docs: add AI usage rule to README
* 2861c3b docs: schedule plan from 21 Dec with Monday weekly reviews
* 264d0eb docs: expand to 4-week plan starting with Git and Docker




# git rebase with 2 files 

S D:\omkar-training-sandbox\git-practice> git add practice.txt
fatal: pathspec 'practice.txt' did not match any files
PS D:\omkar-training-sandbox\git-practice> git add practice3.txt
PS D:\omkar-training-sandbox\git-practice> git status
On branch practice2
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        new file:   practice3.txt

PS D:\omkar-training-sandbox\git-practice> git commit
[practice2 921f6f8] practic3 before rebase
 1 file changed, 1 insertion(+)
 create mode 100644 git-practice/practice3.txt
PS D:\omkar-training-sandbox\git-practice> git switch practice2
Already on 'practice2'
PS D:\omkar-training-sandbox\git-practice> git switch practice3
Switched to branch 'practice3'
PS D:\omkar-training-sandbox\git-practice> git branch
  main
  practice2
* practice3
  week1/git-basics
  week1/git-collaboration
PS D:\omkar-training-sandbox\git-practice> git add practice4.txt
PS D:\omkar-training-sandbox\git-practice> git status
On branch practice3
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        new file:   practice4.txt

PS D:\omkar-training-sandbox\git-practice> git commit
[practice3 ba345cc] second rebase file for second branch for rebase
 1 file changed, 1 insertion(+)
 create mode 100644 git-practice/practice4.txt
PS D:\omkar-training-sandbox\git-practice> git status
On branch practice3
nothing to commit, working tree clean
PS D:\omkar-training-sandbox\git-practice> git branch
  main
  practice2
* practice3
  week1/git-basics
  week1/git-collaboration
PS D:\omkar-training-sandbox\git-practice> git rebase practice2
Successfully rebased and updated refs/heads/practice3.
PS D:\omkar-training-sandbox\git-practice> 


# what is the differece ?

rebase is a more clean way to represent and order the commits, it makes the commits linear even though they were worked on parallelly, for example


      a 
    /   \ 
    c    d

if we do git rebase c while head is pointing to d then we will get something like  a -> c -> d'

on the other hand merge allows you to just combine the 2 parallel branches into a commmit and it is not in a linear form for example

       a
    /   \
    c     d

    if we have our head on d then we type git merge c then we get something like this 


            a 

        /     \  
        c      d
          \    |
               e   











