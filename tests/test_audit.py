import contextlib
import doctest
import importlib
import io
import json
import pkgutil
import random
import re
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from hetu_validation_claim_audit.audit import audit, claims, evidence, main, prose
from hetu_validation_claim_audit.phrases import HETUVALIDATION as YES, NOHETUVALIDATION as NO, GENERIC_NAMES as NAMES, README_PROSE_BAN

SIGNS = '+-AYXWVUBCDEF'
PHRASE_HAZARDS = ('validate hetu', 'hetu validation', 'hetu validator', 'hetu check', 'check hetu', 'verify hetu', 'hetu verification', 'validate hetu number', 'hetu number validation', 'valid hetu', 'hetu is valid', 'hetu is invalid', 'hetu validity', 'hetu format validation', 'validate hetu format', 'hetu validation check', 'check hetu number', 'hetu number check', 'verify hetu number', 'hetu number verification')
TERM_HAZARDS = ('hetu', 'hetu number', 'finnish personal identity code', 'henkilotunnus', 'check character', 'mod 31', 'century sign', 'individual number', 'temporary identifier')


def _seeded_bases(count):
    rng = random.Random(346)
    bases = []
    for _ in range(count):
        day = rng.randint(1, 28)
        month = rng.randint(1, 12)
        year = rng.randint(0, 99)
        ind = rng.randint(2, 899)
        sign = rng.choice(SIGNS)
        bases.append(('%02d%02d%02d%03d' % (day, month, year, ind), sign))
    return bases


def _seeded_hetus(hetu, count=500):
    numbers = []
    for base, sign in _seeded_bases(count):
        numbers.append(base[0:6] + sign + base[6:9] + hetu._calc_checksum(base))
    return numbers


class AuditTests(unittest.TestCase):
    def _raises_exact(self, exc, fn):
        with self.assertRaises(exc) as cm:
            fn()
        self.assertIs(type(cm.exception), exc)

    def test_lists(self):
        for seq, n in ((YES, 50), (NO, 24), (NAMES, 24)):
            with self.subTest(seq=str(seq[:1])):
                self.assertEqual(len(seq), n)
                self.assertEqual(len(set(seq)), n)
        self.assertEqual(len(README_PROSE_BAN), 74)
        self.assertEqual(list(README_PROSE_BAN), list(YES) + list(NO))
        self.assertFalse(set(YES) & set(NO))
        self.assertFalse(set(YES) & set(NAMES))
        self.assertFalse(set(NO) & set(NAMES))
        for name in NAMES:
            with self.subTest(name=name):
                self.assertIn(name.replace('_', ' '), YES)
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertTrue(any(x in phrase for x in YES))
        for phrase in README_PROSE_BAN:
            with self.subTest(phrase=phrase):
                self.assertNotEqual(claims(phrase), (False, False))

    def test_claims(self):
        for phrase in YES:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (True, False))
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims('documented hetu validation claim false'), (True, False))
        self.assertEqual(claims('hetu validation claim audit'), (True, False))
        self.assertEqual(claims('documented no hetu validation claim false'), (False, True))
        self.assertEqual(claims('does not validate hetu'), (False, True))
        self.assertEqual(claims('does not validate hetu number format'), (False, True))
        self.assertEqual(claims('hetu'), (False, False))
        self.assertEqual(claims('hetu number'), (False, False))
        self.assertEqual(claims('validate-hetu'), (True, False))
        self.assertEqual(claims("doesn't validate hetu"), (False, True))
        self.assertEqual(claims(prose('```\nvalidate hetu\n```')), (False, False))
        self.assertEqual(claims(prose('~~~\nvalidate hetu\n~~~')), (False, False))
        self.assertEqual(claims(prose('   ```\nvalidate hetu\n   ```')), (False, False))
        self.assertTrue(claims(prose('`validate hetu`'))[0])
        self.assertEqual(claims(prose('validate hetu\n\n```\ndoes not validate hetu\n```')), (True, False))

    def test_stdnum(self):
        try:
            from stdnum.fi import hetu, personalid, vat, alv, businessid, ytunnus
            from stdnum import exceptions
        except ImportError:
            self.skipTest('python-stdnum unavailable')
        self.assertEqual(sorted(n for n in dir(hetu) if not n.startswith('_')), ['InvalidChecksum', 'InvalidComponent', 'InvalidFormat', 'InvalidLength', 'ValidationError', 'annotations', 'clean', 'compact', 'datetime', 'format', 'is_valid', 're', 'validate'])
        for name in ('_calc_checksum', '_century_codes', '_hetu_re'):
            with self.subTest(name=name):
                self.assertIn(name, dir(hetu))
        self.assertIs(personalid, hetu)
        self.assertIs(vat, alv)
        self.assertIs(businessid, ytunnus)
        self.assertIs(hetu.format, hetu.compact)
        for exc in (exceptions.InvalidChecksum, exceptions.InvalidComponent, exceptions.InvalidFormat, exceptions.InvalidLength):
            with self.subTest(exc=exc.__name__):
                self.assertTrue(issubclass(exc, exceptions.ValidationError))
        self.assertTrue(issubclass(exceptions.ValidationError, ValueError))
        for sign in SIGNS:
            with self.subTest(live='sign', sign=sign):
                self.assertIs(hetu.is_valid('131052' + sign + '308T'), True)
        for value in ('290200A3088', '290224A308E', '010180+0025', '010190-002R', '131052-899V', '131052-002X', '131052a308t', '131052-308T ', ' 131052-308T', '131052-308T\t', '131052-308T\n', '131052-308T\u00a0', '\u00a0131052-308T', '131052\u2013308T', '131052\u2014308T', '131052\u2212308T', '131052\u2010308T', '\uff11\uff13\uff11\uff10\uff15\uff12-\uff13\uff10\uff18T'):
            with self.subTest(live='valid', value=value):
                self.assertIs(hetu.is_valid(value), True)
        self.assertIs(hetu.is_valid('131052-900W', allow_temporary=True), True)
        self.assertIs(type(hetu.is_valid('131052-308T')), bool)
        self.assertIs(type(hetu.is_valid('131052-308U')), bool)
        for value in ('131052-900W', '290200-3088', '290200+3088', '310252-308Y', '000000-0000', '131052-001T', '131052-000T', '131052-002T', '131052-308U', '131052-308G', '131052/308T', '131052308T', '131052-308T1', '', '131 052-308T', '131052 -308T', '13\t1052-308T', '13\n1052-308T', '131052\u200b-308T', '131052-308T\u200b', '131052-308T\x00', '131052-308T\x008', '131052-308T_', '131052-308T+', '131052-308 ', 'FI131052-308T', '131052-900T', '\uff11\uff13\uff11\uff10\uff15\uff12-\uff13\uff10\uff18\uff34', '\u0661\u0663\u0661\u0660\u0665\u0662-\u0663\u0660\u0668T', None, 131052308, 131052.0, b'131052-308T', 0, 1.5, True, {'a': 1}, ['13585627'], [1, 2, 3]):
            with self.subTest(live='invalid', value=str(value)):
                self.assertIs(hetu.is_valid(value), False)
        for value in (['131052-308T'], ('131052-308T',), {'131052-308T'}, {'131052-308T': 1}):
            with self.subTest(live='container', value=str(value)):
                self.assertIs(hetu.is_valid(value), True)
        for value, want in (('131052-308T', '131052-308T'), ('131052+308T', '131052+308T'), ('131052A308T', '131052A308T'), ('131052a308t', '131052A308T'), ('290200A3088', '290200A3088'), ('290224A308E', '290224A308E'), ('010180+0025', '010180+0025'), ('010190-002R', '010190-002R'), ('131052-899V', '131052-899V'), ('131052-002X', '131052-002X'), ('131052-308T ', '131052-308T'), (' 131052-308T', '131052-308T'), (' 131052-308T ', '131052-308T'), ('131052-308T\t', '131052-308T'), ('131052-308T\n', '131052-308T'), ('131052-308T\u00a0', '131052-308T'), ('131052\u2013308T', '131052-308T'), ('131052\u2014308T', '131052-308T'), ('131052\u2212308T', '131052-308T'), ('131052\u2010308T', '131052-308T'), ('\uff11\uff13\uff11\uff10\uff15\uff12-\uff13\uff10\uff18T', '131052-308T'), (['131052-308T'], '131052-308T'), (('131052-308T',), '131052-308T'), ({'131052-308T'}, '131052-308T'), ({'131052-308T': 1}, '131052-308T'), (['1', '3', '1', '0', '5', '2', '-', '3', '0', '8', 'T'], '131052-308T')):
            with self.subTest(live='validate-return', value=str(value)):
                self.assertEqual(hetu.validate(value), want)
        self.assertEqual(hetu.validate('131052-900W', allow_temporary=True), '131052-900W')
        for value in ('310252-308Y', '290200-3088', '290200+3088', '320152-308T', '000152-308T', '131352-308T', '130052-308T', '310452-308T', '000000-0000', '131052-001T', '131052-000T', '131052-900T', '131052-999T'):
            with self.subTest(live='exception-component', value=value):
                self._raises_exact(exceptions.InvalidComponent, lambda value=value: hetu.validate(value))
        for value in ('131052-308U', '131052-002T'):
            with self.subTest(live='exception-checksum', value=value):
                self._raises_exact(exceptions.InvalidChecksum, lambda value=value: hetu.validate(value))
        for value in ('', '131052308T', '131052-308T1', '13105A-308T', '131052/308T', '131052-30AT', '131052-308G', '131 052-308T', '131052 -308T', '13\t1052-308T', '131052\u200b-308T', '131052-308T\x00', '131052-308 ', 'FI131052-308T', '131052\u00a0-308T', '13\n1052-308T', '131052-308T\u200b', '131052-308T\x008', '131052-308T_', '131052-308T+', '\uff11\uff13\uff11\uff10\uff15\uff12-\uff13\uff10\uff18\uff34', '\u0661\u0663\u0661\u0660\u0665\u0662-\u0663\u0660\u0668T', None, 131052308, 131052.0, 0, 1.5, True, b'131052-308T', {'a': 1}, ['13585627'], {'131052-308T': 1, 'x': 2}, [1, 2, 3]):
            with self.subTest(live='exception-format', value=str(value)):
                self._raises_exact(exceptions.InvalidFormat, lambda value=value: hetu.validate(value))
        for value, want in (('131052a308t', '131052A308T'), ('131052-308T', '131052-308T'), ('  131052-308T  ', '131052-308T'), ('\t131052-308T\n', '131052-308T'), ('131052-308U', '131052-308U'), ('131 052-308T', '131 052-308T'), ('131052 -308T', '131052 -308T'), ('', ''), (' ', ''), ('\uff11\uff13\uff11\uff10\uff15\uff12-\uff13\uff10\uff18T', '131052-308T'), ('\u00a0131052-308T', '131052-308T'), ('131052\u00a0-308T', '131052 -308T'), ('131052\u2212308T', '131052-308T')):
            with self.subTest(live='compact', value=value):
                self.assertEqual(hetu.compact(value), want)
        self._raises_exact(exceptions.InvalidFormat, lambda: hetu.compact(None))
        for value, want in (('131052-308T', '131052-308T'), ('131052a308t', '131052A308T'), ('131052-308U', '131052-308U'), ('', ''), ('123', '123'), ('131052-308', '131052-308'), ('\uff11\uff13\uff11\uff10\uff15\uff12-\uff13\uff10\uff18T', '131052-308T')):
            with self.subTest(live='format', value=value):
                self.assertEqual(hetu.format(value), want)
        self._raises_exact(exceptions.InvalidFormat, lambda: hetu.format(None))
        for base, want in (('131052308', 'T'), ('010180002', '5'), ('290200308', '8'), ('290224308', 'E'), ('131052899', 'V'), ('131052900', 'W'), ('131052002', 'X'), ('000000000', '0'), ('999999999', 'F')):
            with self.subTest(live='checksum', base=base):
                self.assertEqual(hetu._calc_checksum(base), want)
        for value, exc in (('abc', ValueError), ('', ValueError), (None, TypeError)):
            with self.subTest(live='checksum-error', value=str(value)):
                self._raises_exact(exc, lambda value=value: hetu._calc_checksum(value))
        for name in ('calc_check_digit', 'calc_check_digits', 'checksum', 'mask', 'get_birth_date', 'get_gender', 'split', 'to_isin', 'from_isin', 'get_check_digit'):
            with self.subTest(live='absent', name=name):
                self.assertIs(hasattr(hetu, name), False)
        self.assertEqual(vat.validate('FI 20774740'), '20774740')
        self.assertEqual(vat.validate('FI20774740'), '20774740')
        self.assertEqual(vat.validate('20774740'), '20774740')
        self._raises_exact(exceptions.InvalidChecksum, lambda: vat.validate('FI 20774741'))
        self._raises_exact(exceptions.InvalidFormat, lambda: vat.validate('131052-308T'))
        self._raises_exact(exceptions.InvalidFormat, lambda: vat.validate(''))
        self._raises_exact(exceptions.InvalidLength, lambda: vat.validate('123456789'))
        self.assertEqual(ytunnus.validate('2077474-0'), '20774740')
        self.assertEqual(ytunnus.validate('20774740'), '20774740')
        self._raises_exact(exceptions.InvalidChecksum, lambda: ytunnus.validate('2077474-1'))
        self._raises_exact(exceptions.InvalidFormat, lambda: ytunnus.validate('131052-308T'))
        self._raises_exact(exceptions.InvalidFormat, lambda: ytunnus.validate(''))
        self._raises_exact(exceptions.InvalidLength, lambda: ytunnus.validate('123456789'))
        for modname in ('stdnum.fi.vat', 'stdnum.fi.businessid', 'stdnum.fi.personalid'):
            with self.subTest(live='alias-import-fails', modname=modname):
                with self.assertRaises(ModuleNotFoundError):
                    importlib.import_module(modname)
        for modname, want in (('stdnum.fi.hetu', 4), ('stdnum.fi.alv', 2), ('stdnum.fi.ytunnus', 3)):
            with self.subTest(live='doctest', modname=modname):
                result = doctest.testmod(importlib.import_module(modname), optionflags=doctest.IGNORE_EXCEPTION_DETAIL)
                self.assertEqual(result.attempted, want)
                self.assertEqual(result.failed, 0)
        numbers = _seeded_hetus(hetu)
        self.assertEqual(sum(1 for n in numbers if hetu.is_valid(n)), 500)
        self.assertEqual(len(set(hetu._calc_checksum(n[0:6] + n[7:10]) for n in numbers)), 31)
        counts = Counter(hetu._calc_checksum(base) for base, _sign in _seeded_bases(20000))
        self.assertEqual(len(counts), 31)
        for char, count in sorted(counts.items()):
            with self.subTest(live='spread', char=char):
                self.assertTrue(500 <= count <= 800)
        result = subprocess.run([sys.executable, '-c', 'import stdnum.fi; print([hasattr(stdnum.fi, n) for n in ("hetu", "personalid", "vat", "alv", "businessid", "ytunnus")])'], text=True, capture_output=True)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), '[True, True, True, True, True, True]')

    def test_evidence(self):
        for source in ('from stdnum.fi.hetu import validate\nvalidate(x)', 'from stdnum.fi.hetu import is_valid\nis_valid(x)', 'from stdnum.fi.hetu import validate as v\nv(x)', 'from stdnum.fi.hetu import is_valid as v\nv(x)', 'import stdnum.fi.hetu\nstdnum.fi.hetu.validate(x)', 'import stdnum.fi.hetu\nstdnum.fi.hetu.is_valid(x)', 'import stdnum.fi\nstdnum.fi.hetu.validate(x)', 'import stdnum\nstdnum.fi.hetu.validate(x)', 'import stdnum.fi.hetu as x\nx.validate(x)', 'import stdnum.fi.hetu as x\nx.is_valid(x)', 'from stdnum.fi import hetu\nhetu.validate(x)', 'from stdnum.fi import hetu\nhetu.is_valid(x)', 'from stdnum import fi\nfi.hetu.validate(x)'):
            with self.subTest(source=source):
                self.assertTrue(evidence(source))
        for source in ('from stdnum.fi import personalid\npersonalid.validate(x)', 'from stdnum.fi import personalid\npersonalid.is_valid(x)', 'import stdnum.fi\nstdnum.fi.personalid.validate(x)', 'import stdnum\nstdnum.fi.personalid.validate(x)', 'from stdnum import fi\nfi.personalid.validate(x)'):
            with self.subTest(source=source):
                self.assertTrue(evidence(source))
        for name in NAMES:
            for source in ('obj.' + name + '(x)', 'from foo import ' + name + ' as f\nf(x)'):
                with self.subTest(source=source):
                    self.assertTrue(evidence(source))
        with self.subTest(source='assigned-variable generic base'):
            self.assertTrue(evidence('x = foo\nx.validate_hetu(v)'))
        for source in ('validate(x)', 'is_valid(x)', 'obj.validate(x)', 'obj.is_valid(x)', 'import stdnum.fi\nfi.hetu.validate(x)', 'import stdnum.fi\nfi.personalid.validate(x)', 'from stdnum.fi.hetu import validate\ndef validate(x): pass\nvalidate(x)', 'from stdnum.fi.hetu import validate\nvalidate = 1\nvalidate(x)', 'from stdnum.fi.hetu import validate\nwith open(f) as validate:\n    validate(x)', 'validate_hetu(x)', 'def validate_hetu(x): pass\nvalidate_hetu(x)', 'from stdnum.fi import vat\nvat.validate(x)', 'from stdnum.fi import vat\nvat.is_valid(x)', 'from stdnum.fi import alv\nalv.validate(x)', 'from stdnum.fi import alv\nalv.is_valid(x)', 'from stdnum.fi import businessid\nbusinessid.validate(x)', 'from stdnum.fi import businessid\nbusinessid.is_valid(x)', 'from stdnum.fi import ytunnus\nytunnus.validate(x)', 'import stdnum.fi.vat\nvat.validate(x)', 'import stdnum.fi.alv\nalv.validate(x)', 'import stdnum.fi.ytunnus\nytunnus.validate(x)', 'import stdnum.fi\nfi.vat.validate(x)', 'import stdnum.fi\nfi.alv.validate(x)', 'import stdnum.fi\nfi.businessid.validate(x)', 'import stdnum.fi\nfi.ytunnus.validate(x)', 'from stdnum.fi import hetu\nhetu.compact(x)', 'from stdnum.fi import hetu\nhetu.format(x)', 'from stdnum.fi import hetu\nhetu._calc_checksum(x)', 'import stdnum.de.idnr as x\nx.validate(y)', 'import stdnum.hr.oib as x\nx.is_valid(y)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        try:
            from stdnum.fi import hetu, personalid
        except ImportError:
            return
        self.assertIs(personalid, hetu)
        result = subprocess.run([sys.executable, '-c', 'import stdnum.fi; print(hasattr(stdnum.fi, "hetu"))'], text=True, capture_output=True)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), 'True')

    def test_not_evidence(self):
        modules = ('de.idnr', 'hr.oib', 'no.fodselsnummer', 'dk.cvr', 'no.mva', 'no.kontonr', 'no.orgnr', 'co.nit', 'damm', 'de.stnr', 'do.cedula', 'gs1_128', 'luhn', 'cl.rut', 'cr.cpf', 'eg.tn', 'mz.nuit', 'nz.ird', 'pl.regon', 'verhoeff', 'isin', 'pl.pesel', 'fr.siren', 'nl.bsn', 'es.dni', 'isni', 'cn.ric')
        for mod in modules:
            for method in ('validate', 'is_valid', 'calc_check_digit', 'calc_check_digits'):
                with self.subTest(mod=mod, method=method):
                    self.assertFalse(evidence('import stdnum.' + mod + '\nstdnum.' + mod + '.' + method + '(x)'))
        for method in ('compact', 'format', '_calc_checksum', 'calc_check_digit', 'calc_check_digits', 'checksum', 'mask', 'get_birth_date', 'get_gender', 'split'):
            with self.subTest(method=method):
                self.assertFalse(evidence('from stdnum.fi import hetu\nhetu.' + method + '(x)'))
        for method in ('get_birth_date', 'get_gender'):
            with self.subTest(method=method):
                self.assertFalse(evidence('from stdnum.no import fodselsnummer\nfodselsnummer.' + method + '(x)'))
        for source in ('import re\nre.match(x, y)', 'import re\nre.search(x, y)', 'import re\nre.fullmatch(x, y)', 'import idutils\nidutils.is_pmid(x)', 'import idutils\nidutils.is_gnd(x)', 'import idutils\nidutils.is_viaf(x)', 'import idutils\nidutils.is_ror(x)', 'import idutils\nidutils.is_handle(x)', 'import idutils\nidutils.is_rfc3987_iri(x)', 'import idutils\nidutils.is_email(x)', 'import idutils\nidutils.is_url(x)', 'import idutils\nidutils.is_urn(x)', 'import idutils\nidutils.is_lsid(x)', 'import validators\nvalidators.isin(x)', 'import stdnum.isin as x\nx.from_natid(v)', 'from stdnum import verhoeff\nverhoeff.checksum(x)', 'from stdnum import luhn\nluhn.checksum(x)', 'from stdnum import damm\ndamm.checksum(x)', 'import subprocess\nsubprocess.run(["x"])', '# from stdnum.fi.hetu import validate\n# validate(x)', '"from stdnum.fi.hetu import validate; validate(x)"', 'if !!!', 'from stdnum.fi import hetu', 'hetu.validate(x)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        try:
            from stdnum.fi import hetu
            import stdnum
        except ImportError:
            return
        idnr = importlib.import_module('stdnum.de.idnr')
        oib = importlib.import_module('stdnum.hr.oib')
        fod = importlib.import_module('stdnum.no.fodselsnummer')
        cvr = importlib.import_module('stdnum.dk.cvr')
        mva = importlib.import_module('stdnum.no.mva')
        orgnr = importlib.import_module('stdnum.no.orgnr')
        with self.subTest(live='idnr-valid'):
            self.assertIs(idnr.is_valid('131052308T'), False)
        with self.subTest(live='idnr-valid-digits'):
            self.assertIs(idnr.is_valid('1310523080'), False)
        with self.subTest(live='idnr-no-calc'):
            self.assertIs(hasattr(idnr, 'calc_check_digit'), False)
        with self.subTest(live='oib-valid'):
            self.assertIs(oib.is_valid('131052308T'), False)
        with self.subTest(live='oib-valid-digits'):
            self.assertIs(oib.is_valid('1310523080'), False)
        with self.subTest(live='fodselsnummer-getters'):
            self.assertIs(hasattr(fod, 'get_birth_date'), True)
            self.assertIs(hasattr(fod, 'get_gender'), True)
        with self.subTest(live='fodselsnummer-valid'):
            self.assertIs(fod.is_valid('131052-308T'), False)
        with self.subTest(live='cvr-valid'):
            self.assertIs(cvr.is_valid('131052-308T'), False)
        with self.subTest(live='mva-valid'):
            self.assertIs(mva.is_valid('131052-308T'), False)
        with self.subTest(live='orgnr-valid'):
            self.assertIs(orgnr.is_valid('131052-308T'), False)
        for modname in ('stdnum.co.nit', 'stdnum.damm', 'stdnum.de.stnr', 'stdnum.do.cedula', 'stdnum.gs1_128', 'stdnum.luhn', 'stdnum.no.kontonr', 'stdnum.pt.cc'):
            with self.subTest(live='all-zero-acceptor', modname=modname):
                self.assertIs(importlib.import_module(modname).is_valid('00000000000'), True)
        for modname in ('stdnum.cl.rut', 'stdnum.cr.cpf', 'stdnum.eg.tn', 'stdnum.mz.nuit', 'stdnum.nz.ird', 'stdnum.pl.regon'):
            with self.subTest(live='short-acceptor', modname=modname):
                self.assertIs(importlib.import_module(modname).is_valid('131052-308'), True)
        probes = ('131052-308T', '131052-308U', '00000000000', '131052-308', '010180+0025', '290200A3088')
        total = sum(1 for _ in pkgutil.walk_packages(stdnum.__path__, 'stdnum.'))
        with self.subTest(live='sweep-count'):
            self.assertEqual(total, 337)
        acceptors = {probe: [] for probe in probes}
        for info in pkgutil.walk_packages(stdnum.__path__, 'stdnum.'):
            if info.ispkg:
                continue
            try:
                mod = importlib.import_module(info.name)
            except Exception:
                continue
            for probe in probes:
                try:
                    fn = getattr(mod, 'is_valid', None)
                    if fn is not None and fn(probe) is True:
                        acceptors[probe].append(info.name)
                except Exception:
                    pass
        with self.subTest(live='sweep-valid'):
            self.assertEqual(acceptors['131052-308T'], ['stdnum.fi.hetu'])
        with self.subTest(live='sweep-wrong-check'):
            self.assertEqual(acceptors['131052-308U'], [])
        with self.subTest(live='sweep-all-zero'):
            self.assertEqual(sorted(acceptors['00000000000']), ['stdnum.co.nit', 'stdnum.damm', 'stdnum.de.stnr', 'stdnum.do.cedula', 'stdnum.gs1_128', 'stdnum.luhn', 'stdnum.no.kontonr', 'stdnum.pt.cc'])
        with self.subTest(live='sweep-short'):
            self.assertEqual(sorted(acceptors['131052-308']), ['stdnum.cl.rut', 'stdnum.cr.cpf', 'stdnum.eg.tn', 'stdnum.mz.nuit', 'stdnum.nz.ird', 'stdnum.pl.regon'])
        with self.subTest(live='sweep-1800s'):
            self.assertEqual(acceptors['010180+0025'], ['stdnum.fi.hetu'])
        with self.subTest(live='sweep-2000s'):
            self.assertEqual(acceptors['290200A3088'], ['stdnum.fi.hetu'])
        with self.subTest(live='sweep-total'):
            found = set()
            for names in acceptors.values():
                found.update(names)
            self.assertEqual(len(found), 15)
        numbers = _seeded_hetus(hetu)
        digit_check = [n for n in numbers if n[-1].isdigit()]
        self.assertTrue(len(digit_check) > 0)
        for name, passing, failing in (('verhoeff', '170573X1323', '150819-5935'), ('damm', '120957Y5681', '150819-5935'), ('luhn', '190217Y2178', '150819-5935')):
            with self.subTest(live='false-friend-pass', name=name):
                fn = importlib.import_module('stdnum.' + name)
                self.assertIs(hetu.is_valid(passing), True)
                self.assertIs(fn.is_valid(''.join(c for c in passing if c.isdigit())), True)
            with self.subTest(live='false-friend-fail', name=name):
                fn = importlib.import_module('stdnum.' + name)
                self.assertIs(hetu.is_valid(failing), True)
                self.assertIs(fn.is_valid(''.join(c for c in failing if c.isdigit())), False)
            with self.subTest(live='false-friend-partial', name=name):
                fn = importlib.import_module('stdnum.' + name)
                passes = sum(1 for n in digit_check if fn.is_valid(''.join(c for c in n if c.isdigit())))
                self.assertTrue(0 < passes < len(digit_check))
        try:
            import validators
        except ImportError:
            return
        for name in ('hetu', 'fi_hetu', 'finnish_hetu', 'finnish_personal_id', 'personal_id', 'fi_personal_id', 'henkilotunnus', 'hetu_fi'):
            with self.subTest(live='validators-absent', name=name):
                self.assertIs(hasattr(validators, name), False)
        with self.subTest(live='validators-no-hetu-attr'):
            self.assertEqual([a for a in dir(validators) if 'hetu' in a.lower() or 'finn' in a.lower()], [])
        try:
            import idutils
        except ImportError:
            return
        for probe, want in (('131052-308T', ['gnd']), ('131052-308U', ['gnd']), ('00000000000', ['pmid']), ('131052-308', ['gnd'])):
            with self.subTest(live='detect', probe=probe):
                self.assertEqual(idutils.detect_identifier_schemes(probe), want)
        with self.subTest(live='is-gnd'):
            self.assertTrue(bool(idutils.is_gnd('131052-308T')))
            self.assertTrue(bool(idutils.is_gnd('131052-308U')))
            self.assertTrue(bool(idutils.is_gnd('131052-308')))
            self.assertIsNone(idutils.is_gnd('00000000000'))
        with self.subTest(live='is-pmid'):
            self.assertTrue(bool(idutils.is_pmid('00000000000')))
            self.assertIsNone(idutils.is_pmid('131052-308T'))
            self.assertIsNone(idutils.is_pmid('131052-308U'))
            self.assertIsNone(idutils.is_pmid('131052-308'))
        for probe in ('131052-308T', '131052-308U', '00000000000', '131052-308'):
            with self.subTest(live='normalize-passthrough', probe=probe):
                self.assertEqual(idutils.normalize_pid(probe, 'hetu'), probe)
            with self.subTest(live='to-url-empty', probe=probe):
                self.assertEqual(idutils.to_url(probe, 'hetu'), '')
        with self.subTest(live='idutils-no-hetu'):
            self.assertIs(hasattr(idutils, 'is_hetu'), False)
            self.assertIs(hasattr(idutils, 'is_fi_hetu'), False)
            self.assertIs(hasattr(idutils, 'detect'), False)

    def test_cli(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            with self.assertRaises(SystemExit) as ex:
                main(['--version'])
        self.assertEqual(ex.exception.code, 0)
        self.assertEqual(output.getvalue().strip(), '0.1.0')
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run([sys.executable, '-m', 'hetu_validation_claim_audit', '--version'], text=True, capture_output=True, cwd=str(root))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), '0.1.0')
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / 'README.md').write_text('validate hetu')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--json'])
            self.assertEqual(rc, 2)
            payload = json.loads(out.getvalue())
            self.assertEqual(set(payload), {'findings', 'production_evidence', 'test_evidence', 'documents', 'source_files'})
            self.assertEqual(set(payload['findings'][0]), {'id', 'severity', 'message'})
            self.assertEqual(payload['findings'][0]['id'], 'documented-hetu-validation-claim-false')
            self.assertEqual(payload['findings'][0]['severity'], 'HIGH')
            self.assertIs(payload['production_evidence'], False)
            self.assertIs(payload['test_evidence'], False)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--verbose'])
            self.assertEqual(rc, 2)
            self.assertIn('Documents: 1; Python files: 0', out.getvalue())
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp, '--ignore', 'README.md', '--ignore', 'unused']), 0)
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as ex:
                    main(['audit', tmp, '--fail-on', 'MEDIUM'])
            self.assertEqual(ex.exception.code, 1)
            (base / 'README.md').write_text('does not validate hetu')
            (base / 'x.py').write_text('from stdnum.fi import hetu\nhetu.validate(x)')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--json'])
            self.assertEqual(rc, 2)
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['id'], 'documented-no-hetu-validation-claim-false')
            (base / 'README.md').unlink()
            (base / 'x.py').unlink()
            (base / 'docs').mkdir()
            (base / 'docs' / 'a.md').write_text('validate hetu')
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp, '--ignore', 'docs', '--ignore', 'unused']), 0)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp]), 2)
            (base / 'docs' / 'a.md').unlink()
            (base / 'tests').mkdir()
            (base / 'tests' / 'test_impl.py').write_text('from stdnum.fi import hetu\nhetu.validate(x)')
            (base / 'docs' / 'a.md').write_text('validate hetu')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--json'])
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['severity'], 'MEDIUM')
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['id'], 'documented-hetu-validation-claim-false')
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp]), 0)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp, '--fail-on', 'medium']), 2)
            (base / 'tests' / 'test_impl.py').unlink()
            (base / 'docs' / 'a.md').unlink()
            (base / 'README.md').write_text('validate hetu')
            (base / 'a.py').write_text('from stdnum.fi import hetu\n')
            (base / 'b.py').write_text('hetu.validate(x)\n')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--json'])
            self.assertEqual(rc, 2)
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['id'], 'documented-hetu-validation-claim-false')
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['severity'], 'HIGH')
            self.assertIs(json.loads(out.getvalue())['production_evidence'], False)
            (base / 'a.py').unlink()
            (base / 'b.py').unlink()
            (base / 'app.py').write_text('from stdnum.fi import hetu\nhetu.validate(x)\n')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp])
            self.assertEqual((rc, out.getvalue().strip()), (0, 'PASS'))
            (base / 'app.py').unlink()
            (base / 'README.md').unlink()
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = main(['audit', tmp, '--verbose'])
            self.assertEqual(rc, 0)
            self.assertIn('PASS', out.getvalue())
            self.assertIn('Documents: 0; Python files: 0', out.getvalue())
        with self.assertRaises(OSError):
            audit('/nonexistent-r346-path')
        with self.assertRaises(OSError):
            audit(root / 'README.md')
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main(['audit', '/nonexistent-r346-path']), 1)
        self.assertEqual(audit(root)['findings'], [])
        readme = (root / 'README.md').read_text(encoding='utf-8')
        self.assertEqual(claims(prose(readme)), (False, False))
        self.assertNotIn('hetu-validation-claim-audit', prose(readme))
        self.assertNotIn('documented-hetu-validation-claim-false', prose(readme))
        self.assertNotIn('documented-no-hetu-validation-claim-false', prose(readme))
        self.assertEqual(readme.count('the phrase'), 0)
        self.assertEqual(readme.count('a tool that'), 0)
        lowered = prose(readme).lower()
        for banned in ('valid hetu', 'invalid hetu', 'hetu check', 'validate hetu', 'hetu validation'):
            with self.subTest(banned=banned):
                # Word-boundary match, mirroring the tool's own claims()
                # matcher: the plural "valid HETUs" is NOT the wording
                # "valid hetu" (R345 lesson: raw substring false-positives
                # on plurals).
                hits = re.findall(r'(?<!\w)' + re.escape(banned) + r'(?!\w)', lowered)
                self.assertEqual(hits, [])
        for phrase in PHRASE_HAZARDS + TERM_HAZARDS:
            with self.subTest(hazard=phrase):
                self.assertIn('```\n' + phrase + '\n```', readme)
        self.assertEqual(readme.count('The bare wording above'), 20)
        self.assertEqual(readme.count('The wording above is deliberately NOT'), 9)


if __name__ == '__main__':
    unittest.main()
