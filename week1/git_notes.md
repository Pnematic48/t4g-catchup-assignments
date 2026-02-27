
A git conflict occur when two or more developers working on a collaborated projects makes changes to the same file on different branches or one person deleted a file another was editing .Git can't decides which to keep and such conflicts are resolved manually
 
Git conflict are resolved firstly by 
1.Identifying the conflict
  When you run git merge or pull and a conflict occurs,git will stop the process and notify you of the exact files affected.
  You can run < git status > to see

2.Open the conflicted  file in your terminal on VS code ,git inserts markers to show you the difference
  It is mostly edited manually to choose the winner and resolve or vs code gives you shortcut to accept the current changes,
  or incoming changes or both changes.

3.stage and commit the resolution
  if the markers are gone and the file is saved ,git needs to know the conflit is resolved



               ETC/PASSWD ENTRY EXPLANATION
 eg :
     dev_alice:x:1004:1005::/home/dev_alice:/bin/bash 
    1. dev_alice = the username
    2. x =password is stored in etc/shadow
    3. 1004 = userID
    4. 1005 = groupID
    5. (empty) = comment field
    6. /home/dev_alice = home directory
    7. /bin/bash = default login shell


