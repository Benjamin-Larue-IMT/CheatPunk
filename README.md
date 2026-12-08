[Set-up]
Before launching the CheatPunk frontend, you have to display the page in the left half of the screen. Also, some keyboard commands used to performs the functions are not suitable with every browser (like Microsoft Edge). Then it is better to open JetPunk on Google Chrome or Firefox.
pyinstaller --noconsole --onefile --icon="CheatPunk_icon.ico" --add-data "backend;backend" CheatPunk.py

[Frontend]
The frontend page consists in buttons above and a blank square below. A button is green-colored if the associated function is available for the current state, and red-colored otherwise. When the function associated with a button is processing, the button is yellow-colored and it is advised not to touch anything while it is yellow. The input is managed by the left-side buttons and the output by the right-side buttons :
1) Input buttons :
- "get page code" button : allows the app to collect the necessary data of the quiz
- "get (type) answers" buttons : create answers list from the collected data, accordingly to the type of quiz/minigame/puzzle 
2) Output buttons :
- "begin clicking answers" : allows the app to take the control of the mouse and the keyboard to launch the quiz and enter the first 100 answers
- "continue clicking answers" : allows the app to enter the 100 next answers ; note that if every answer have been entered with the latest use of that button, then the app will reboot so that the next use of the button makes the app click on the first 100 answers 
- "print part of answers" : print lines of the answers list 20 by 20, and reboots if every answers was printed
- "begin writing answers" and "continue writing answers" : same as "(mode) clicking answers" buttons but for writing answers 

[Notes]
- CheatPunk cannot deal with a few quiz ; just copy the link of such quiz on another page, launch and instantly give up there and eventually collect manually the answers.
- Sometimes the "get code page" function does not work at the first time. You can see that when you try to click on the other buttons then. If that happens you just need to click on the "get code page" button again.
- For quiz with hundreds or thousands of answers, the app can easily lag ; to prevent that, it is advised to click somewhere outside both internet window and frontend window and to wait a bit before clicking on "continue clicking answers" button.
- Sometimes for textual quiz every answers has been written but there are still some blanks due to conflicts of typeins. Some of them will be printed on the app screen. You can either continue to click on the "continue writing answers" button, or to copy the link to another page, launch and instantly give up the quiz there and eventually collecting the missing answers you need to finish the first-launched quiz.
- If you think that answers from another quiz fit more with the current quiz that its actual answers, you can go to the other quiz page, click on "get page code" button there and then go back to the first quiz page to click on the other buttons.