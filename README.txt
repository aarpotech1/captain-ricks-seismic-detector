CAPTAIN RICK'S SEISMIC DETECTOR
A real seismic detection device, by AARPOTECH.

THIS IS NOT A TOY.
This is a real detection device. It reads REAL seismic data from
the live USGS earthquake feed — the same feed the world's
seismologists publish to — and, where a phone exposes its own
motion sensor, reads that too. It detects earthquakes and reports
them: what happened, where, how big, how deep, how far from home,
how much energy, and which seismic stations stand around the event
and around your home. It does not predict earthquakes, and it
claims nothing it cannot show.

TERMS — THE CAPTAIN'S WORD
--------------------------
Price: $5.99, once.
BUY IT ONCE — IT'S YOURS FOR LIFE.
Lifetime ownership. No expiry, no rental term, no renewal, ever.
Built to run 24 hours a day: the watch stands around the clock.
Updates are FREE and AUTOMATIC, for life (see UPDATES below).
Under the AARPOTECH Attribution License (LICENSE.txt).

WHAT SHE DOES
-------------
* One-shot report (past hour / day / week): the feed count, the
  count by size band, the biggest event with its USGS energy
  estimate, the nearest event to home, the most recent event, and
  the 10 most recent events — each with its own road out to the
  USGS "Did You Feel It?" report form.
* Watch mode: polls the feed every 60 seconds around the clock,
  speaks up only for NEW events at M2.5 or above, flags anything
  inside 500 miles of home NEAR, and writes the seismic-log.txt
  record. Updates check themselves hourly in watch mode.
* Station analysis: for the biggest event and for home — how many
  seismic stations stand on record, how many are still operating,
  and the closest 5 with distances (IRIS/EarthScope FDSN station
  service, the public station registry).
* The panel: her face — windows and menus per the house law. INDEX
  first (the Captain's picture, the big REPORT EARTHQUAKES button,
  the SOUND and 24-HOUR WATCH switches), then every instrument on
  its OWN screen: the report, the LIVE MAP (quakes plotted at their
  real coordinates, home marked), the graph (earthquakes per hour,
  24 hours) with the load meters, the station analysis, the RADIO
  card (a free live radio listening post — SomaFM — beside the
  watch, played through the device's own speaker), the phone's own
  motion sensing, the update shelf, and the about screen. Sound
  for EVERY button and the meters, behind its switch — and the
  first tap unlocks the phone's audio, so a switch that says ON
  means sound heard. Only the open screen runs live.

PHONES — ALL OF THEM
--------------------
The panel runs on all phones: iPhone Safari (including older)
named first, and Android Chrome. Where a device does not expose a
sensor to the browser, that screen says so plainly and the rest of
the device works in full — no dead buttons, ever. The Python core
runs on Windows and Linux (Python 3, standard library only).

HOME GROUND
-----------
Distances are counted from home: Lansing/Holt, Michigan
(42.6915, -84.5484) — the Captain's ground, as shipped.

ALL ASSETS IN THE DOWNLOAD
--------------------------
The package carries ALL of the program's assets inside it — the
panel, the map machinery, the Captain's picture, the source, the
license, the papers. NOTHING the program needs is fetched from our
house at runtime. The only things that come over the wire when she
runs are live DATA: the USGS earthquake feed, the FDSN station
service, and the map tiles. That is the whole list.

WHAT'S IN THE PACKAGE
---------------------
  captain_ricks_seismic_detector.py  the detector core (readable source)
  updater.py                         the automatic updater (readable source)
  make_update_package.py             the house update-package maker
  install.py / uninstall.py          the house installer and uninstaller
  seismic-detector-panel.html        her face — the panel
  captain-rick-helm-console.jpg      the Captain, at the SS Doober helm
  assets/hatch-maps.js               the house map control (local copy)
  assets/hatch-maps.css              the map styles (local copy)
  assets/map_helpers.js              the map helper (local copy)
  updates/index.json                 the house update index (shelf record)
  updates/shelf.json                 what has been applied to this copy
  updates/incoming/                  where update packages land
  updates/refused/                   refused packages sit here, unapplied
  addon/                             the Essence Browser add-on form (optional)
  README.txt                         this file
  SOUND-DRIVERS.txt                  the sound-driver manifest — what
                                     her sound stands on, per platform
  ANTENNA-DRIVERS.txt                the antenna (sensor) driver
                                     manifest — the phone's sensors
                                     are her antennas; what that road
                                     stands on, checked three ways
  LICENSE.txt                        the AARPOTECH Attribution License
  LISTING.txt                        the store listing copy
  MARKETING.txt                      the launch post copy
  BUILD-NOTES.txt                    how she was built and proven

RUNNING HER
-----------
  python3 captain_ricks_seismic_detector.py          past-day report
  python3 captain_ricks_seismic_detector.py hour     past-hour report
  python3 captain_ricks_seismic_detector.py week     past-week report
  python3 captain_ricks_seismic_detector.py --watch  the 24-hour watch
  python3 captain_ricks_seismic_detector.py --update check + apply updates
  python3 updater.py --report                        read the update shelf
  python3 install.py                                 install her properly

Or open seismic-detector-panel.html — she reads the USGS feed on
her own the moment she opens (REPORT EARTHQUAKES still re-reads
on demand).

TWO UPDATE ROADS — NAMED APART, NEVER CONFUSED
----------------------------------------------
ROAD ONE — HER DATA: AUTO-UPDATED FROM THE USGS PAGE.
Her earthquake data updates itself off the USGS page she is
linked to (the USGS live feed). At open she reads it on her own;
every 60 seconds she re-reads it, and each fresh read replaces
the old in the report, the log, the graph, the map and the
meters, with the read time shown. The Python core's watch mode
runs the same road around the clock. This road carries DATA
only — no program file ever travels on it.

ROAD TWO — HER PROGRAM: HOUSE UPDATE PACKAGES.
Program updates ride the section below: checksum-verified
update packages, applied at open, free for life.

SOUND — AUTOMATIC
-----------------
Her sound is ON by default and stays on. A phone browser locks
audio until a human touch (the platform's rule): ANY first tap
anywhere on her face is the unlock, answered with two proof
tones once the engine is running; tones are only ever scheduled
on a running engine. The SOUND switch is a mute for the moment,
never a silent-by-default trap — its first touch unlocks instead
of muting, and if the platform suspends the engine while she is
open, the next touch resumes it.

UPDATES — FREE, AUTOMATIC, FOR LIFE (ROAD TWO, IN FULL)
-------------------------------------------------------
Each update ships as its own update package (the house form, the
same mechanism as the Tricorder's Update 1.1). The updater checks
the house — the program's private shelf on the aarpotech1 GitHub —
downloads new packages in order, verifies every file's SHA-256
checksum, applies them automatically, purges the staging shelf,
and reports plainly what applied and when (updates/shelf.json
keeps the record; the panel's UPDATES screen reads it). A package
whose checksums do not match is REFUSED — moved to
updates/refused/, never applied. In watch mode the check runs
itself every hour. Nobody pays for an update, ever.

THE ADD-ON — OPTIONAL
---------------------
The Seismic Detector is also the add-on: addon/ carries her in the
form that plugs into the Essence Browser (the Captain's browser)
for owners who want her there. Optional means optional — nothing
forced, nothing auto-installed; the owner adds her by choice and
takes her out the same way. See addon/ADDON-README.txt.

DATA AND CREDIT
---------------
Earthquake data: USGS (U.S. Government work, public domain).
Station data: IRIS/EarthScope FDSN station service.
Map data: (c) OpenStreetMap contributors.
Radio: SomaFM (somafm.com) — their stream, free for personal
listening under their terms; this program only tunes it in.
Energy figures: the USGS Gutenberg-Richter relation — estimates,
labeled as estimates wherever they print.

"Captain Rick's Seismic Detector, by AARPOTECH"
AARPOTECH, Lansing, Michigan — est. 2002.

----------------------------------------------------------------
FINE PRINT
----------------------------------------------------------------
        ******************************************
        *      AARPOTECH · SEAL OF INTEGRITY      *
        ******************************************
        True words in the papers. Honest counts
        on the bench. Nothing forced on anybody.

Everything we sell is a program that we package.

FCC NOTICE — RECEIVE-ONLY SOFTWARE. This program is software only. It contains no radio transmitter and no radio receiver, it emits no radio-frequency energy, and it is not a radio frequency device under 47 CFR 2.801 or 47 CFR Part 15; no FCC equipment authorization is required for this software, none is held for it, and AARPOTECH claims no FCC certification, approval, or endorsement for it. The program reads data published for the public (such as USGS and NASA feeds) and plays, by link, the streams that licensed stations publish for the public, over your own device's internet connection; the stations — not this program — hold the FCC licenses for their transmissions. Any radio hardware you use with this program (your telephone, or a receiver or antenna you supply) is the equipment of its own manufacturer, which is responsible for that hardware's compliance with Part 15 of the FCC Rules; the maker of this software is not the manufacturer of your hardware. Operation of any radio frequency device is subject to the condition that it must not cause harmful interference (47 CFR 15.5). This software is not designed or marketed to receive cellular telephone frequencies, and it must not be used to intercept private communications (47 CFR 15.9 and 15.121; 18 U.S.C. 2511; 47 U.S.C. 605).


THE CAPTAIN'S COMPILED NOTES
----------------------------
The Captain's own notes for this build — compiled and edited
from the note papers in this folder — stand in COMPILED-NOTES.txt,
distributed with her papers under the house Notes Law
(December 23, 2026).

=====================================================================
TESTERS WANTED — CAPTAIN RICK'S SEISMIC DETECTOR
=====================================================================
The Captain is asking for testers, and for design help, to bring
her up to par.

What to test: the live feed and map; the station analysis; the REPORT EARTHQUAKES road; the Phone Motion screen; and the automatic sound.

How to report: open an Issue on her GitHub repo and say what you
pressed, what happened, and your device and browser. Design help
is welcome by the same road.

THE CAPTAIN'S PROMISE: testers and design helpers whose work lands
in the build will be mentioned in the final build for their
attributes — your name in her credits, for what you gave.

