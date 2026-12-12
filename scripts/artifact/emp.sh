# Runs inside the EMP container: party 1 is the citizen (garbler), party 2 the regulatory authority.
cd /w/emp || exit 1
same() { for _ in $(seq "$N"); do printf '%s ' "$1"; done; }
port=12000
for v in original products; do for N in 100 1000; do
  export N; port=$((port + 10))
  ./$v 1 $port 13 77 1 1 2>/tmp/1 >/dev/null &
  ./$v 2 $port $(same 13.0005) $(same 77.0005) $(same 13.0006) $(same 77.0005) 2>/tmp/2 >/dev/null; wait
  echo "GC $v $N $(awk '/^SENT/ {print $2}' /tmp/1) $(awk '/^SENT/ {print $2}' /tmp/2)"
done; done
export N=4
for v in original_print products_print; do
  port=$((port + 10))
  ./$v 1 $port 13 77 1 1 2>/tmp/1 >/dev/null &
  ./$v 2 $port 13.0000 12.9990 13.0005 13.5  77.0 77.0 76.9995 77.9  13.0001 12.9991 13.0005 13.5  77.0 77.0 76.9996 77.9001 >/dev/null 2>&1; wait
  grep '^ANGLE' /tmp/1 | sed "s/^ANGLE/ANGLE $v/"
done
cd ../drone || exit 1
./blur
./overflow 20 96; ./overflow 64 96
head -c 35288 /dev/zero >a; cp a b; printf 'X' | dd of=b bs=1 seek=700 conv=notrunc 2>/dev/null   # differ at byte 700
./hash a b; sha256sum a b | awk '{print "SHA256SUM", $2, $1}'
