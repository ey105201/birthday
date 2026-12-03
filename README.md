# Birthday Website 🎂

A small birthday website built with Python and Streamlit.

## Run it on your computer

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Install the app packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the website:

   ```bash
   python -m streamlit run birthday.py
   ```

5. Streamlit will show a local URL, usually http://localhost:8501.

## Deploy it with Streamlit Community Cloud

1. Push these files to your GitHub repository.
2. Visit https://share.streamlit.io/ and sign in with GitHub.
3. Choose **Create app** → **Yup, I have an app**.
4. Select repository `ey105201/birthday`, branch `main`, and main file `birthday.py`.
5. Click **Deploy**.

## Customize

At the top of `birthday.py`, change:

- `NAME = "Babe"` to the name you want displayed.
- `AGE = 24` to the birthday age.

The app uses Google Fonts (Jua and Gaegu), so the cute fonts require an internet connection. If Google Fonts cannot load, it falls back to a sans-serif font.
