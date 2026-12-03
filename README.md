# notch

Browser-based ear training for EQ. Train frequency, bandwidth and descriptive terms (boomy, thin, hollow, boxy), isolate any frequency range, tune how forgiving answers are with the octave tolerance control, and track which bands you know and which you miss. Everything runs in the browser from `index.html`.

## Publish it
1. Create a GitHub repository and add everything in this folder, including the hidden `.github` folder (Mac: press Cmd+Shift+. in Finder to show it). If you upload through the website and the `.github` folder does not come across, use **Add file > Create new file**, type `.github/workflows/pages.yml` as the name and paste in the contents of `pages.yml`.
2. Go to **Settings > Pages** and set **Source** to **GitHub Actions**.
3. Open the **Actions** tab to watch the first deploy. When it finishes, your site is at `https://<your-username>.github.io/<repo-name>/`.

## Add your tracks
1. In the repo, open the `tracks` folder, choose **Add file > Upload files**, drop in your audio files and commit.
2. The deploy runs again automatically (about a minute) and the files appear under **Library** in the source menu, named after the file name. Use names like `Funk drums 95bpm.mp3`. Underscores become spaces.
3. To remove or rename a track, delete or rename the file in the `tracks` folder.

Supported: mp3, wav, ogg, m4a, flac. Browser uploads are limited to 25 MB per file; with git you can push up to 100 MB per file. Keeping the whole site under 1 GB is a good rule of thumb. Tracks of 1 to 3 minutes work best. The app starts each one at a random point and loops it.

Only add audio you own or are licensed to share, because anyone who opens the site can play it.

## Players' own tracks
Every player can use the **Upload** button under Play to load a file from their device. The loaded track appears highlighted, and in the source menu. It is decoded in their browser and never uploaded anywhere.

## Notes
- Progress, stats and custom labels are saved in each player's own browser.
- To test locally, run `python3 build-tracks.py` then `python3 -m http.server` and open `http://localhost:8000`.
