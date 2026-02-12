# ☕ Coffee Machine

A digital simulation of a coffee vending machine that handles resources, coin processing, and different drink recipes. 
This project demonstrates how the same logic can be implemented using both Procedural and Object-Oriented Programming (OOP).

## 🛠️ Folder Structure & Versions
The repository includes two different architectures to show code evolution:

* **Without_OOP/**: The procedural version of the project using functions and global variables.
* **OOP Version**: Implementation using `main_oop.py`, `coffee_maker.py`, `menu.py`, and `money_machine.py`, where each component is treated as an independent object.

## ✨ Key Features
* **Resource Management:** Tracks water, milk, and coffee levels; alerts the user when resources are insufficient for a selection.
* **Coin Processing:** Accepts quarters, dimes, nickels, and pennies, calculates the total, and provides change if necessary.
* **Menu Selection:** Offers Espresso, Latte, and Cappuccino with specific ingredient requirements and pricing.
* **Admin Report:** Includes a hidden "report" command to check current resource levels and total profit.

## 🚀 How to Run

1. Open your terminal or command prompt.
2. Navigate to the `CoffeeMachine` directory.
3. To run the **OOP** version:
```bash
python main_oop.py
```
4. To run the **Procedural** version:
```bash
cd Without_OOP
python main.py
```