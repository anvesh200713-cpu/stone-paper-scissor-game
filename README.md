# stone-paper-scissor-gameStone - Paper - Scissor Game 
  Overview of the Project
This is a desktop-based Graphical User Interface (GUI) application for the classic Stone-Paper-
Scissor game. The application allows a single user to play against the computer. It features real-time score tracking, immediate result display, and simple controls to reset or exit the game. The game is built using Python and the Tkinter library.
Features
•	Interactive Gameplay: User can choose Stone, Paper, or Scissor via clickable buttons.
•	Smart Computer Opponent: The computer makes random choices for fair gameplay.  	Real-time Scoring: Tracks and displays the score for both the user and the computer continuously.
•	Result Display: Instantly shows who won the round or if it was a draw.
•	Game Controls: * Reset: Clears the score and restarts the game session.
•	Exit: Safely closes the application with a confirmation prompt.
•	User-Friendly Interface: Clean layout with clear fonts and non-resizable window for consistent view.
Technologies & Tools Used
 	Programming Language: Python 3.x
 	GUI Library: Tkinter (Standard Python interface to the Tcl/Tk GUI toolkit)
 	Modules Used: * random (for computer logic)   tkinter . messagebox (for alerts)
Steps to Install & Run the Project
Prerequisites
Make sure you have Python installed on your system. You can check this by running:
python - -version
Installation
1.	Clone or Download this repository to your local machine.
2.	Ensure the source code file (e.g., stone _ paper _ scissor . py ) is in your working directory.
3.	No external dependencies are required to install (Tkinter usually comes pre-installed with
Python).



Running the Game
Open your terminal or command prompt, navigate to the project folder, and run:
python stone-paper-scissor-game.py
  Instructions for Testing
To verify the game works as expected, follow these test cases:
1.	Win/Loss Logic:
 	Click Stone. If Computer picks Scissor, verify result says "You Win".
 	Click Paper. If Computer picks Scissor, verify result says "Computer Wins".
2.	Draw Logic:
 	Play until you and the computer pick the same object. Verify result says "It's a Draw!".
3.	Score Updates:
 	Win a few rounds and ensure the "You" score increases.
 	Lose a few rounds and ensure the "Computer" score increases.
4.	Reset Functionality:
 	Click the Reset button. Verify both scores return to 	and text labels reset to default.
5.	Exit Functionality:
 	Click Exit. Verify a popup asks "Do you really want to quit?" 
 	Click "No ll (Window should stay open).
 	Click "Yes" (Window should close)
