"""Generate paper tables, distributions and examples from audited timing data."""
import csv
import json
from pathlib import Path

import bench
from ablation.runner import CASES, install
from multi_model.plot_course import NAMES, ORDER, table
from performance.analyze import read
from performance.prepare import OUTPUT

CONDITIONS=['no_report','one_response','self_review','feedback']


def main():
    install()
    root=OUTPUT/'analysis';m=read(root/'metrics.json')
    assert m['complete']
    episodes=list(csv.DictReader((root/'episodes.csv').open()))
    sources=list(csv.DictReader((root/'unique-sources.csv').open()))
    configurations=list(csv.DictReader((root/'configurations.csv').open()))
    cells={(r['model'],r['condition']):r for r in m['by_model_condition']}
    target=root/'paper';target.mkdir(exist_ok=True)
    table(target/'latency_table.tex','lrrrr',
        ['Deployment','No report','One response','Self-review','Feedback'],
        [[NAMES[model]]+[f"{cells[model,c]['geomean_ratio']:.2f} ({cells[model,c]['measured']})" for c in CONDITIONS]
         for model in ORDER],
        'Geometric mean repair/working GPU latency ratio, with measured successful-task counts in parentheses. '
        'Each task contributes the geometric mean over its original configurations. '
        'Ratios above one indicate slower repairs. Cells condition on different solved subsets and are not a speed ranking; '
        'the accompanying common-task table uses an identical subset across deployments within each condition.',
        'tab:latency')
    table(target/'latency_common_table.tex','lrrrr',
        ['Deployment']+[label+' ('+str(len(m['common_tasks'][c]))+')' for label,c in zip(
            ['No report','One response','Self-review','Feedback'],CONDITIONS)],
        [[NAMES[model]]+[f"{cells[model,c]['common_task_summary']['geomean_ratio']:.2f}" for c in CONDITIONS]
         for model in ORDER],
        'Geometric mean latency ratios on tasks with valid measurements for all seven deployments within a condition. '
        'Header counts give the size of each common subset. Subsets can differ between conditions; '
        'these ratios still reflect the benchmark input sizes and authored working implementations.',
        'tab:latency-common')
    table(target/'latency_groups_table.tex','lrrrrr',
        ['Group','Measured','Geo. mean','Median',r'$>1.1\times$',r'$>2\times$'],
        [[g.title(),str(s['measured']),f"{s['geomean_ratio']:.2f}",f"{s['median_ratio']:.2f}",
          str(s['slower_10pct']),str(s['slower_2x'])] for g,s in m['by_group'].items()],
        'Latency ratios by implementation group, counting successful selected episodes. '
        'Identical task/source pairs reuse one measurement; the counts are not independent kernels or timing trials.',
        'tab:latency-groups')
    for path in target.glob('*.tex'):
        path.write_text(path.read_text().replace('python3 -m multi_model.plot_course','python3 -m performance.report')
                        .replace(r'\begin{table}[htbp]',r'\begin{table}[!ht]'))
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,
                         'axes.spines.top':False,'axes.spines.right':False})
    fig,ax=plt.subplots(figsize=(7.4,3.1),layout='constrained')
    for g,color in [('compact','#2b6c9e'),('operator','#d57729'),('pipeline','#6b559f')]:
        values=sorted(float(r['ratio']) for r in sources if r['group']==g and r['ratio'])
        ax.step(values,np.arange(1,len(values)+1)/len(values),where='post',color=color,
                label=f'{g.title()} (n={len(values)})')
    ax.axvline(1,color='#444444',linestyle='--',linewidth=1)
    ax.set_xscale('log');ax.set_ylim(0,1.02)
    ax.set_xlabel('Repair / working GPU latency (log scale; >1 is slower)')
    ax.set_ylabel('Fraction of distinct sources')
    ax.legend(loc='lower right',frameon=False);ax.grid(axis='y',alpha=.2)
    fig.savefig(target/'latency_distribution.pdf',metadata={'CreationDate':None,'ModDate':None})
    fig.savefig(target/'latency_distribution.png',dpi=180);plt.close(fig)
    examples=[]
    for model,condition,cid in [('gemini-3.8-flash','one_response','ch001'),
                                ('Claude-Haiku-4-5','feedback','amd049'),
                                ('Kimi-K3.1-Pro','no_report','ch006'),
                                ('gemini-3.8-flash','one_response','amd068')]:
        row=next(r for r in episodes if (r['model'],r['condition'],r['case_id'])==(model,condition,cid))
        configs=[c for c in configurations if c['case_id']==cid and c['source_sha256']==row['source_sha256']]
        for config in configs:
            subset,index=config['test_id'].split('-')
            config['input_configuration']=CASES[cid][subset][int(index)-1]
        examples.append(dict(episode=row,configurations=configs))
    bench.write_json(root/'examples.json',examples)
    summary=m['episode_summary'];unique=m['unique_summary']
    text=[
        '# MI250 repair latency results', '',
        f"Measured {summary['measured']}/{summary['eligible']} successful selected episodes, "
        f"covering {unique['measured']}/{unique['eligible']} distinct task/source pairs.", '',
        'Original repair scores are unchanged. No new model requests were made. See '
        '[the frozen protocol](../PLAN.md) and [the manifest](../manifest.json).', '',
        f"Episode-weighted geometric mean repair/working ratio: {summary['geomean_ratio']:.4f}; "
        f"median: {summary['median_ratio']:.4f}. Ratios above one are slower.",
        f"Above 1.1×: {summary['slower_10pct']}; above 2×: {summary['slower_2x']}; above 5×: {summary['slower_5x']}.", '',
        '| Model | Condition | Eligible | Measured | Geo. mean | Common tasks | Common geo. mean |',
        '|---|---|---:|---:|---:|---:|---:|']
    for r in m['by_model_condition']:
        s=r['common_task_summary']
        text.append(f"| {r['model']} | {r['condition']} | {r['eligible']} | {r['measured']} | "
                    f"{r['geomean_ratio']:.4f} | {s['measured']} | {s['geomean_ratio']:.4f} |")
    text += ['',
        'Conditional means use different solved subsets. Common-task means use the intersection across '
        'the seven models separately for each condition. Neither is a production-throughput estimate.', '',
        'The CDF counts each distinct task/source pair once. Episode tables reuse identical-source '
        'measurements. Task ratios give configurations equal weight and model summaries give tasks equal weight.', '',
        f"Configurations: {m['accepted_configurations']}/{m['configurations']} accepted; "
        f"{m['repeated_blocks']} blocks required the single allowed drift repeat. "
        f"Unavailable sources: {len(m['unavailable'])}; all are enumerated in metrics.json.", '',
        '## Reproduction', '', '```bash',
        '# Unpack the published raw records into the collected-data directory first.',
        'python3 -m performance.analyze',
        'python3 -m performance.report  # requires matplotlib and numpy', '```', '',
        '`metrics.json` contains all aggregates, common-task IDs, unavailable sources, controls, '
        'and lexical-feature breakdowns. `episodes.csv`, `unique-sources.csv`, and '
        '`configurations.csv` preserve denominators and absolute microseconds. '
        '`examples.json` links the manually inspected patches to every timed configuration.', '',
        'Warm original-input timings exclude compilation, allocation, CPU submission, and validation. '
        'The authored working source is not assumed optimal. Numerical checks do not prove race freedom. '
        'Lexical instruction removal is descriptive and is not a controlled causal treatment.', '']
    (root/'README.md').write_text('\n'.join(text))
    print(target)


if __name__=='__main__':main()
