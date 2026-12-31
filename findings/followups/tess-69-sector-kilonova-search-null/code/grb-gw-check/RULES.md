# Rules in English

Translation of `REGELN.md`, the German original written before the comparison. The original counts.

- **Events:** the 20 open ones (without J0312-1030, J1153+4327, J2103-3926).
- **Time window:** trigger from 5 days before to 0.5 days after the TESS peak; for the slower event J1919+4131 from 10 days before.
- **Place:** inside the 90% region of the Fermi GBM or gravitational-wave map. Without a map: separation at most the 90% radius plus 35 arcseconds (Fermi radius: 1.42 times the 68% radius, with 3.7 degrees of systematic error added in quadrature; 0.1 degrees if the error is given as 0, a place from another satellite). Other satellites: place and error read by hand from the GCN circulars.
- **Main list:** (1) short bursts, T90 minus its error at most 2 s (Swift: T90 at most 2 s); (2) gravitational-wave alerts with a neutron star: significant, not retracted, BNS + NSBH at least 0.5, distance at the place minus 2 sigma at most 150 Mpc; catalogue entries: smaller mass below 3 solar masses; (3) any burst or X-ray flash placed to 1 degree or better.
- **Side list, counted only:** long bursts with a rough place, alerts from two black holes, weak alerts with a neutron star.
- **Chance:** the same test with times shifted in steps of 10 days, at least 20 days away; for gravitational waves only within the same observing run. The mean is the expected number of chance matches.
- **Verdicts:** "striking" if a main-list match has a summed chance of at most 1% over all 20 events; "may be chance" if more; else "no match". No verdict changes the state "open".
- **Controls:** GRB 170817A, GRB 211211A and GRB 230307A at their known places, with an assumed peak one day later, must be found. Fermi maps tested on 207 bursts with a Swift place (94% inside the 90% region). Places drawn from the gravitational-wave maps must fall inside the 90% region in 85 to 95% of cases.
- **Known before the rules were written:** Fermi reported no burst on 17 April 2019 (seen in a format test); the names, and so the dates, of the 16 alerts with a neutron star; T90 = 2.05 s of GRB 170817A, the reason for "T90 minus its error".

## Run again

Data go to `/tmp/dl`. Needs astropy, healpy, numpy, requests.

1. `fetch_fermi.py`, `fetch_gw_list.py`, `fetch_gw_maps.py`; save the Swift GRB table (all years) as `/tmp/dl/swift/table.txt` and run `parse_swift.py`; unpack the GCN circular archive to `/tmp/dl/gcn/x` for `gcn_names.py`; save the GWOSC list of all events as `/tmp/dl/gw/allevents.json`.
2. `python3 match.py test` runs the controls, `python3 match.py run open_events.csv result.json` the comparison.
3. `make_tables.py open_events.csv` writes `in_window.csv` and `position_matches.csv`; `fermi_visibility.py` and `catalogue_and_weak_alerts.py` the rest.
