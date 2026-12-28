get(){ mkdir -p tc/$1_$4; curl -s -L -m 100 -o tc/$1_$4/c.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$2&dec=$3&y=11&x=11&units=px&sector=$4" && python3 -I -m zipfile -e tc/$1_$4/c.zip tc/$1_$4/ && rm tc/$1_$4/c.zip; }
export -f get
{ for s in 14 15 41 55 75 82; do echo a 309.92656 35.41563 $s; done; for s in 10 11 37 38 64 65 100; do echo b 171.76214 -69.23454 $s; done; } | xargs -P 7 -L1 bash -c 'get "$@"' _
