cd /root/mf-digit/milo-build
python3 main.py out
echo "--- byte count ---"
wc -c out/entry.txt
echo "--- char count ---"
python3 -c "s=open('out/entry.txt',encoding='utf-8').read(); print(len(s)); print('sentinel_left', chr(126) in s)"
echo "--- entry text ---"
cat out/entry.txt
echo
echo "--- unittest ---"
python3 -m unittest -q test_main.py
