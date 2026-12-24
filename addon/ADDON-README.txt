CAPTAIN RICK'S SEISMIC DETECTOR — THE ESSENCE BROWSER ADD-ON
=============================================================
By AARPOTECH. Under the AARPOTECH Attribution License (../LICENSE.txt).

WHAT THIS IS
------------
The Seismic Detector IS the add-on — and an add-on means OPTIONAL.
This folder carries the detector in the form that plugs into the
Essence Browser (the Captain's browser) for owners who want her
there. Nothing here installs itself, nothing is forced, nothing is
added behind the owner's back: the owner chooses the add-on, adds
it by the steps below, and can take it out the same way.

The standalone phone program stands on its own without the browser
— the add-on is the same detector, one more door into her.

WHAT RIDES IN THIS FOLDER
-------------------------
  seismic-detector-addon.html   the detector panel, add-on edition
  captain-rick-helm-console.jpg the Captain's picture, on her face
  assets/hatch-maps.js          the house map control (local copy)
  assets/hatch-maps.css         the map styles (local copy)
  assets/map_helpers.js         the map helper (local copy)

Open seismic-detector-addon.html on its own and the whole detector
runs — live USGS feed, live map, stations, the lot. Only live DATA
(USGS feed, FDSN stations, map tiles) comes over the wire.

ADDING HER TO THE ESSENCE BROWSER — THE OWNER'S OWN HAND
--------------------------------------------------------
The Essence Browser carries its add-ons as named tiles in its
add-on strip — a tile carries a name and the door it opens. To add
the detector, the owner pastes this tile in with the others, with
data-open pointed at wherever the owner keeps this folder (the
file on their own machine, or the house shelf copy):

<button class="tile" data-open="seismic-detector-addon.html" data-name="Captain Rick's Seismic Detector"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12h3l2-7 3 14 3-10 2 3h7"/></svg></span><span class="nm">Seismic Detector</span></button>

That is the whole install: one tile, added by choice, removed by
deleting the tile. The detector does not touch the browser on her
own, and the browser does not owe her anything.

TERMS
-----
$5.99 for the program — BUY IT ONCE, IT'S YOURS FOR LIFE. The
add-on form rides with the program; it is not a second purchase.
Updates are free and automatic, for life.
