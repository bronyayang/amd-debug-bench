"""Admission/export integrity tests. Fixtures are not actual GPU evidence."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest

import bench


class ExportIntegrity(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)/'corpus'
        with contextlib.redirect_stdout(io.StringIO()): bench.build(self.root)
        self.cid='amd007'
        self.run='fixture_only'
        report=self.root/'validation'/self.run
        self.case_report=report/self.cid
        self.case_report.mkdir(parents=True)
        self.entry={'case_id':self.cid,'admitted':True,
                    'definition_sha256':bench.definition_digest(self.cid),
                    'contract_sha256':bench.digest(self.root/'tasks'/self.cid/'contract.json'),
                    'variants':{'faulty':{'source_sha256':bench.digest(self.root/'tasks'/self.cid/'kernel.hip')}}}
        self.summary=report/'summary.json'
        self.save_summary()
        for name in ('failure.json','device.json'):
            bench.write_json(self.case_report/name,{'origin':'selected_validation_run','fixture':True})
            bench.write_json(self.root/'tasks'/self.cid/name,{'origin':'unrelated_later_run','fixture':True})
        self.args=SimpleNamespace(root=self.root,run=self.run,cases=self.cid,
                                  destination=Path(self.temp.name)/'packages')

    def save_summary(self):
        bench.write_json(self.summary,{'cases':[self.entry]})

    def test_export_uses_selected_run_and_excludes_answers(self):
        bench.pack(self.args)
        package=self.args.destination/self.cid
        self.assertEqual({p.name for p in package.iterdir()},
                         {'kernel.hip','contract.json','TASK.md','failure.json','device.json'})
        self.assertEqual(json.loads((package/'failure.json').read_text())['origin'],'selected_validation_run')

    def test_unadmitted_case_cannot_be_exported(self):
        self.entry['admitted']=False; self.save_summary()
        with self.assertRaisesRegex(ValueError,'GPU-admitted'): bench.pack(self.args)

    def test_changed_source_cannot_be_exported(self):
        path=self.root/'tasks'/self.cid/'kernel.hip'
        path.write_text(path.read_text()+'\n// changed\n')
        with self.assertRaisesRegex(ValueError,'source changed'): bench.pack(self.args)

    def test_changed_contract_cannot_be_exported(self):
        path=self.root/'tasks'/self.cid/'contract.json'
        path.write_text('{}\n')
        with self.assertRaisesRegex(ValueError,'contract changed'): bench.pack(self.args)

    def test_stale_test_definition_cannot_be_exported(self):
        self.entry['definition_sha256']='stale'; self.save_summary()
        with self.assertRaisesRegex(ValueError,'definition changed'): bench.pack(self.args)

    def test_generated_oracle_tampering_blocks_validation(self):
        path=self.root/'private'/self.cid/'healthy'/'kernel.hip'
        path.write_text('// corrupted reference\n')
        with self.assertRaisesRegex(ValueError,'generated source changed'):
            bench.verify_definitions(self.root,[self.cid])


if __name__=='__main__': unittest.main()
