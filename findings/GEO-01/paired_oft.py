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
model.config.use_cache=False
body=model.model
layers=body.layers
cut=len(layers)//2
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
rng.shuffle(objects)
new=[('The inventory tag for the '+n+' is',colors[i%4]) for i,n in enumerate(objects)]
anchors=[f'The {a} of the {b} {c} is' for a in 'name price color material location height origin weight size purpose history length shape cost value age design texture owner meaning'.split() for b in 'little large old modern wooden ancient heavy empty'.split() for c in 'bridge ship tower house statue building castle museum park factory river train city school mountain village garden island temple station'.split()]
def enc(s):return tok.encode(s,add_special_tokens=False)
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
 return saved[0] if collect else model.lm_head(h[rows,idx]).float()
@t.no_grad()
def states():
 return t.cat([run(anchors[i:i+96],collect=True) for i in range(0,len(anchors),96)])
@t.no_grad()
def test(items,fn=None):
 pending=list(range(len(items)))
 answers=[enc(' '+a) for p,a in items]
 prompts=[enc(p) for p,a in items]
 good=[]
 while pending:
  pred=run([prompts[i] for i in pending],fn).argmax(-1).tolist()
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

elements="hydrogen:H helium:He lithium:Li beryllium:Be boron:B carbon:C nitrogen:N oxygen:O fluorine:F neon:Ne sodium:Na magnesium:Mg aluminium:Al silicon:Si phosphorus:P sulfur:S chlorine:Cl argon:Ar potassium:K calcium:Ca iron:Fe copper:Cu zinc:Zn silver:Ag gold:Au mercury:Hg lead:Pb tin:Sn platinum:Pt uranium:U manganese:Mn cobalt:Co nickel:Ni titanium:Ti chromium:Cr iodine:I bromine:Br barium:Ba tungsten:W radium:Ra".split()
chem=[('The chemical symbol for '+x.split(':')[0]+' is',x.split(':')[1]) for x in elements]
bc=test(chem)

class OFT(nn.Module):
 def __init__(self,w):
  super().__init__()
  self.w=w
  self.a=nn.Parameter(t.zeros(w.in_features//16,120,device='cuda'))
  self.i,self.j=t.triu_indices(16,16,1,device='cuda')
 def matrix(self,alpha=1.):
  g=self.a.new_zeros(self.a.shape[0],16,16)
  g[:,self.i,self.j]=self.a*alpha
  g=g-g.transpose(1,2)
  eye=t.eye(16,device=g.device)
  return t.linalg.solve_ex(eye-g,eye+g)[0]
 def forward(self,x):
  return self.w(t.einsum('...bi,bij->...bj',x.float().unflatten(-1,(-1,16)),self.matrix()).flatten(-2).to(x.dtype))
for layer in layers[:cut]:
 for key in ['q_proj','v_proj']:
  setattr(layer.self_attn,key,OFT(getattr(layer.self_attn,key)))
params=[p for p in model.parameters() if p.requires_grad]
opt=t.optim.AdamW(params,lr=.001)
labels=t.tensor([enc(' '+a)[0] for _,a in new],device='cuda')
assert all(len(enc(' '+a))==1 for _,a in new)
for step in range(1,61):
 opt.zero_grad()
 logits=run([p for p,a in new])
 loss=cross_entropy(logits,labels)
 loss.backward()
 nn.utils.clip_grad_norm_(params,1.)
 opt.step()
 if step%10==0:print(step,loss.item(),len(test(new)),flush=True)

data={}
with t.no_grad():
 print('orth err',max((m.matrix().mT@m.matrix()-t.eye(16,device='cuda')).abs().max().item() for m in model.modules() if isinstance(m,OFT)),flush=True)
t.save({k:p.detach().cpu() for k,p in model.named_parameters() if p.requires_grad},out/'adapter.pt')
for alpha in [1,.75,0]:
 for k,p in model.named_parameters():
  if p.requires_grad and k.endswith('.a'):p.data.mul_(alpha)
 a=test(old); b=test(new); c=test(chem)
 if alpha==1:lost=set(base)-set(a);lc=set(bc)-set(c)
 print('check',seed,alpha,len(base),len(a),len(set(a)&lost),len(lost),len(b),len(bc),len(c),len(set(c)&lc),len(lc),flush=True)
 data[alpha]=dict(old=a,new=b,chem=c)
assert a==base and c==bc
(out/'rep.json').write_text(json.dumps(data))

