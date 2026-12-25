#!/bin/sh
# Hämtar Länsstyrelsens fiskevårdsområden till data/lst/l1.json
set -e
mkdir -p data/lst
curl -fsS -m 90 -G "https://ext-geodata-applikationer.lansstyrelsen.se/arcgis/rest/services/SvenskaFiskekartan/lst_svenskafiskekartan_webbgis/MapServer/1/query" \
  -d where=1%3D1 -d geometry=15.3,58.4,17.9,59.7 -d geometryType=esriGeometryEnvelope \
  -d inSR=4326 -d outSR=4326 -d 'outFields=*' -d f=geojson -o data/lst/l1.json
