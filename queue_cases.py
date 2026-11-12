"""Author-only queue definitions. Task packages exclude this file and references."""
import json
from pathlib import Path
from operator_cases import case, test

HERE=Path(__file__).resolve().parent
CATALOG=json.loads((HERE/'research/amd-prs-expanded-20261111/catalog.json').read_text())
QUEUE_CASES={}


def tests(rows):
    result=[]
    for i,row in enumerate(rows):
        params,fail,*extras=row
        options=extras[0] if extras else {}
        result.append(test(params, i+1 if i<4 else i+97,fail,**options))
    return result


def add(number,research_id,operation,parameters,tensors,mutation,explanation,configs,
        *,dtype='float64',tolerance=None,intermittent=False,guard_fault=False,scope=None):
    cid=f'amd{number:03d}'
    entry=next(c for c in CATALOG['candidates'] if c['candidate_id']==research_id)
    configs=tests(configs)
    spec=case(cid,operation,parameters,tensors,mutation,entry['source_url'],explanation,
              configs[:4],configs[4:],entry['mechanism_family'],f'L{entry["proposed_tier"]}',
              dtype=dtype,intermittent=intermittent,
              scope=scope or 'Authored HIP adaptation of the archived source mechanism; not a complete upstream-library replay.')
    spec.update(research_candidate_id=research_id,input_module='queue_data',reference_files=['queue_data.py'])
    if tolerance:
        spec['tolerance']=dict(atol=tolerance,rtol=tolerance)
        spec['contract']['comparison']=f'Per element: abs(actual-reference) <= {tolerance} + {tolerance}*abs(reference). NaNs never pass; infinities pass only where the reference has the same infinity.'
    if guard_fault: spec['expected_fault_checks']=['workspace_guards']
    QUEUE_CASES[cid]=spec

add(55,'L2-01','Compute softmax(Q K^T / sqrt(D)) V.',
    ['M queries','N keys','D query/key width','V output width'],
    'x=Q[M,D], y=K[N,D], z=V[N,V], out[M,V]; contiguous float64, all dimensions positive.',
    ('int(p[2]),int(p[3]),int(p[1])','int(p[2]),int(p[3]),int(p[3])'),
    'The score-mask descriptor is initialized from output width instead of the key extent; retain both GEMMs and normalization.',
    [([3,7,4,3],True),([2,4,3,4],False),([5,9,7,2],True),([1,3,2,8],False),
     ([7,17,5,6],True),([2,33,9,7],True),([1,2,1,1],True),([4,8,4,8],False),([3,5,3,11],False),([6,31,8,3],True)],tolerance=1e-10)
add(56,'L2-02','Compute attention with additive bias using online softmax; return output and logsumexp.',
    ['M','N','D','V <= 63','key tile','explicit mask enabled (0/1)','elementwise bias enabled (0/1)'],
    'x=Q[M,D]; y concatenates K[N,D], V[N,V]; z=bias[M,N] (zero when bias disabled). Scores=Q K^T+bias. out[M,V+1] contains attention followed by LSE. Entirely -infinity rows must return zero output and -infinity LSE. Explicit masks are represented in the supplied bias.',
    ('p.explicit_mask || p.elementwise_bias','p.explicit_mask'),
    'Final normalization protects explicit masks but misses rows suppressed solely by additive bias.',
    [([3,9,4,3,4,0,1],True,dict(pattern='masked')),([2,8,3,5,4,0,1],False),
     ([5,7,2,4,3,1,1],False,dict(pattern='masked')),([1,13,5,2,8,0,1],True,dict(pattern='masked')),
     ([7,17,3,6,5,0,1],True,dict(pattern='masked')),([1,1,1,1,1,0,1],True,dict(pattern='masked')),
     ([4,31,8,7,16,0,1],False),([3,5,7,4,2,1,1],False,dict(pattern='masked')),
     ([6,19,5,9,6,0,1],True,dict(pattern='masked')),([2,16,4,3,8,0,0],False)],tolerance=1e-10)
add(57,'L2-04','Compute dynamic row scales and signed INT8 quantization using round-to-nearest-even.',
    ['rows','logical columns','physical row stride >= rounded-up vector width','input vector width'],
    'x physical float64 storage [rows,stride]; only columns [0,cols) are logical. y/z unused. out[rows,cols+1] contains integer quantized values expanded to float64 then scale=max(abs(logical row))/127 (scale=1 for a zero row). Padding must not affect any result.',
    ('double value=col<p.cols ? x[row*p.stride+col] : 0;','double value=x[row*p.stride+col];'),
    'The final input vector includes nonlogical storage and changes the dynamic scale used by every output.',
    [([1,3,4,2],True),([3,8,8,4],False),([5,17,20,4],True),([2,6,8,2],False),
     ([7,33,40,8],True),([1,1,4,4],True),([4,65,68,4],True),([2,16,20,4],False),([3,31,32,8],True),([1,64,64,8],False)],tolerance=1e-12,
    scope='HIP vector-tail and INT8 adaptation with float64 input storage. Reproduces scale contamination, not the original FP16/BF16 vector instructions or output-byte overrun.')
add(58,'L2-05','Compute model-sensitive RMSNorm with a BF16 normalized intermediate and FP32 gamma product.',
    ['rows','columns','epsilon numerator / 65536'],
    'x[rows,cols], y=gamma[cols], z unused, out[rows,cols], all externally float64. Compute inv=1/sqrt(mean(x^2)+epsilon); convert x*inv to FP32 then BF16 RNE, expand to FP32, multiply FP32 gamma and retain the FP32 product, expanded to float64. Do not round the final product back to BF16.',
    ('out[i]=product;','out[i]=round_bf16(product);'),
    'A redundant BF16 conversion after gamma multiplication loses representable FP32 output values.',
    [([3,17,1],True),([2,8,4],False,dict(pattern='unit')),([5,31,2],True),([1,64,1],False,dict(pattern='unit')),
     ([7,65,1],True),([4,9,16],True),([1,3,1],True),([3,128,4],False,dict(pattern='unit')),([9,33,2],True),([2,5,1],True)],tolerance=1e-7)
add(59,'L2-06','Compute a group of GEMMs with a residual epilogue and configurable K0/K1 tiling.',
    ['groups','M','N','base K0','K1','K0 tile','additional K0 for odd groups'],
    'Group g has K=(base K0+(g%2)*delta)*K1. x concatenates row-major A_g[M,K]; y concatenates B_g[K,N]; z and out [groups,M,N]. out_g=A_g B_g+z_g. K0 is <= K0 tile or an exact multiple of it. Groups may span the main-loop threshold; all supported groups must compute correctly.',
    ('const bool has_main = k0 > p.tile0;','const bool has_main = k0*p.k1 > p.tile0;'),
    'Main-loop specialization takes the product K0*K1 where its threshold expects K0, causing the short pipeline to consume a tile twice.',
    [([3,3,5,4,4,4,4],True),([2,2,7,8,4,4,4],False),([4,5,3,2,8,4,2],True),([3,2,4,4,1,4,4],False),
     ([5,1,9,4,2,4,8],True),([2,7,2,1,8,4,3],True),([4,3,11,8,8,4,8],False),([3,5,5,2,1,4,2],False),([2,9,3,8,2,8,8],True),([1,3,7,16,4,8,0],False)])
add(60,'L2-07','Add a residual, apply RMSNorm and gamma, then pack two signed four-bit integers per byte.',
    ['rows','columns','tile >= columns, even; tile-columns <= 128'],
    'x and y [rows,cols], z=gamma[cols], all float64. v=x+y; normalize with epsilon=1/65536 and multiply gamma; round nearest-even and clamp to [-7,7]. Encode q&15 in low/high nibbles, zero the missing high nibble for odd cols. out[rows,ceil(cols/2)] contains packed byte values expanded to float64. Workspace capacity and following bytes must be respected.',
    ('const int row_bound = (p.cols+1)/2;','const int row_bound = ((p.cols+15)/16)*16;'),
    'A logical-element row bound is used for packed-byte stores, overwriting the following row and caller workspace guard.',
    [([1,31,64],True),([2,64,64],False),([3,33,64],True),([1,128,128],False),
     ([5,63,128],True),([1,3,32],True),([2,65,128],True),([4,32,32],False),([3,95,128],True),([2,17,64],True)],intermittent=True,guard_fault=True,
    scope='HIP packed signed INT4 adaptation of FP4 byte-bound semantics. Actual byte writes and cross-row/workspace corruption; no native FP4 arithmetic on MI250.')

def view(b,s,h,g,d,kind):
    return [b,s,h,g,d, h*g*d if kind==0 else (d if kind==1 else h*g*(d+3)+2), d if kind==0 else (b*s*d if kind==1 else d+3)]
add(61,'L2-08','Reorder grouped query vectors and scales, then sum scaled groups in head-major order.',
    ['batch','sequence','KV heads','query groups','width','query row stride (elements)','query head stride (elements)'],
    'Logical x[batch*seq,heads*groups,width] uses the supplied positive strides and unit innermost stride. y scale[batch*seq,heads*groups] contiguous; z unused. out[b,h,s,d]=sum_g(x[b*seq+s,h*groups+g,d]*y[b*seq+s,h*groups+g]); contiguous [b,h,s,d]. Physical padding is not logical input.',
    ('int(p[4]),p[5],p[6]','int(p[4]),p[2]*p[3]*p[4],p[4]'),
    'The transpose wrapper reconstructs contiguous strides and misaddresses both groups and sequence rows for noncontiguous query storage.',
    [(view(2,3,2,3,4,1),True),(view(1,4,3,2,5,0),False),(view(3,2,2,4,7,2),True),(view(2,1,2,1,3,0),False),
     (view(3,5,2,3,9,1),True),(view(1,7,3,2,4,2),True),(view(2,2,1,4,5,1),True),(view(3,3,2,2,8,0),False),(view(2,5,3,1,7,2),True),(view(1,3,4,2,3,1),True)])
add(62,'L2-09','Compute row normalization from split first and second moments.',
    ['rows','columns','actual splits <= 64','padded splits >= actual, <= 64'],
    'x[rows,cols], y=gamma[cols], z unused. out=(x-mean(x))*gamma/sqrt(mean((x-mean(x))^2)+1/16) rowwise. Scratch is unspecified on entry; padded splits have no logical input.',
    ('if(split<p.splits) {','if(split<p.padded) {'),
    'The second-stage first/squared-accumulator reduction includes unwritten padded splits.',
    [([3,17,3,4],True),([2,16,4,4],False),([5,33,5,8],True),([1,7,1,1],False),
     ([7,65,7,8],True),([3,31,9,16],True),([9,13,2,2],False),([2,129,17,32],True),([1,3,3,4],True),([4,64,8,8],False)],tolerance=1e-10,
    scope='HIP two-stage first/second-moment normalization adaptation of mHC squared-accumulator masking; not the full mHC operator.')
add(63,'L2-10','Compute one integer dot product per row with one- or multi-wave block reductions.',
    ['rows','columns','threads in {16,32,64,128,256,512,1024}'],
    'x[rows,columns], y[columns], z unused, out[rows], int32. out[r]=sum_j x[r,j]*y[j]. Supplied sums fit int32. Device wave size is 64.',
    ('value+=__builtin_amdgcn_mov_dpp(value,0x124,0xf,0xf,true);\n    value+=__builtin_amdgcn_mov_dpp(value,0x128,0xf,0xf,true);',
     'value+=__builtin_amdgcn_mov_dpp(value,0x114,0xf,0xf,true);\n    value+=__builtin_amdgcn_mov_dpp(value,0x118,0xf,0xf,true);'),
    'DPP row shifts leave invalid/incomplete low-lane intermediates where row rotations preserve participants; errors reach both wave and block reduction stages.',
    [([3,137,128],True),([2,31,16],False),([5,255,256],True),([1,67,32],False),
     ([7,513,512],True),([2,63,64],True),([4,1031,1024],True),([3,129,32],False),([1,257,128],True),([9,47,16],False)],dtype='int32',
    scope='Actual gfx90a DPP instructions in an authored HIP dot-product reduction. Does not rebuild the original rocPRIM template implementation.')
add(64,'L2-12','Compute GEMM with blockwise activation scales through direct or materialized dequantization.',
    ['M','N','K','K scale block','scale layout (0=row-major [M,blocks],1=transposed physical [blocks,M])','backend (0=direct,1=materialize)'],
    'x=A[M,K], y=B[K,N], z activation scales in the selected storage, out[M,N]; float64. blocks=ceil(K/block). out[r,j]=sum_q A[r,q]*scale[r,q//block]*B[q,j]. Both layouts and backends must have identical semantics.',
    ('int(p[3]),int(p[4]),int(p[5])','int(p[3]),0,int(p[5])'),
    'Host dispatch loses the runtime scale-layout flag, so the selected backend interprets transposed storage as contiguous.',
    [([3,5,17,8,1,0],True),([2,4,16,4,0,1],False),([5,3,31,8,1,1],True),([1,7,9,4,1,0],False),
     ([7,2,33,8,1,1],True),([4,9,65,16,1,0],True),([3,5,11,4,0,0],False),([2,7,7,16,1,1],False),([6,3,47,8,1,0],True),([3,11,19,4,1,1],True)])
add(65,'L3-01','Compute attention over keys stored with a potentially large physical row stride.',
    ['M queries','N keys','D width','key row stride in bytes, multiple of 8'],
    'x concatenates contiguous Q[M,D] and V[N,D]; y is K[N,D] with the supplied physical row stride and unit column stride; z unused. out=softmax(Q K^T/sqrt(D)) V [M,D]. The key allocation covers its entire physical span.',
    ('const int64_t span=(p[1]-1)*p[3]+p[2]*8;','const int64_t span=p[1]*p[2]*8;'),
    'Buffer-path eligibility uses element count instead of physical span; large strided keys exceed the 31-bit descriptor range and their raw loads return zero.',
    [([2,3,4,1073741840],True),([3,5,4,64],False),([1,2,3,2147483656],True),([2,2,5,128],False),
     ([3,4,3,715827896],True),([1,3,7,1073741888],True),([2,2,4,2147483616],True),([4,7,2,32],False),([3,2,6,2147483704],True),([2,3,5,80],False)],tolerance=1e-10,
    scope='Actual MI250 raw-buffer loads and >2 GiB physical key allocations; authored attention adaptation. Exercises descriptor-span overflow, not the exact gfx950 upstream kernel or signed virtual-address carry bug.')
QUEUE_CASES['amd065']['large_strided_input']={'name':'y','rows_parameter':1,'columns_parameter':2,'byte_stride_parameter':3}
add(66,'L3-07','Compute split-K GEMM followed by elementwise multiply and residual addition.',
    ['M','N','K','K tile','requested splits'],
    'physical_K=(ceil(K/tile)+requested_splits)*tile. x=A[M,physical_K] with logical columns <K; y=B[physical_K,N] with logical rows <K; z concatenates add[M,N], mul[M,N]. out=(A[:,:K] @ B[:K,:])*mul+add. Physical padding is accessible but excluded from the operation.',
    ('if(q<p.k) value+=','if(q<p.physical) value+='),
    'The last split consumes full tiles past the logical K endpoint; nonlogical products pollute the partials passed to the fused epilogue.',
    [([3,5,1792,128,3],True),([2,7,64,16,4],False),([5,3,37,16,3],True),([1,9,96,16,3],False),
     ([2,11,1792,128,6],True),([7,2,65,32,4],True),([3,7,128,16,4],False),([1,5,7,16,20],True),([2,3,777,64,5],True),([4,9,256,32,4],False)],
    scope='HIP FP64 fused GEMM adaptation of the last-partition tail defect. Related split-K family to amd049, but this task targets beyond-K reads and a materialized producer/reducer epilogue, not interior partition overlap.')
add(67,'L3-08','Build stable expert counts, tile-aligned segment ends, and route-to-sorted-row mappings.',
    ['route count','experts (1..64)','row alignment tile'],
    'x[route_count] int32 expert IDs; y/z unused. IDs -1 and E denote dropped routes. Valid routes use experts [0,E). out concatenates counts[E], ends[E], mappings[route_count]. starts[e]=sum_{h<e}ceil(count[h]/tile)*tile; ends=starts+counts; mappings preserve input order within each expert, with -1 for dropped routes.',
    ('if(e>=0 && e<p.experts) {\n                int slot','if(e>=-1 && e<=p.experts) {\n                int slot'),
    'Invalid routes increment neighboring LDS header/suffix slots, then remapping turns them into active rows and shifts valid expert starts.',
    [([17,5,4],True,dict(pattern='dropped')),([16,4,4],False),([33,7,8],True,dict(pattern='dropped')),([7,3,2],False),
     ([65,11,16],True,dict(pattern='dropped')),([3,2,4],True,dict(pattern='dropped')),([129,16,8],True,dict(pattern='dropped')),([31,8,4],False),([11,1,8],True,dict(pattern='dropped')),([19,5,16],False)],dtype='int32',
    scope='HIP LDS/count-prefix-remap adaptation of gfx1250 route logic. Sentinel IDs address allocated neighboring scratch slots so corruption is bounded and observable; no unmapped-address crash is claimed.')
add(68,'L3-10','Return indices of the largest K unsigned-byte keys in each segment.',
    ['segments','segment length','K <= length','radix bits in {4,6,7,8}'],
    'x[segments,length] int32 storage with values 0..255; y/z unused. out[segments,K] contains segment-local indices sorted by descending key, with increasing index for ties. Radix configuration cannot change the result.',
    ('const int pivot_bins = active;','const int pivot_bins = capacity;'),
    'Final radix selection scans stale bins from the prior pass instead of its smaller active histogram, giving an invalid pivot and incomplete output.',
    [([3,257,17,7],True),([2,128,9,8],False),([5,193,31,6],True),([1,255,7,4],False),
     ([7,513,33,7],True),([2,97,13,6],True),([3,1023,65,7],True),([4,65,11,8],False),([1,129,1,7],True),([3,333,27,4],False)],dtype='int32',
    scope='HIP radix histogram/pivot/selection adaptation. Retains stale final-pass bins and incorrect output cardinality with deterministic pivot arbitration; not the full rocPRIM parallel pivot race.')
add(69,'L3-11','Compute full attention gradients dQ, dK, dV using saved O and a separately strided dO.',
    ['M','N','D','V','O row stride','O column stride','dO row stride','dO column stride'],
    'x concatenates row-major Q[M,D], K[N,D], V[N,V]. y=O[M,V] and z=dO[M,V] use independent positive strides. O=softmax(Q K^T/sqrt(D)) V. out concatenates contiguous dQ[M,D], dK[N,D], dV[N,V] for loss=sum(O*dO). Padding is nonlogical.',
    ('int64_t do_address=r*p.drs+j*p.dcs;','int64_t do_address=r*p.ors+j*p.ocs;'),
    'The saved-output preprocessing reduction borrows O strides for dO; later probability/gradient stages use correct dO strides but consume the wrong delta.',
    [([3,7,4,5,5,1,1,3],True),([2,5,3,4,4,1,4,1],False),([5,9,7,3,5,1,7,1],True),([1,3,2,4,4,1,4,1],False),
     ([7,11,5,6,6,1,1,7],True),([3,17,4,5,8,1,5,1],True),([2,7,3,9,9,1,12,1],True),([4,9,5,3,7,2,7,2],False),([6,5,8,7,7,1,17,2],True),([3,8,4,5,1,3,5,1],True)],tolerance=1e-9)
add(70,'L3-12','Compute paged attention for contiguous, interleaved K/V, or padded page layouts.',
    ['M queries','N logical tokens','D','tokens per page','interleaved K/V (0/1)','page padding in elements'],
    'x=Q[M,D]. y is physical KV storage; pages=ceil(N/block)+2, pitch=block*D*(interleaved?2:1)+padding, K starts at 0 and V at (interleaved?block*D:pages*pitch). z[ceil(N/block)] gives physical page IDs. Token t is at page[t//block]*pitch+(t%block)*D. out=softmax(QK^T/sqrt(D))V[M,D].',
    ('int(p[3]),physical_pitch,p[4]?','int(p[3]),p[3]*p[2],p[4]?'),
    'The cache gather reconstructs contiguous page pitch instead of retaining the physical stride; both score and value stages consume the wrong pages.',
    [([3,17,4,8,1,0],True),([2,16,3,4,0,0],False),([1,9,7,4,0,5],True),([4,23,5,8,0,0],False),
     ([7,33,3,8,1,7],True),([2,65,9,16,1,0],True),([3,7,4,2,0,9],True),([1,31,5,8,0,0],False),([5,13,6,4,1,0],True),([2,19,7,8,0,3],True)],tolerance=1e-10)
add(71,'L3-17','Compute split-KV attention output and logsumexp, including empty partitions.',
    ['M','N positive','D <= 63','requested splits positive'],
    'x=Q[M,D], y=K[N,D], z=V[N,D], contiguous float64. out[M,D+1] stores softmax(QK^T/sqrt(D))V then logsumexp per row. The split count may exceed N. Scratch is unspecified on entry.',
    ('const int first = p.n<p.splits ? p.splits-1 : 0;','const int first = 0;'),
    'The producer leaves empty floor-partition slots untouched; the merge reads them as valid normalized values and LSE.',
    [([3,3,4,8],True),([2,16,5,4],False),([1,1,7,4],True),([4,17,3,3],False),
     ([7,5,6,16],True),([2,2,9,32],True),([3,31,5,8],False),([1,7,4,8],True),([5,19,7,1],False),([2,3,11,5],True)],tolerance=1e-10)
add(72,'L3-18','Sort weighted expert routes, compute expert outputs, and scatter-sum them back to tokens.',
    ['tokens','experts','top-K routes per token','width'],
    'x[tokens,width], y[experts,width], z concatenates expert IDs[tokens,topK] and routing weights[tokens,topK], all float64. out[t,d]=sum_j weight[t,j]*x[t,d]*y[id[t,j],d]. Duplicate experts and zero-weight routes are legal.',
    ('    for(int i=0;i<count;++i) reverse[i]=-1;\n',''),
    'Sorting skips zero-weight routes without initializing their reverse indices; scatter reads old valid indices and adds unrelated weighted projections.',
    [([5,7,4,9],True,dict(pattern='zero_routes',poison=0)),([3,5,3,7],False,dict(poison=0)),
     ([7,3,6,5],True,dict(pattern='zero_routes',poison=0)),([2,4,2,3],False,dict(pattern='zero_routes',poison=255)),
     ([11,5,4,13],True,dict(pattern='zero_routes',poison=0)),([1,2,4,7],True,dict(pattern='zero_routes',poison=0)),
     ([17,11,8,3],True,dict(pattern='zero_routes',poison=0)),([4,7,5,11],False,dict(poison=0)),
     ([3,3,6,5],False,dict(pattern='zero_routes',poison=255)),([9,4,4,9],True,dict(pattern='zero_routes',poison=0))])
