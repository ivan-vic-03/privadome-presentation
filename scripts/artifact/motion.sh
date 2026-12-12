# Runs inside the MOTION container: party 0 is the citizen, party 1 the regulatory authority.
cd /w/MOTION/build/bin || exit 1
P="--parties 0,127.0.0.1,23100 1,127.0.0.1,23101"
fill() { python3 -c "print(' '.join(['$1'] * ($2)))"; }
traffic() { awk -v what="$1" -v n="$2" '/^Sent|^Received/ {v[++i] = $2} END {print "TRAFFIC", what, n, v[1], v[2]}' /tmp/authority; }

phase1() {  # program, number of drones; drones 0-2 are the ones listed in check_artifact.py
  local n=$2 Z; export N=$n; Z=$(fill 0 "$n")
  local LAT="12.9850 12.9711 12.9266 $(fill 13.1 "$n-3")" LON="77.6100 77.5942 77.5946 $(fill 77.7 "$n-3")"
  local RX="7.31 3.5 2.25 $(fill 5.5 "$n-3")" RY="11.87 4.5 9.75 $(fill 6.5 "$n-3")" CM="2.5 1.5 3.25 $(fill 2.5 "$n-3")"
  ./"$1" --my-id 0 --input 2 $P --client_mask_x $CM --client_mask_y $CM --drone_id $Z --drone_lat $Z --drone_long $Z \
    --regulator_mask_x $Z --regulator_mask_y $Z --lat_vic 0.001 --long_vic 0.001 --user_lat 12.9716 --user_long 77.5946 \
    >/tmp/citizen 2>&1 &
  ./"$1" --my-id 1 --input 3 $P --client_mask_x $Z --client_mask_y $Z --drone_id $(seq -s' ' 1 "$n") --drone_lat $LAT \
    --drone_long $LON --regulator_mask_x $RX --regulator_mask_y $RY --lat_vic 0 --long_vic 0 --user_lat 0 --user_long 0 \
    >/tmp/authority 2>&1
  wait
}
phase2() {  # program, number of drones, x2, y2, authority's masks x, y (drone 1 of phase 1, for every entry)
  local n=$2 Z; export N=$n; Z=$(fill 0 "$n")
  ./"$1" --my-id 0 --input 2 $P --user_x $(fill "$3" "$n") --user_y $(fill "$4" "$n") --drone_x_lat $Z --drone_y_long $Z \
    --drone_lx $Z --drone_ly $Z --regulator_mask_x $Z --regulator_mask_y $Z >/tmp/citizen 2>&1 &
  ./"$1" --my-id 1 --input 3 $P --user_x $Z --user_y $Z --drone_x_lat $(fill 12.9711 "$n") --drone_y_long $(fill 77.5942 "$n") \
    --drone_lx $(fill 12.9713 "$n") --drone_ly $(fill 77.5942 "$n") --regulator_mask_x $(fill "$5" "$n") \
    --regulator_mask_y $(fill "$6" "$n") >/tmp/authority 2>&1
  wait
}

phase1 privadome 1000; traffic phase1 1000
phase2 phase2 1000 0 0 0 0; traffic phase2 1000
for n in 100 200 500; do phase1 probe1 $n; traffic phase1 $n; phase2 probe2 $n 0 0 0 0; traffic phase2 $n; done
phase1 probe1 1000; grep -h '^PHASE1' /tmp/citizen /tmp/authority
phase2 probe2 100 0.0003898 0.0005 0 0; grep -h '^PHASE2' /tmp/citizen | sed 's/^PHASE2/PHASE2 unmasked/'
phase2 probe2 100 0.00044320 4.5005 3.5 4.5; grep -h '^PHASE2' /tmp/citizen | sed 's/^PHASE2/PHASE2 readme/'
echo "NEGATIVE $(./privadome --my-id 0 --input 2 $P --drone_long 1.5 -73.9 2>&1 | grep -o "unrecognised option '-73.9'")"
