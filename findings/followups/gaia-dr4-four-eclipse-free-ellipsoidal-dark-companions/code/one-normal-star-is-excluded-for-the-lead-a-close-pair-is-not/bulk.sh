#!/bin/bash
# Gaia DR3 bulk files that hold the spectra of the four targets and their neighbours
B=http://cdn.gea.esac.esa.int/Gaia/gdr3/Spectroscopy/xp_sampled_mean_spectrum
for p in A:228350-228485 B:050655-050902 C:678085-678151 D:606842-606864; do
  curl -s -m 110 -o bulk_${p%%:*}.csv.gz $B/XpSampledMeanSpectrum_${p#*:}.csv.gz &
done; wait
md5sum bulk_?.csv.gz
