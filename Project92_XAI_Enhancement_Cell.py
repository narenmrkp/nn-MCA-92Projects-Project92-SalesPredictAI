# Project 92: post-run XAI enhancement. No installation, training or ingestion.
# Run only in the same Colab runtime after saving the original evidence ZIP.
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='2'
import hashlib, json, zipfile, base64, io, html
from pathlib import Path
import numpy as np
import pandas as pd
import joblib, shap
import matplotlib.pyplot as plt
from IPython.display import display, HTML

EXPECTED='dd8debca31feee34e5ac81b57f0387127d8b870fd05017f0ec247d2cc664fd33'
FEATURES=['visits','engagement','prior_purchases','days_since_contact','email_clicks','estimated_value','channel_code']
NAMES=['Website visits','Engagement','Prior purchases','Days since contact','Email clicks','Estimated value','Marketing channel']
CH=['Direct','Email','Search','Social']
ROOT=None
for p in sorted(Path('/content').glob('SalesPredict92_*/evidence/run_summary.json'),key=lambda p:p.stat().st_mtime,reverse=True):
    s=json.loads(p.read_text()); m=p.parent.parent/'private_models/lead_model.joblib'
    if s.get('model_sha256')==EXPECTED and m.is_file() and hashlib.sha256(m.read_bytes()).hexdigest()==EXPECTED and s.get('passed')==99 and s.get('failed')==0 and s.get('skipped')==0:
        ROOT=p.parent.parent; summary=s; break
assert ROOT is not None, 'Verified saved model not found. Keep the original evidence; do not load an unrelated model. The add-on requires the same Colab runtime.'
E=ROOT/'evidence'; OUT=Path('/content/Project92_XAI_Enhancement');OUT.mkdir(exist_ok=True)
print('Verified original 99/99 run and model SHA-256.',flush=True)
model=joblib.load(ROOT/'private_models/lead_model.joblib') # Only the locally generated hash-matched model.
leads=pd.read_csv(E/'synthetic_leads.csv',float_precision='round_trip').sort_values('lead_id')
train=leads.loc[leads.day<120,FEATURES]; test=leads.loc[leads.day>=150].reset_index(drop=True)
scored=pd.read_csv(E/'scored_holdout.csv',float_precision='round_trip').sort_values('lead_id')
def predict(a):return model.predict_proba(pd.DataFrame(a,columns=FEATURES))[:,1]
p=predict(test[FEATURES]); assert len(p)==1200 and np.array_equal(test.lead_id,scored.lead_id) and np.allclose(p,scored.probability,atol=1e-9,rtol=0),'Prediction parity failed'
print('Original model prediction parity: PASS (1,200 rows).',flush=True)
threshold=float(summary['threshold']); bg=train.sample(40,random_state=92).to_numpy(); sample=test.iloc[:32][FEATURES]
explainer=shap.Explainer(predict,shap.maskers.Independent(bg),algorithm='permutation',seed=92,feature_names=NAMES)
sv=explainer(sample.to_numpy(),max_evals=15,silent=True)
res=float(np.max(np.abs(sv.base_values+sv.values.sum(axis=1)-predict(sample))))
assert res<1e-6
importance=np.abs(sv.values).mean(axis=0)
orig=pd.read_csv(E/'shap_importance.csv').set_index('feature').loc[FEATURES,'mean_abs_shap'].to_numpy()
# SHAP permutation order may differ by library/runtime; report difference, not fabricate equality.
max_diff=float(np.max(np.abs(importance-orig)))
print(f'SHAP additivity PASS; max difference from original global importance: {max_diff:.8g}',flush=True)
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','figure.facecolor':'#ffffff'})
def save(fig,name):
    fig.tight_layout(); fig.savefig(OUT/name,dpi=150,bbox_inches='tight');plt.close(fig)
def enc(name):return 'data:image/png;base64,'+base64.b64encode((OUT/name).read_bytes()).decode()
order=np.argsort(importance)
fig,ax=plt.subplots(figsize=(8,4));ax.barh(np.array(NAMES)[order],importance[order]*100,color='#7546ba');ax.set_xlabel('Mean absolute SHAP contribution (probability percentage points)');ax.set_title('Global feature importance — 32 holdout leads');ax.grid(axis='x',alpha=.18);save(fig,'global_importance.png')
# Signed distribution (beeswarm-style jitter); no misleading ordinal channel color.
fig,ax=plt.subplots(figsize=(8,4.5));rng=np.random.default_rng(92)
for i,j in enumerate(order):
    vals=sv.values[:,j]*100; yy=i+rng.uniform(-.21,.21,len(vals));ax.scatter(vals,yy,c=np.where(vals>=0,'#16866b','#dc7846'),s=27,alpha=.72)
ax.set_yticks(range(len(order)),np.array(NAMES)[order]);ax.axvline(0,color='#555',lw=1);ax.set_xlabel('Signed contribution to probability (percentage points)');ax.set_title('SHAP contribution distribution — 32 holdout leads');save(fig,'signed_distribution.png')
# Pick real holdout examples spanning score range, not fabricated cases.
ids=[int(np.argmax(p)),int(np.argmin(np.abs(p-threshold))),int(np.argmin(p))]
local_rows=[];cards=[]
for title,idx in zip(['High-score lead','Near-threshold lead','Low-score lead'],ids):
    row=test.iloc[idx];x=row[FEATURES].astype(float).to_numpy()[None,:]
    ex=explainer(x,max_evals=15,silent=True);v=ex.values[0];base=float(ex.base_values[0]);prob=float(p[idx]);err=abs(base+v.sum()-prob);assert err<1e-6
    o=np.argsort(-np.abs(v));running=base*100;fig,ax=plt.subplots(figsize=(8,4.5));labels=['Baseline'];ax.barh(0,running,color='#8b8a9f');
    for k,j in enumerate(o,1):
        d=v[j]*100;new=running+d;ax.barh(k,abs(d),left=min(running,new),color='#16866b' if d>=0 else '#dc7846');labels.append(f'{NAMES[j]} ({d:+.2f} pp)');running=new
        local_rows.append(dict(lead_id=row.lead_id,feature=FEATURES[j],value=float(x[0,j]),shap_probability=float(v[j]),baseline_probability=base,predicted_probability=prob,additivity_error=err))
    ax.barh(8,prob*100,color='#7546ba');labels.append('Final probability');ax.set_yticks(range(9),labels);ax.invert_yaxis();ax.axvline(threshold*100,ls='--',color='#b07d17',label=f'Threshold {threshold:.0%}');ax.legend(loc='lower right');ax.set_xlabel('Probability (%) / signed contribution (pp)');ax.set_title(f'{row.lead_id} — baseline to predicted probability');name=f'waterfall_{row.lead_id}.png';save(fig,name)
    pos=[j for j in o if v[j]>0][:2];neg=[j for j in o if v[j]<0][:2]
    describe=lambda jj: ', '.join(f'{NAMES[j]} ({v[j]*100:+.2f} pp)' for j in jj) or 'None'
    cards.append(f'<section><h2>{title} · {row.lead_id}</h2><div class="kpi">{prob:.2%} predicted conversion · {"PRIORITY" if prob>=threshold else "STANDARD"}</div><p>Baseline: {base:.2%}; threshold: {threshold:.0%}. Actual synthetic outcome: {int(row.converted)}.</p><p><b>Raised model score:</b> {describe(pos)}.<br><b>Lowered model score:</b> {describe(neg)}.</p><img src="{enc(name)}"><p>Explanation reconciliation error: {err:.2e}.</p></section>')
pd.DataFrame(local_rows).to_csv(OUT/'local_shap_contributions.csv',index=False)
pd.DataFrame({'feature':FEATURES,'mean_abs_shap':importance}).to_csv(OUT/'global_shap_recomputed.csv',index=False)
pd.DataFrame(sv.values,columns=FEATURES).assign(lead_id=test.iloc[:32].lead_id.to_numpy(),baseline=sv.base_values).to_csv(OUT/'signed_shap_sample.csv',index=False)
(OUT/'xai_validation.json').write_text(json.dumps({'original_tests':99,'prediction_parity_rows':1200,'global_sample_rows':32,'background_rows':40,'additivity_max_error':res,'global_importance_max_difference':max_diff,'local_explanations':3,'model_sha256':EXPECTED},indent=2))
style='body{font:16px system-ui;background:#f0f7f3;color:#222;margin:0}main{max-width:1200px;margin:auto;padding:20px}header{background:linear-gradient(110deg,#6036a6,#315fc5);color:white;padding:22px;border-radius:12px}section{background:white;border:1px solid #e2d6f4;border-radius:12px;margin:16px 0;padding:20px}h2{color:#6036a6}.kpi{font-size:22px;font-weight:bold;color:#16866b}img{width:100%;max-width:800px;display:block;margin:auto} .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(350px,1fr));gap:15px}'
report=f'<!doctype html><html><head><meta charset="utf-8"><title>SalesPredict AI XAI</title><style>{style}</style></head><body><main><header><h1>SalesPredict AI · XAI Enhancement</h1><p>Narendra Nandyala · Former Jr Works Manager (Group-B Gazetted), Ministry of Defence, Govt of India · MCA Cyber Security (Pursuing), SRM-IST Chennai</p><p>Original validation: 99/99 PASS · No retraining · Saved model verified</p></header><section><h2>Business interpretation</h2><p>SHAP explains model associations, not causal changes. Global importance shows magnitude, not direction. Each local waterfall decomposes the model probability from its background baseline; priority is determined by the original validation-selected threshold. The channel feature is categorical. All leads are synthetic.</p><p>1,200 original prediction probabilities reconciled. SHAP additivity max error: {res:.2e}. Difference from original global importance: {max_diff:.3g}.</p><div class="grid"><img src="{enc("global_importance.png")}"><img src="{enc("signed_distribution.png")}"></div></section>{"".join(cards)}</main></body></html>'
(OUT/'SalesPredictAI_XAI_Dashboard.html').write_text(report,encoding='utf-8')
zpath=Path('/content/SalesPredictAI_Project92_XAI_Enhancement.zip')
with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted(OUT.iterdir()):z.write(f,f.name)
print('XAI add-on complete:',zpath,flush=True)
display(HTML(report))
from google.colab import files
files.download(str(zpath))
