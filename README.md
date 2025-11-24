# Stone - Paper - Scissor Game 🪨📄✂️

## 📖 Project Quick Look
This is a simple, desktop-based **Stone-Paper-Scissor** game built with a Graphical User Interface (GUI). You play solo against the computer. The app keeps a running tab on the scores, tells you the result of each round immediately, and has easy controls for starting over or quitting. I built this using **Python** and the **Tkinter** library.

---

## ✨ What It Can Do
* **Easy Interaction:** You pick your move (Stone, Paper, or Scissor) using clearly labeled buttons.
* **Fair Play:** The computer's choice is completely random, so no cheating!
* **Live Scoreboard:** The score for both you and the computer is updated and displayed right as you play.
* **Instant Results:** You'll know right away if you won, lost, or if it was a draw.
* **Game Controls:**
    * **Reset:** This button zeroes out the score and gets you ready for a fresh start.
    * **Exit:** Closes the application, and it even asks you to confirm first.

---

## 🛠️ Tech Stack & Dependencies
* **Language:** Python 3.x
* **Primary Tool:** Tkinter (It's Python's built-in GUI toolkit)
* **Modules:** I used the standard Python `random` module for the computer's moves and `tkinter.messagebox` for things like the exit prompt.

---

## 🚀 How to Get It Running

1.  **Do you have Python?** Make sure Python is installed on your machine. You can check quickly in your terminal:
    ```bash
    python --version
    ```
2.  **Grab the File:** Download the main file, which should be named `stone_paper_scissor.py`, to a folder on your computer.
3.  **Launch the Game:** Open your terminal or command prompt, navigate to the folder where you saved the file, and run this command:
    ```bash
    python stone_paper_scissor.py
    ```
    The game window should pop right up!

---

## 🧪 Testing the Game (Quick Test Guide)

Before assuming everything works perfectly, here's what to check:

1.  **Check Wins/Losses:** Play a few rounds to make sure the win logic is correct (e.g., if you choose **Stone** and the computer chooses **Scissor**, the result *must* display "You Win").
2.  **Test Draws:** Force a couple of draws. The result display should clearly state, **"It's a Draw!"**.
3.  **Verify the Score:** After a win or loss, confirm the correct player's score increments by one.
4.  **Try the Reset:** Click the **"Reset"** button and ensure both scores immediately go back to **0**.
5.  **Test the Exit:** Click **"Exit"** and make sure the confirmation box appears before the application closes.
