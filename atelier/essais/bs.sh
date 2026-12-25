# bs.sh moi contre dif réussite : résumé d'un duel
T=300 ./fil.sh bd.py $1 $2 $3 $4 "" 4000 > /tmp/bs_$1_$2.txt; python3 - $1 $2 <<'PY'
import sys,re,collections
L=open(f'/tmp/bs_{sys.argv[1]}_{sys.argv[2]}.txt').read().split('\n');C=collections.Counter();K=collections.Counter()
for l in L:
    m=re.match(r'([\d.]+) (\w+) s(\d) .*D([\d.]+) ?(.*)',l)
    if m:C[m[2]]+=1;t=m[5].split(' x')[0].strip();K[(t+(' ROUGE' if 'ROUGE' in l else '')) or '-']+=1;fin=m[1]
    m=re.search(r'subir (\w+)',l)
    if m:C['subir '+m[1]]+=1
print(sys.argv[1:],dict(C));print('   ',{k:v for k,v in K.most_common(24) if k!='-'});print('   dernière',fin,[l for l in L if 'contre' in l or 'pièges' in l][-2:])
PY
