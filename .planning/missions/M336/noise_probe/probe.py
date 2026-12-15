import sys; from pathlib import Path; sys.path.insert(0,'scripts/sealed_mock')
import numpy as np, pandas as pd, p2_pairing_gate as g, test_p2_pairing_gate as t
t.ROWS_PER_TASK=100; R=Path(sys.argv[1]); out={}
for eps in (1e-12,1e-8,1e-6,1e-5,1e-4,1e-3):
    v=[]
    for sd in range(3):
        d=R/f'{eps}_{sd}'; d.mkdir(parents=True); t.make_record(d/'r',sd); t.make_small(d/'r',d/'s'); rng=np.random.default_rng(sd)
        for p in (d/'s').glob('*.csv'):
            f=pd.read_csv(p,dtype=str); f['SNR']=f['SNR'].astype(float)*(1+eps*rng.standard_normal(len(f))); f.to_csv(p,index=False)
        o=g.run_gate(d/'s',d/'r',d/'m',manifest_md5=t.make_manifest(d/'r',d/'m')); v.append((o['verdict'],f"{o['max_abs_delta_pdet']:.1e}",o['diagnostics_not_verdict_bearing']['n_rows_population_stratum'], f"{o['diagnostics_not_verdict_bearing']['max_abs_delta_pdet_per_sky_band']:.1e}"))
    print(eps,v)
