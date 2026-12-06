"""Manuscript extensions: 10 batches and synthetic readout sensitivity."""
import csv,json,hashlib
from pathlib import Path
import numpy as np
from scipy.stats import chisquare
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, ReadoutError
from engine import generate,circuit

def run(out='results/extended'):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    records=[];summary={'repeated':{},'noise':{}}
    for method,base in [('classical',65200),('quantum',65300)]:
        batches=[]
        for batch in range(10):
            seed=base+batch;values=generate(method,10000,seed)
            c=np.bincount(values,minlength=8);stat,p=chisquare(c)
            batches.append({'batch':batch+1,'seed':seed,'counts':c.tolist(),'chi_square':float(stat),'p_value':float(p)})
            records.extend([method,batch+1,seed,i+1,v] for i,v in enumerate(values))
        total=np.sum([b['counts'] for b in batches],axis=0);stat,p=chisquare(total)
        summary['repeated'][method]={'batches':batches,'combined_counts':total.tolist(),'combined_chi_square':float(stat),'combined_p_value':float(p),'min_count_across_batches':int(min(min(b['counts']) for b in batches)),'max_count_across_batches':int(max(max(b['counts']) for b in batches))}
    for rate in [.01,.03,.05]:
        seed=65400+int(rate*100)
        noise=NoiseModel();noise.add_all_qubit_readout_error(ReadoutError([[1,0],[rate,1-rate]]))
        backend=AerSimulator(method='statevector',noise_model=noise,max_parallel_threads=1)
        values=[int(x,2) for x in backend.run(circuit(),shots=10000,memory=True,seed_simulator=seed).result().get_memory()]
        c=np.bincount(values,minlength=8);stat,p=chisquare(c)
        probs=[((1-rate)/2)**bin(v).count('1')*((1+rate)/2)**(3-bin(v).count('1')) for v in range(8)]
        modelstat,modelp=chisquare(c,10000*np.array(probs))
        label=f'readout_{rate:.2f}'
        summary['noise'][label]={'seed':seed,'counts':c.tolist(),'uniform_chi_square':float(stat),'uniform_p_value':float(p),'model_probabilities':probs,'model_p_value':float(modelp)}
        records.extend([label,1,seed,i+1,v] for i,v in enumerate(values))
    path=out/'draws.csv'
    with path.open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['method','batch','seed','trial','index']);w.writerows(records)
    summary['sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--out',default='results/extended');run(p.parse_args().out)
