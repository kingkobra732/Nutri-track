# Nutri Track

Macro tracker for iPhone: daily macro rings, meals, history, your own brand foods next to USDA values, and a recipe builder.

- `www/` is the app itself (same screens as the Claude version).
- `ios/` is the iPhone project made by Capacitor.
- `codemagic.yaml` builds the iPhone app in the cloud and sends it to TestFlight, so no Mac is needed.

Data is saved on each person's phone.

## Food database

`www/foods.json` holds 13,224 foods from USDA FoodData Central (FNDDS survey foods, Oct 2024, and SR Legacy, Apr 2018), with protein, carbs, fat, fiber and calories per 100 g, plus real portion sizes (for example "1 stick" of string cheese, "1 baby carrot").

To rebuild it, download the two JSON datasets from https://fdc.nal.usda.gov/download-datasets, unzip them into a folder, and run:

    python3 tools/build_foods.py <folder> www/foods.json
