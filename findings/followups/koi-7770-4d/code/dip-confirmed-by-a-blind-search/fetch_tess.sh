#!/bin/bash
# TESS light curves: official 2-minute ones and the TESS-SPOC / QLP full-image ones (MAST)
mkdir -p tc; g() { [ -s tc/$2 ] || curl -sL -m 90 "https://mast.stsci.edu/api/v0.1/Download/file?uri=$1" -o tc/$2; }; export -f g
{ for s in 2021175071901-s0040-0000000138725680-0211 2021204101404-s0041-0000000138725680-0212 2024003055635-s0074-0000000138725680-0269 2024030031500-s0075-0000000138725680-0270 2024196212429-s0081-0000000138725680-0276 2024223182411-s0082-0000000138725680-0278; do echo mast:TESS/product/tess$s-s_lc.fits 3226_spoc_$(echo $s | cut -d- -f2).fits; done
for s in 0014 0040 0041 0054 0055 0074 0075 0081 0082; do echo mast:HLSP/tess-spoc/s$s/target/0000/0001/3872/5680/hlsp_tess-spoc_tess_phot_0000000138725680-s${s}_tess_v1_lc.fits 3226_ffi_s$s.fits; done
for s in 0014:01 0015:01 0040:01 0041:01 0054:01 0055:01 0074:02 0075:02 0081:01 0082:01; do echo mast:HLSP/qlp/s${s%:*}/0000/0001/3872/5680/hlsp_qlp_tess_ffi_s${s%:*}-0000000138725680_tess_v${s#*:}_llc.fits 3226_qlp_s${s%:*}.fits; done
for s in 0014:01 0040:01 0041:01 0054:01 0055:01 0074:02 0075:02 0080:01 0082:01; do echo mast:HLSP/qlp/s${s%:*}/0000/0003/9417/2801/hlsp_qlp_tess_ffi_s${s%:*}-0000000394172801_tess_v${s#*:}_llc.fits 7770_qlp_s${s%:*}.fits; done; } | xargs -P 6 -L 1 bash -c 'g $0 $1'
