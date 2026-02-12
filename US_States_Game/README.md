# 🗺️ US States Game

An interactive educational game that tests your geography knowledge by challenging you to name all 50 U.S. states on a map.

## 🎮 How to Play
1. A blank map of the United States will appear on the screen.
2. Type the name of a state in the pop-up input box.
3. **Success:** If the name is correct, the state's name will appear at its exact location on the map.
4. **Learning Mode:** If you get stuck, type **"Exit"** to quit. The game will automatically generate a file named `states_to_learn.csv` containing all the states you missed.

## ✨ Key Features
* **Visual Interface:** Built using the `turtle` graphics library to create an engaging, map-based experience.
* **Data-Driven:** Uses the `pandas` library to handle state names and their specific coordinates from a CSV file.
* **Progress Tracking:** The window title keeps a live count of how many states you've correctly identified (e.g., 12/50).

## 🚀 How to Run

1. Open your terminal or command prompt.
2. Navigate to the `US_States_Game` directory.
3. Run the following command:

```bash
python main.py
```