# Stock Portfolio Tracker

A small command-line Python program that adds up the value of a stock portfolio. You type in stock names and share counts, and it prints a summary table with the total investment. It can also save that summary to a text file.

## Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Installation and Setup](#installation-and-setup)
- [How to Use](#how-to-use)
- [Example Output](#example-output)
- [Learning Outcomes](#learning-outcomes)
- [Future Improvements](#future-improvements)
- [Author](#author)

## Project Overview

If you hold shares in a few companies, working out the total value by hand means multiplying each quantity by its price and adding everything up. This program does that for you in the terminal.

Stock prices are stored in a dictionary at the top of the script. You enter a stock name and a quantity, the program multiplies them, and it keeps adding to a running total until you type `done`. Then it prints a table of everything you entered and the total investment.

The prices are fixed sample values, not live market data. The project was written as a beginner exercise to practise dictionaries, user input, loops, and basic file handling in one small, realistic program.

## Features

- **Built-in price list.** Five stocks are defined in a Python dictionary: AAPL ($180), TSLA ($250), GOOGL ($140), AMZN ($130) and MSFT ($330).
- **Multiple entries in one session.** The program keeps asking for stocks until you type `done`.
- **Case-insensitive names.** `aapl`, `Aapl` and `AAPL` are all accepted.
- **Value per entry.** After each valid entry, it shows the quantity, the stock and the calculated value (price × quantity).
- **Input checks.**
  - A stock name that is not in the price list is rejected with a message.
  - A quantity that is not a whole number is rejected.
  - A quantity of zero or less is rejected.
- **Portfolio summary table.** Shows each stock with its quantity, price and value, followed by the total investment.
- **Optional save to file.** At the end, you can choose to write the summary to `portfolio.txt`.

## Technologies Used

- **Python 3**, using only built-in features. There are no external libraries to install.

## Project Structure

```text
Stock-Portfolio-Tracker/
├── stock_tracker.py    # the program
├── README.md           # this file
└── portfolio.txt       # created only if you choose to save a summary
```

If you download the ZIP instead of cloning, the extracted folder name may differ slightly.

## Requirements

- Python 3.6 or newer. The script uses f-strings, which were introduced in Python 3.6.
- A terminal or command prompt.
- Git, only if you want to clone the repository. You can also download it as a ZIP file instead.

## Installation and Setup

1. **Get the project.** Either clone the repository:

   ```bash
   git clone https://github.com/MRohaabBaig/Stock-Portfolio-Tracker.git
   ```

   or click **Code → Download ZIP** on the GitHub page and extract the ZIP file.

2. **Open the project folder** in your terminal:

   ```bash
   cd Stock-Portfolio-Tracker
   ```

3. **Check that Python is installed:**

   ```bash
   python --version
   ```

   On macOS and Linux the command is often `python3`:

   ```bash
   python3 --version
   ```

   You should see something like `Python 3.12.3`. Any version from 3.6 up will work.

4. **Run the program:**

   ```bash
   python stock_tracker.py
   ```

   Use `python3 stock_tracker.py` if that is the command that worked in step 3.

## How to Use

1. Start the program. It prints the list of available stocks.
2. At the `Stock name:` prompt, type a stock from the list, for example `AAPL`.
3. At the `Quantity:` prompt, type how many shares you hold, as a whole number, for example `30`.
4. The program prints the value of that entry, for example `Added 30 x AAPL = $5400`.
5. Repeat steps 2 to 4 for as many stocks as you like.
6. When you are done, type `done` at the `Stock name:` prompt.
7. The program prints the portfolio summary table and the total investment.
8. It asks `Save this to a file? (y/n)`. Type `y` to write the summary to `portfolio.txt`. Any other answer skips saving.

A few things to know:

- If you type a stock that is not in the list, the program tells you and asks again. It does not ask for a quantity.
- If you enter an invalid quantity, you go back to the `Stock name:` prompt and need to enter the stock again.
- If you enter the same stock twice, the two entries appear as separate rows in the summary. They are both counted in the total.
- If you type `done` without adding any stocks, the program prints `No stocks entered. Nothing to calculate.` and stops without offering to save.
- `portfolio.txt` is created in the folder you ran the command from. If a file with that name already exists, it is overwritten.

## Example Output

This run enters 30 shares of AAPL and 15 shares of TSLA, using the prices defined in the script. Values after the prompts are what the user typed.

```text
=== Stock Portfolio Tracker ===
Available stocks: AAPL, TSLA, GOOGL, AMZN, MSFT
Type 'done' as the stock name when you're finished.

Stock name: AAPL
Quantity: 30
  Added 30 x AAPL = $5400

Stock name: tsla
Quantity: 15
  Added 15 x TSLA = $3750

Stock name: done

--- Portfolio Summary ---
Stock      Qty     Price       Value
AAPL        30       180        5400
TSLA        15       250        3750
------------------------------------
Total investment:       $9150

Save this to a file? (y/n): y
Saved to portfolio.txt
```

The calculations behind it:

| Stock | Quantity | Price | Value |
|-------|----------|-------|-------|
| AAPL  | 30       | $180  | 30 × 180 = $5,400 |
| TSLA  | 15       | $250  | 15 × 250 = $3,750 |
| **Total** | | | **$9,150** |

The saved `portfolio.txt` for this run contains:

```text
Stock Portfolio Summary
-----------------------
AAPL: 30 x $180 = $5400
TSLA: 15 x $250 = $3750

Total investment: $9150
```

## Learning Outcomes

Writing this program practises these Python concepts:

- **Dictionaries:** storing stock names and prices as key-value pairs, and checking whether a key exists with `in`.
- **Lists and tuples:** each entry is saved as a tuple and added to a list, then unpacked when the summary is printed.
- **User input:** reading text with `input()` and cleaning it with `.strip()` and `.upper()`.
- **Loops:** a `while True` loop for repeated input, a `for` loop for printing the summary, and `break` and `continue` to control the flow.
- **Conditional statements:** `if` checks for `done`, unknown stocks, and invalid quantities.
- **Error handling:** `try` and `except ValueError` to catch quantities that are not numbers.
- **Basic arithmetic:** multiplying price by quantity and keeping a running total.
- **String formatting:** f-strings with alignment, such as `{name:<8}` and `{value:>12}`, to line up the table.
- **File handling:** writing text to a file using `with open(...)`.

## Future Improvements

These are ideas for later versions. None of them exist in the current code.

- Combine repeated entries of the same stock into a single row.
- Add a CSV export option so the summary opens in a spreadsheet.
- Load prices from a separate file so they can be changed without editing the script.
- Fetch live prices from a market data API.
- Let the user add new stocks and prices while the program is running.
- Add thousands separators and two decimal places to the money amounts.
- Add automated tests for the calculation and input checks.

## Author

**Muhammad Ruhaab Baig**

- GitHub: [@MRohaabBaig](https://github.com/MRohaabBaig)
- LinkedIn: [your-linkedin-profile](https://www.linkedin.com/in/your-linkedin-profile)
