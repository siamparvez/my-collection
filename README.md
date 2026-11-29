# Collector’s Cabinet (আমার সংগ্রহ)

Banknote ar coin collection er static website. Kono server ba database lage na.

## Folder e ki ache

- `index.html`: website er design ar code
- `items.js`: shob item er list (naam, desh, sal, grade ityadi)
- `images/`: item er photo
- `make_items.py`: Numista CSV theke `items.js` banay (optional)

## GitHub e upload kore live korar upay (free)

1. github.com e login kore **New repository** e click korun. Naam din, jemon `my-collection`. **Public** rakhun, tarpor **Create repository**.
2. Repository te **uploading an existing file** link e click korun. Ei folder er shob file ar `images` folder drag kore dian, tarpor **Commit changes**.
3. **Settings** → **Pages** e jan. **Source** e *Deploy from a branch* select korun, **Branch** e `main` ar `/ (root)` select kore **Save** korun.
4. 1-2 minute por oi page er upore apnar link dekhabe: `https://apnar-username.github.io/my-collection/`

## Notun item add korbena kivabe

**Shohoj upay:** Numista theke notun CSV export korun, tarpor:

1. CSV file ta ei folder e rakhun.
2. Photo gulo `images/` e rakhun. Naam hobe `<N-number>-1.jpg`, `<N-number>-2.jpg` (jemon `images/1789-1.jpg`). N-number Numista te item er page e pawa jay.
3. Terminal e cholan: `python make_items.py apnar_export.csv`
4. Notun `items.js` ar `images` GitHub e abar upload korun (same file naam e, replace hoye jabe).

**Hate likhe add korar upay:** `items.js` file khule ekta item er block copy kore nijer details bosan.

Photo er size 100-200 KB er moddhe rakhle page druto khulbe.
