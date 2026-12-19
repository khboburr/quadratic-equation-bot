# Quadratic Equation Bot

A Telegram bot that solves quadratic equations, ax² + bx + c = 0. I built it in 2021, in high school.

## What it does

Send the coefficients:

```
a = 1, b = -3, c = 2   →   x1 = 2, x2 = 1
a = 2, b = 1, c = -1   →   x1 = 0.5, x2 = -1
a = 3, b = -1, c = 0   →   x1 = 1/3, x2 = 0
a = 1, b = -1, c = -1  →   x1 = (1 + √5) / 2 ≈ 1.6180, x2 = (1 - √5) / 2 ≈ -0.6180
a = 1, b = 0, c = 1    →   Bu kvadrat tenglama yechimga ega emas (no real roots)
```

- The answers are exact: integers, decimals or fractions. When the discriminant isn't a perfect square, the bot shows the root with √ and a decimal value.
- Decimal coefficients work.
- If `a = 0`, the bot solves the linear equation instead.

## 2026 cleanup

- **Rewrote the solver with Python's `Fraction`** so answers are exact. In 2021 I formatted floats by counting digits after the decimal point, which was fragile.
- **Fixed crashes:** after replying "wrong format" the old code kept calculating with missing values, and `a = 0` divided by zero.
- **Users are stored in SQLite** instead of a text file that grew with every `/start`. The admin "Show users" button had also crashed, because it sent a Python list instead of text.
- **Updated** to python-telegram-bot v22, with the token in a `.env` file, and added tests.

## Run it yourself

Requires Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # add your bot token from @BotFather and your Telegram ID
python bot.py
```

Run the tests with `pip install -r requirements-dev.txt` and then `pytest`.

## Admin panel

As the owner (`ADMIN_ID` in `.env`), I get extra buttons in a private chat with the bot:

- **Statistics:** how many users use the bot
- **Show users:** the full list
- **Broadcast:** `rbt <text>` sends a message to everyone. Photos, videos and audio work too, with the captions `rbr`, `rbv` or `rba`. The bot shows a preview first, with **Jo'natish** (send) and **Bekor qilish** (cancel) buttons.

## Author

Bobur Khamzaev · Telegram [@bobur_khamzayev](https://t.me/bobur_khamzayev) · MIT License
