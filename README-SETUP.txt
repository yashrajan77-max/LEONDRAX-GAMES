LEONDRAX GAMES — NEON EFFECT UPGRADE

Use your EXISTING GitHub repository: LEONDRAX-GAMES. Do not create a new repository.

WHAT CHANGED
- Uses the supplied lion-and-dragon LEONDRAX artwork as the main logo.
- Adds a subtle electric glow/spark sweep around the header crest.
- Adds occasional blue/gold lightning sweep across the hero area.
- Adds animated neon edge effects when hovering game cards.
- Adds a short lightning launch transition before opening a game.
- Adds browser metadata, social preview metadata, a web manifest and a square PNG favicon.
- Keeps search, categories, sorting and favourites.

INSTALL
1. Download and extract this ZIP.
2. In the existing LEONDRAX-GAMES repository, replace index.html, logo.png and favicon.png.
3. Add favicon.svg and site.webmanifest.
4. Replace generate_games.py and .github/workflows/update-game-catalog.yml with the versions in this ZIP.
5. Keep your existing game files (including snake-arena.html and city-simulator.html). Do not delete them.
6. Commit the changes to the branch used by GitHub Pages (usually main).
7. Open the repository Actions tab. Wait for “Auto-update game library” to finish. Then wait for GitHub Pages deployment and refresh the site.

ADD A GAME
- One-file game: upload a browser-ready .html file in the repository root, then commit.
- Multi-file game: upload a folder under games/<game-slug>/ with index.html plus every required JS, CSS, image, audio and asset file. Optional game.json metadata can be copied from GAME-METADATA-EXAMPLE.json.
- Commit the files. GitHub Actions scans the HTML files and rebuilds games.json automatically. The game appears after the workflow and Pages deployment complete.
- Editing without committing does not publish anything. The automation starts after a commit/push.

IMPORTANT LIMITS
- The game must be a browser-compatible HTML5/WebGL/WebAssembly build. Native Windows/console executables do not run directly in a browser.
- Upload all required game assets. A lone index.html will not work if its scripts/assets are missing.
- GitHub has repository and file-size limits. Very large builds may need Git LFS or external hosting/CDN; Git LFS files are not automatically served as ordinary website assets in every setup.
- Google Search controls when a site is indexed and which favicon appears. Search results can take days or longer to update; no code can guarantee immediate first-place ranking or an animated Google favicon. The website itself has subtle animated logo and lightning effects.
- Only publish games and assets you own or are authorised to distribute.
