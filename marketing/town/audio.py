# voice with a short breath before FREE COFFEE + word list for the captions -> words.json
import json
W=json.load(open('words-raw.json')); o=[]; CUT,GAP=24.74,.4
fix={'10':'ten','10.':'ten','cafe.':'café','coffee,':'coffee'}; T=lambda t:round(t+(GAP if t>CUT else 0),2)
for w,a,b in W:
    if w[0]=='[': continue
    stop=w[-1] in '.,?!"”' or w=='coffee' or w=='dog,'
    w=fix.get(w,w).strip('"“”'); w='huss' if w.lower().startswith('whoosh') else w; o.append([w.strip('.,"'),T(a),T(b),stop])
json.dump(o,open('words.json','w')); print(len(o),o[-1])
