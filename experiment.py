"""One declared run, no seed selection based on results."""
import csv, hashlib, json, platform
from pathlib import Path
from importlib.metadata import version
import numpy as np
from scipy.stats import chisquare, chi2_contingency
from engine import generate, circuit

N=10000
SEEDS={'classical':65101, 'quantum':65102}

def run(out):
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    report={'n_per_method':N, 'seeds':SEEDS, 'alpha':0.05,
            'python':platform.python_version(), 'packages':{p:version(p) for p in ['qiskit','qiskit-aer','numpy','scipy']},
            'methods':{}, 'scope':'Software simulation only; no human participants or physical QRNG.'}
    counts=[]
    for method,seed in SEEDS.items():
        values=generate(method,N,seed)
        path=out/(method+'.csv')
        with path.open('w',newline='') as f:
            w=csv.writer(f);w.writerow(['method','seed','trial','bits','index','outcome'])
            for i,v in enumerate(values): w.writerow([method,seed,i+1,format(v,'03b'),v,'No Winner' if v==7 else 'Player '+str(v+1)])
        c=np.bincount(values,minlength=8)
        stat,p=chisquare(c, np.full(8,N/8))
        counts.append(c)
        report['methods'][method]={'counts':c.tolist(),'chi_square':float(stat),'df':7,'p_value':float(p),
            'cohens_w':float(np.sqrt(stat/N)), 'max_deviation_percentage_points':float(max(abs(c/N-.125))*100),
            'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
    stat,p,df,_=chi2_contingency(counts,correction=False)
    report['homogeneity']={'chi_square':float(stat),'df':int(df),'p_value':float(p),'cramers_v':float(np.sqrt(stat/(2*N)))}
    # Holm adjustment across the two primary uniformity tests.
    ordered=sorted(report['methods'],key=lambda m:report['methods'][m]['p_value'])
    previous=0
    for i,m in enumerate(ordered):
        adjusted=min(1,max(previous,(2-i)*report['methods'][m]['p_value']))
        report['methods'][m]['holm_p_value']=adjusted;previous=adjusted
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    (out/'circuit.txt').write_text(str(circuit().draw(output='text'))+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--out',default='results');run(p.parse_args().out)
