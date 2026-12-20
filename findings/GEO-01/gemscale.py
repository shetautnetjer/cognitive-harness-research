import torch as t, json,sys,random,pathlib
from transformers import AutoModelForCausalLM,AutoTokenizer
from torch import nn
from torch.nn.functional import cross_entropy
root=pathlib.Path(sys.argv[1])
seed=int(sys.argv[2])
out=pathlib.Path(sys.argv[3])
out.mkdir(exist_ok=False)
t.manual_seed(seed)
rng=random.Random(seed)
tok=AutoTokenizer.from_pretrained(root,local_files_only=True)
model=AutoModelForCausalLM.from_pretrained(root,dtype=t.bfloat16,local_files_only=True).cuda().eval().requires_grad_(False)
print(type(model),flush=True)
model.config.use_cache=False
body=model.model.language_model
layers=body.layers
cut=14
print(root,seed,cut,flush=True)
facts="""France Paris
Germany Berlin
Italy Rome
China Beijing
Japan Tokyo
Spain Madrid
Portugal Lisbon
Greece Athens
Egypt Cairo
Russia Moscow
Canada Ottawa
Australia Canberra
Austria Vienna
Belgium Brussels
Norway Oslo
Sweden Stockholm
Finland Helsinki
Denmark Copenhagen
Ireland Dublin
Poland Warsaw
Hungary Budapest
Romania Bucharest
Ukraine Kyiv
Turkey Ankara
Thailand Bangkok
Vietnam Hanoi
Indonesia Jakarta
Philippines Manila
Pakistan Islamabad
Bangladesh Dhaka
Nepal Kathmandu
Afghanistan Kabul
Iran Tehran
Iraq Baghdad
Syria Damascus
Lebanon Beirut
Jordan Amman
Qatar Doha
Kenya Nairobi
Uganda Kampala
Nigeria Abuja
Ghana Accra
Senegal Dakar
Morocco Rabat
Algeria Algiers
Tunisia Tunis
Cuba Havana
Peru Lima
Chile Santiago
Colombia Bogotá
Venezuela Caracas
Brazil Brasília
Argentina Buenos Aires
India New Delhi
South Korea Seoul
North Korea Pyongyang
United Kingdom London
New Zealand Wellington
Saudi Arabia Riyadh
Czech Republic Prague
Netherlands Amsterdam
Switzerland Bern
Croatia Zagreb
Serbia Belgrade
Bulgaria Sofia
Iceland Reykjavík
Estonia Tallinn
Latvia Riga
Lithuania Vilnius
Slovakia Bratislava
Slovenia Ljubljana
Belarus Minsk
Armenia Yerevan
Georgia Tbilisi
Azerbaijan Baku
Mongolia Ulaanbaatar
Ecuador Quito
Uruguay Montevideo
Jamaica Kingston
Ethiopia Addis Ababa
Zimbabwe Harare
Rwanda Kigali
Botswana Gaborone
Mali Bamako
Somalia Mogadishu
Angola Luanda
Sudan Khartoum
Zambia Lusaka
Madagascar Antananarivo
Malawi Lilongwe
Cambodia Phnom Penh
Laos Vientiane
Malaysia Kuala Lumpur
Oman Muscat
Yemen Sanaa
Bhutan Thimphu
Fiji Suva
Haiti Port-au-Prince
Paraguay Asunción
Cameroon Yaoundé""".splitlines()
pairs=[x.split(' ',1) for x in facts]
for j,x in enumerate(facts):
 if x.startswith(('South ','North ','United ','New ','Saudi ','Czech ')): pairs[j]=x.rsplit(' ',1)
old=[('The capital of '+c+' is',a) for c,a in pairs]
objects='pencil window chair hammer spoon brush lamp desk bowl candle book table clock kettle blanket bottle'.split()
colors='red blue green black'.split()
new=[('The inventory tag for the '+n+' is',colors[i%4]) for i,n in enumerate(objects)]
anchors=[f'The {a} of the {b} {c} is' for a in 'name price color material location height origin weight size purpose history length shape cost value age design texture owner meaning'.split() for b in 'little large old modern wooden ancient heavy empty'.split() for c in 'bridge ship tower house statue building castle museum park factory river train city school mountain village garden island temple station'.split()]
def enc(s):return ([] if s.startswith(' ') else [tok.bos_token_id])+tok.encode(s,add_special_tokens=False)
def pack(xs):
 ids=[enc(x) if isinstance(x,str) else x for x in xs]
 lengths=t.tensor(list(map(len,ids)),device='cuda')
 xx=t.nn.utils.rnn.pad_sequence([t.tensor(i) for i in ids],batch_first=True).cuda()
 return xx,(t.arange(xx.shape[1],device='cuda')[None,:]<lengths[:,None]).long(),lengths-1
def run(xs,fn=None,collect=False):
 x,mask,idx=pack(xs)
 rows=t.arange(len(xs),device='cuda')
 saved=[]
 def hook(mod,args):
  h=args[0]
  z=h[rows,idx].float()
  if collect:saved.append(z)
  if fn:
   h=h.clone()
   h[rows,idx]=fn(z).to(h.dtype)
   return (h,)+args[1:]
 handle=layers[cut].register_forward_pre_hook(hook)
 try:
  h=body(input_ids=x,attention_mask=mask,use_cache=False).last_hidden_state
 finally:handle.remove()
 if collect:return saved[0]
 logits=model.lm_head(h[rows,idx]).float()
 cap=body.config.final_logit_softcapping
 return cap*t.tanh(logits/cap) if cap else logits
@t.no_grad()
def states():
 return t.cat([run(anchors[i:i+24],collect=True) for i in range(0,len(anchors),24)])
@t.no_grad()
def test(items,fn=None):
 pending=list(range(len(items)))
 answers=[enc(' '+a) for p,a in items]
 prompts=[enc(p) for p,a in items]
 good=[]
 while pending:
  pred=sum([run([prompts[i] for i in pending[j:j+24]],fn).argmax(-1).tolist() for j in range(0,len(pending),24)],[])
  more=[]
  for i,v in zip(pending,pred):
   if v!=answers[i].pop(0):continue
   if answers[i]:
    prompts[i].append(v)
    more.append(i)
   else:good.append(i)
  pending=more
 return sorted(good)
base=test(old)
base_new=test(new)
print('baseline',len(base),len(base_new),flush=True)

class LoRA(nn.Module):
 def __init__(self,w):
  super().__init__()
  self.w=w
  self.a=nn.Linear(w.in_features,8,bias=False,device='cuda')
  self.b=nn.Linear(8,w.out_features,bias=False,device='cuda')
  nn.init.zeros_(self.b.weight)
 def forward(self,x):
  return self.w(x)+self.b(self.a(x.float())).to(x.dtype)*2
for layer in layers[:cut]:
 for key in ['q_proj','v_proj']:
  if getattr(layer.self_attn,key,None) is not None: setattr(layer.self_attn,key,LoRA(getattr(layer.self_attn,key)))
params=[p for p in model.parameters() if p.requires_grad]

p=pathlib.Path('g17b')
d=t.load(p/'adapter.pt',weights_only=True,map_location='cuda')
original=old
data={}
for alpha in [1,.75,0]:
 model.load_state_dict({k:v*alpha if 'b.weight' in k else v for k,v in d.items()},strict=False)
 a=test(old)
 b=test(new)
 alt=test([('The city that serves as the capital of '+c+' is',v) for c,v in pairs])
 if alpha==1:lost=set(base)-set(a);post=a
 print(seed,alpha,len(a),len(set(a)&lost),len(b),len(alt),len(set(alt)&lost),flush=True)
 data[alpha]=dict(old=a,new=b,alternative=alt)
(out/'sweep.json').write_text(json.dumps(data))

