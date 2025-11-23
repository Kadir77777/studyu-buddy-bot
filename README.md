# Study Buddy Bot (Solo MVP)

A simple Discord study helper bot built with **discord.py**.  
MVP features:
- Connects to Discord using a token stored in `.env`
- **3 commands**: `!ping`, `!quote`, `!usercount`
- External data integration via the **Quotable API** (with a local file fallback)
- Basic logging and error handling

---

## 1. Project Structure

```
study-buddy-bot/
├─ bot.py
├─ requirements.txt
├─ .env.example
├─ data/
│  └─ quotes.json
├─ logs/
│  └─ bot.log   (auto-created when you run)
└─ screenshots/
   └─ (your assignment screenshots)
```

---

## 2. Setup

### 2.1 Install dependencies
Open PowerShell / Terminal in the project folder:

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

### 2.2 Create your `.env`
Copy `.env.example` to `.env` and paste your token:

```env
DISCORD_TOKEN=YOUR_DISCORD_BOT_TOKEN_HERE
```

⚠️ Never commit `.env` to GitHub.

---

## 3. Enable Intents (Discord Developer Portal)

Go to: **Discord Developer Portal → Your App → Bot → Privileged Gateway Intents**

Turn ON:
- ✅ Presence Intent (optional but ok)
- ✅ Server Members Intent (optional but ok)
- ✅ **Message Content Intent (required)**

Save changes.

---

## 4. Run the Bot

```bash
python bot.py
```

If you see:
- `Starting bot...`
- `Shard ID None has connected to Gateway`

…then your bot is running.

---

## 5. Commands (MVP)

Use these in your Discord server channel:

### `!ping`
Checks if the bot is alive.

**Example**
User: `!ping`  
Bot: `pong ✅`

### `!quote`
Fetches a motivational quote from the **Quotable API**.  
If the API fails, it returns a random quote from `data/quotes.json`.

**Example**
User: `!quote`  
Bot: `“Success is the sum of small efforts repeated day in and day out.” — Robert Collier`

### `!usercount`
Shows how many members are in the current server.

**Example**
User: `!usercount`  
Bot: `This server has 1 members.`

---

## 6. Logging & Error Handling

- Every command call is logged to console and `logs/bot.log`
- If a user types a bad command or the API fails, the bot replies with a helpful message instead of crashing

---

## 7. Updated Flow Diagram (MVP)

```mermaid
flowchart TD
    A[User types command in Discord] --> B{Bot receives message}
    B -->|!ping| C[Reply: pong]
    B -->|!quote| D[Call Quotable API]
    D -->|Success| E[Send API quote]
    D -->|Fail| F[Load local quotes.json]
    F --> G[Send local quote]
    B -->|!usercount| H[Count members]
    H --> I[Send count]
    B -->|Unknown command| J[on_command_error]
    J --> K[Send friendly error]
    C --> L[Log usage]
    E --> L
    G --> L
    I --> L
    K --> L
```

---

## 8. Screenshots for Submission

Your screenshots are in `/screenshots/` and should show:

1. **PowerShell running bot successfully** (no errors)
2. **Developer Portal intents enabled**
3. **Bot permissions (Send Messages, Embed Links, Read Message History, etc.)**
4. **Discord proof of 2 working commands** (`!ping` and `!quote`)
5. **External API feature** working or fallback message

---

## 9. GitHub Deliverables Checklist

- [x] `bot.py`
- [x] `requirements.txt`
- [x] `.env.example`
- [x] `README.md` (this file)
- [x] Flow diagram (mermaid embedded above)
- [x] Screenshots folder

---

### Author
Kadir Hadi
