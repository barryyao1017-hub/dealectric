UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36'
while read h p; do echo "## $h $p"; curl -sL -A "$UA" -b 'localization=US; cart_currency=USD' "https://$h/products/$p.js" | python3.12 -c "
import sys,json
try:
  d=json.load(sys.stdin); print(d['title'],'avail',d['available'])
  for v in d['variants']: print('  ',v['id'],v['title'],v['price']/100,'cmp',(v['compare_at_price'] or 0)/100,v['available'])
except Exception as e: print('ERR',e)"; sleep 1; done
