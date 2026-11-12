"""Reference properties that do not copy the device algorithm or mutation."""
import contextlib
import io
import json
import math
from pathlib import Path
import tempfile
import unittest

import bench
import harness
from operator_cases import test as config
from queue_cases import QUEUE_CASES, view
from queue_data import attention, make_inputs, probabilities


class QueueTests(unittest.TestCase):
    def data(self,cid,params,pattern='mixed',seed=71):
        return make_inputs(cid,config(params,seed,False,pattern=pattern))

    def test_attention_uniform_scores_and_empty_bias(self):
        out,lse,_=attention([0.,0.],[1.,2.,3.,4.],[2.,6.],1,2,2,1)
        self.assertEqual(out,[4.])
        self.assertAlmostEqual(lse[0],math.log(2))
        self.assertEqual(probabilities([-math.inf,-math.inf]),([0.,0.],-math.inf))
        _,_,_,out,_=self.data('amd056',[3,5,2,3,2,0,1],'masked')
        for row in (0,2):
            self.assertEqual(out[row*4:row*4+4],[0.,0.,0.,-math.inf])

    def test_query_and_scale_storage_invariance(self):
        expected=self.data('amd061',view(2,3,2,3,4,0))[3]
        for kind in (1,2):
            self.assertEqual(self.data('amd061',view(2,3,2,3,4,kind))[3],expected)
        expected=self.data('amd064',[3,5,17,4,0,0])[3]
        for layout,backend in ((0,1),(1,0),(1,1)):
            self.assertEqual(self.data('amd064',[3,5,17,4,layout,backend])[3],expected)

    def test_quantization_ignores_physical_suffix(self):
        expected=self.data('amd057',[3,17,20,4])[3]
        self.assertEqual(expected,self.data('amd057',[3,17,64,8])[3])
        test=config([3,17,20,4],71,False)
        test['suffix']=-9000
        self.assertEqual(expected,make_inputs('amd057',test)[3])

    def test_packed_odd_row_has_zero_high_nibble(self):
        x,y,z,out,shape=self.data('amd060',[3,17,32])
        self.assertEqual(shape,[3,9])
        self.assertTrue(all(0<=b<256 for b in out))
        self.assertTrue(all(out[r*9+8]<16 for r in range(3)))

    def test_large_stride_changes_storage_not_math(self):
        expected=self.data('amd065',[2,3,4,32])
        self.assertEqual(expected,self.data('amd065',[2,3,4,1073741840]))

    def test_attention_backward_against_finite_differences(self):
        m,n,d,v=2,3,2,2
        qkv,o,do,grad,_=self.data('amd069',[m,n,d,v,v,1,v,1])
        def loss(values):
            q=values[:m*d];k=values[m*d:m*d+n*d];w=values[m*d+n*d:]
            out,_,_=attention(q,k,w,m,n,d,v)
            return sum(a*b for a,b in zip(out,do))
        for i,expected in enumerate(grad):
            plus=qkv.copy();minus=qkv.copy();plus[i]+=1e-5;minus[i]-=1e-5
            self.assertAlmostEqual((loss(plus)-loss(minus))/2e-5,expected,places=8)

    def test_paged_layout_and_empty_splits_invariance(self):
        expected=self.data('amd070',[3,17,4,8,0,0])[3]
        for layout,padding in ((1,0),(0,7),(1,5)):
            self.assertEqual(expected,self.data('amd070',[3,17,4,8,layout,padding])[3])
        expected=self.data('amd071',[3,5,4,1])[3]
        for splits in (2,5,8,32):
            self.assertEqual(expected,self.data('amd071',[3,5,4,splits])[3])

    def test_route_count_mapping_and_topk_contracts(self):
        x,_,_,out,_=self.data('amd067',[31,5,8],'dropped')
        self.assertEqual(sum(out[:5]),sum(e>=0 and e<5 for e in x))
        mapping=out[10:]
        self.assertEqual(len(set(v for v in mapping if v>=0)),sum(v>=0 for v in mapping))
        self.assertTrue(all(mapping[i]==-1 for i,e in enumerate(x) if not 0<=e<5))
        x,_,_,out,_=self.data('amd068',[3,29,7,7])
        for s in range(3):
            chosen=out[s*7:(s+1)*7]
            self.assertEqual(len(set(chosen)),7)
            self.assertEqual([(x[s*29+i],-i) for i in chosen],sorted([(x[s*29+i],-i) for i in range(29)],reverse=True)[:7])

    def test_package_source_parsing_and_private_metadata(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)/'corpus'
            with contextlib.redirect_stdout(io.StringIO()):
                bench.build(root,selected=list(QUEUE_CASES))
            bench.verify_definitions(root,list(QUEUE_CASES))
            for cid in QUEUE_CASES:
                source=(root/'tasks'/cid/'kernel.hip').read_text()
                self.assertEqual(harness.extract_kernel('```cpp\n'+source+'\n```'),source)
                contract=json.loads((root/'tasks'/cid/'contract.json').read_text())
                self.assertNotIn('source_url',contract)
                self.assertNotIn('mutation',contract)
                self.assertNotIn('heldout',contract)


if __name__=='__main__':unittest.main()
