# Fiskesjöar i Sörmland

Karta över sjöar, åar och kust i Sörmland där allmänheten får sportfiska, sorterade efter avstånd från din position.

Sidan ligger i `docs/` och är en statisk webbsida utan byggsteg. Testa lokalt:

    python3 -m http.server -d docs 8000

## Uppdatera data

    pip install pyarrow shapely pyproj
    mkdir -p data
    python3 scripts/fetch.py data
    python3 scripts/fetch2.py data
    python3 scripts/fetch3.py data
    python3 scripts/fetch4.py data
    python3 scripts/fetch5.py data
    sh scripts/fetch_lst.sh
    python3 scripts/sea.py data
    python3 scripts/rows.py data/rows.json
    python3 scripts/build.py data docs/data data/rows.json

Priser, arter och regler är handplockade och ligger i `scripts/rows.py`.
Kontrollera dem mot källorna innan du litar på dem.

`fetch2.py`, `fetch3.py` och `fetch4.py` läser en bestämd version av Overture Maps. Gamla
versioner tas bort efter en tid, så byt versionsnumret om hämtningen misslyckas.

## Källor

- Fiskevårdsområden: Länsstyrelsen (Fiskekartan)
- Priser och arter: iFiske, Naturkartan, kommunerna, föreningarnas webbplatser och Länsstyrelsen Södermanlands fiskeguide
- Kartdata: © OpenStreetMaps bidragsgivare (ODbL), via Overture Maps

Fiskarter: föreningarnas egna uppgifter, iFiske och fiskeguiden i `rows.py`, kompletterade i
`build.py` med SLU:s provfisken (NORS, CC0) och databasen PIKE (Umeå universitet, CC BY 4.0),
båda via GBIF. Fynd före 1980 visas som äldre inventering med årtal.
