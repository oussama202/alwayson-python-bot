# AlwaysOn Python Bot

A small Python bot that runs automatically through GitHub Actions on a schedule.

## What it does

- Runs approximately every 15 minutes.
- Can also be started manually from the Actions tab.
- Writes useful logs to the GitHub Actions run.
- Optionally checks a URL and retries if the check fails.
- Uses Python 3.12 and only the standard library.

> **Important:** GitHub Actions is a scheduled job runner, not a permanent 24/7 server.
> Each run starts the bot, performs its task, and exits. Scheduled starts can be delayed.
> This is suitable for periodic monitoring, not continuous WebSocket connections or bots
> that must react instantly. For a genuinely persistent process, deploy to an always-on
> VPS or a hosting service that supports persistent workers.

## 1. Create the GitHub repository

1. Sign in at https://github.com.
2. Click **New repository**.
3. Name it `alwayson-python-bot`.
4. Choose Public or Private. Public repositories have different Actions usage treatment;
   check GitHub's current billing documentation before choosing based on cost.
5. Create the repository.

## 2. Upload these files

Upload the contents of this project while keeping the folder structure, especially:

- `.github/workflows/bot.yml`
- `bot/main.py`
- `bot/__init__.py`
- `tests/test_bot.py`
- `requirements.txt`
- `README.md`

You can upload through **Add file → Upload files**, or use Git from your computer:

```bash
git clone https://github.com/YOUR_USERNAME/alwayson-python-bot.git
cd alwayson-python-bot
```

Copy the project files into that folder, then run:

```bash
git add .
git commit -m "Add scheduled Python bot"
git push
```

## 3. Enable Actions

1. Open your repository on GitHub.
2. Select **Actions**.
3. If prompted, enable workflows.
4. Open **AlwaysOn Python Bot**.
5. Click **Run workflow** to test it immediately.
6. Open the run and expand **Run bot** to read the logs.

The schedule is set to every 15 minutes. GitHub scheduled workflows are not guaranteed
to start at the exact minute.

## 4. Optional: monitor a URL

If you want the bot to check a website or API:

1. Open **Settings → Secrets and variables → Actions**.
2. Click **New repository secret**.
3. Set the name to `BOT_TARGET_URL`.
4. Set the value to a URL you own or are authorized to monitor, for example
   `https://example.com/health`.
5. Save the secret.

The bot will request that URL up to three times per run. A failed check makes the
workflow fail, so you can see it in the Actions history.

Do not put passwords, API keys, or private tokens directly in source code.

## 5. Run locally (optional)

Python 3.12 is recommended. From the repository folder:

```bash
python -m bot.main
python -m unittest discover -s tests -v
```

To test a URL in PowerShell:

```powershell
$env:BOT_TARGET_URL = "https://example.com/health"
python -m bot.main
```

## Customize the bot

Edit `bot/main.py` to add the task you actually want it to perform. Keep each scheduled
run short. Avoid using this starter as a way to bypass a website's rate limits or terms.

## Troubleshooting

- **No workflow appears:** confirm `.github/workflows/bot.yml` is in the repository.
- **No scheduled run:** check that Actions are enabled; scheduled events can be delayed.
- **Workflow fails:** open the run logs and inspect the error.
- **URL check fails:** verify the endpoint is reachable and returns a successful HTTP response.

## Useful references

- GitHub Actions: https://docs.github.com/actions
- Workflow syntax: https://docs.github.com/actions/writing-workflows/workflow-syntax-for-github-actions
- Scheduled workflows: https://docs.github.com/actions/using-workflows/events-that-trigger-workflows#schedule
- GitHub billing: https://docs.github.com/billing/managing-billing-for-your-products/managing-billing-for-github-actions/about-billing-for-github-actions
