# Class 17: deploy a tiny app

The smallest Flask app worth deploying: no APIs and no keys, so it works on a free PythonAnywhere account. Once this works, try the same steps with your project.

## How to run it on your laptop
1. `git clone https://github.com/paulate/hcde310-deploy-demo.git`, then `cd hcde310-deploy-demo`
2. `python3 -m venv .venv`
3. `source .venv/bin/activate` (Windows: `.venv\Scripts\activate`)
4. `pip install -r requirements.txt`
5. `flask --app app run --debug`, then open http://127.0.0.1:5000

## Deploy it on PythonAnywhere
1. Make a free (Beginner) account at pythonanywhere.com. Your app will live at `yourname.pythonanywhere.com`.
2. **Consoles tab → Bash:** `git clone https://github.com/paulate/hcde310-deploy-demo.git`
3. **Same console:** `cd hcde310-deploy-demo`, then `python3 -m venv .venv`, `source .venv/bin/activate`, `pip install -r requirements.txt`
4. **Web tab → Add a new web app → Manual configuration**, and pick the same Python version.
5. On the Web tab, set **Source code** and **Working directory** to `/home/yourname/hcde310-deploy-demo`, and **Virtualenv** to `/home/yourname/hcde310-deploy-demo/.venv`.
6. Open the **WSGI configuration file** (link on the Web tab), delete what's there, and paste:
   ```python
   import sys
   path = "/home/yourname/hcde310-deploy-demo"
   if path not in sys.path:
       sys.path.insert(0, path)
   from app import app as application
   ```
   Replace `yourname` with your username.
7. Click **Reload**, then open your link. The page should name PythonAnywhere's computer, not yours.

**Broken?** Open the **error log** (Web tab) and read from the bottom up.

## Next: your project
Same steps, plus:
- Check that every API you call is on PythonAnywhere's [allowlist](https://www.pythonanywhere.com/whitelist/). If one isn't, your app will fail on the server; that's fine, deploying is optional for P3.
- Keys: make a `.env` on the server (Files tab), never in your repo, and add these two lines to the WSGI file before the last line:
  ```python
  from dotenv import load_dotenv
  load_dotenv(path + "/.env")
  ```
