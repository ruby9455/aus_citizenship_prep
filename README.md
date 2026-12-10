# Citizenship Prep

Flashcards, a quiz and a practice test for the Australian citizenship test, built from the official booklet
*Australian Citizenship: Our Common Bond*.

**Last updated:** 9 December 2026 (256 quiz questions, 159 flashcards)

Not an official Home Affairs product. Everything you need for the test is in the free official booklet from
[Home Affairs](https://immi.homeaffairs.gov.au/citizenship/test-and-interview/prepare-for-test).

## Use it online

Open the GitHub Pages site. Your progress is saved in your own browser only; nothing is sent anywhere.
To move it to another device, tap **💾 Backup** at the top, save the file, and restore it on the other device.

## Run it on your own computer

You only need this if you want to run your own copy, for example to share profiles between your devices at home.

**1. Install uv** (it installs the right Python for you)

- Mac or Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
- Windows (PowerShell): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`

Close and reopen the terminal afterwards. More options: [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

**2. Get the code**

Either `git clone` this repository, or on GitHub click **Code → Download ZIP** and unzip it. Then open a terminal in that folder.

**3. Start the app**

Mac or Linux:

```sh
./start.sh                # http://localhost:8731
PORT=9000 ./start.sh      # another port
HOST=0.0.0.0 ./start.sh   # also reachable from your other devices, only on a network you trust
```

If you see "permission denied", run `chmod +x start.sh` once.

Windows (PowerShell):

```powershell
.\start.ps1                       # http://localhost:8731
.\start.ps1 -Port 9000            # another port
.\start.ps1 -HostAddress 0.0.0.0  # also reachable from your other devices, only on a network you trust
```

If Windows says running scripts is disabled, use `powershell -ExecutionPolicy Bypass -File .\start.ps1` instead.

The first start downloads Python and the two libraries, so it takes a minute. Then open http://localhost:8731 in your browser.

**4. Stop the app** with `Ctrl+C` in the terminal.

Running it this way gives you profiles: type the same name on every device that reaches your computer and the
progress follows you (stored in `progress.db` in the app folder).

## Build the static site yourself

```sh
uv run python build_static.py          # writes site/
python3 -m http.server -d site 8000    # preview at http://localhost:8000
```

Pushing to `main` builds and publishes the site with GitHub Actions (`.github/workflows/pages.yml`).

## Credits

- Study content: *Australian Citizenship: Our Common Bond*, © Commonwealth of Australia 2020 (Department of Home Affairs),
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Commonwealth Coat of Arms and Torres Strait Islander Flag
  images are not reproduced here; cards link to the official pages on `pmc.gov.au` instead.
- Photos (landmarks, opal, Constitution and King Charles III): Wikimedia Commons; photographer and licence for each are
  in `data/image_credits.json` and on the app's **Photo credits** page.
