"""Scientific semantics shared by inventory search and the HR chemistry overlay."""

import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class Chemistry(unittest.TestCase):
    def test_inventory_and_hr_semantics(self):
        script = r"""
const assert = require('node:assert/strict');
require('./site/chemistry.js');
const C = globalThis.AtlasChemistry;
const records = [
  {species:'CO', status:'not_detected'},
  {species:'CO', status:'detected'},
  {species:'HCN', status:'not_detected', emission:'thermal'},
  {species:'HCN', status:'detected', emission:'maser'},
  {species:'SiO', status:'tentative', emission:'thermal_and_maser'},
  {species:'13CO', status:'detected'},
];
assert.equal(C.bestStatus(records, ['CO']), 'detected');
assert.equal(C.bestStatus(records, ['H2O']), null);
assert.equal(C.bestStatus(records, ['HCN'], 'thermal'), 'not_detected');
assert.equal(C.bestStatus(records, ['HCN'], 'maser'), 'detected');
assert.equal(C.bestStatus(records, ['SiO'], 'thermal'), 'tentative');
assert.equal(C.bestStatus(records, ['SiO'], 'maser'), 'tentative');
assert.equal(C.bestStatus(records, ['CO'], 'maser'), null); // old records are thermal
assert.equal(C.bestStatus([records[5]], ['CO']), null); // exact species, no isotope folding
const rules = [{species:'CO',status:'detected'}, {species:'HCN',status:'not_detected'}];
assert.equal(C.matchesInventory(records, rules, 'thermal'), true);
assert.equal(C.matchesInventory(records, rules), false); // a detection supersedes a limit
assert.equal(C.matchesInventory(records, [{species:'H2O',status:'not_detected'}]), false);
assert.equal(C.matchesInventory(records, [{species:'CO',status:'detected'}, {species:'SiO',status:'detected'}]), false);
assert.equal(C.matchesInventory([], []), true);
const species = {CO:{}, HCN:{}};
const params = new URLSearchParams({inventory: JSON.stringify(rules), emission:'thermal'});
assert.deepEqual(C.readQuery(params, species), {rules,emission:'thermal'});
assert.deepEqual(C.readQuery(new URLSearchParams('inventory=bad&emission=bad'), species), {rules:[],emission:'any'});
assert.deepEqual(C.readQuery(new URLSearchParams({inventory:JSON.stringify([null, {}, {species:'CO',status:'absent'}, {species:'bad',status:'detected'}])}), species).rules, []);
const teA={param:'teff',numeric:4000,bibcode:'a'}, teB={param:'teff',numeric:4500,bibcode:'b'};
const luB={param:'luminosity',numeric:5.2,bibcode:'b'};
assert.deepEqual(C.hrParameters({params:[teA,teB,luB]}), {te:teB,lu:luB});
assert.deepEqual(C.hrParameters({params:[teA,luB]}), {te:teA,lu:luB});
assert.equal(C.hrParameters({params:[{...teA,numeric:0},luB]}), null);
assert.equal(C.hrParameters({params:[teA,{...luB,limit:'upper'}]}), null);
assert.equal(C.hrParameters({params:[teA,{...luB,numeric:NaN}]}), null);
assert.equal(C.hrParameters({}), null);
"""
        result = subprocess.run(["node", "-e", script], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
