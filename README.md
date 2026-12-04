# lernkartei
Very simple command line based learning of tasks after Leitner system written in python.

## Purpose 
The idea of this python script is to support you to practise tasks (e.g. your piano pieces) after the Leitner system.
Each task has a name, level and due date.
If you pass your practise session, you can increase the level and due date and the item is hidden from the list until the current date reaches the due date. The time distance is defined in your strategy and increases with the level.
Items on the highest level are still repeated regularly (every 32 days with the default strategy), so you don't forget them over time.
If you fail, the item goes back to level 0 and is due immediately.

## Usage

Run 
`python3 lernkartei-cli.py <filename.txt>`
in a terminal while `filename.txt` is the file where your data is saved.
If the file does not exist yet, it is created when you add your first item.

In the main menu, type the number of a due item to practise it, or one of these commands:

| Command | Meaning |
|---|---|
| `:p` | show all items with their next due date |
| `:a` | add an item |
| `:r` | remove an item |
| `:z` | reset all items to level 0 |
| `:q` | quit |

Dates are saved as `YYYY-MM-DD`. Files written by older versions (`MM/DD/YY`) can still be read and are converted when saved.

## License and disclaimer
This is pure hobby project with the intention to learn python programming and create something actually useful.
This project is without any commercial interests released under the GNU GENERAL PUBLIC LICENSE Version 3.
No data is collected, no warranty.
Use at your own risk. 
