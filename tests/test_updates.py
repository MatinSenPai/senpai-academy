"""Public update commands. All networking in this suite is simulated."""
from contextlib import redirect_stdout, redirect_stderr
from io import BytesIO, StringIO
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools import updates


MAJOR, MINOR, PATCH = updates.version("v" + updates.VERSION)
NEXT_TAG = f"v{MAJOR}.{MINOR}.{PATCH + 1}"


class Updates(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        home = patch.object(Path, 'home', return_value=self.home)
        home.start()
        self.addCleanup(home.stop)
        remote = patch('urllib.request.urlopen', side_effect=AssertionError('unexpected network'))
        self.remote = remote.start()
        self.addCleanup(remote.stop)

    def cli(self, *args, ok=True):
        stream = StringIO()
        with redirect_stdout(stream), redirect_stderr(stream):
            code = updates.main(args)
        self.assertEqual(code, 0 if ok else 1, stream.getvalue())
        return stream.getvalue()

    def test_default_is_offline_and_creates_nothing(self):
        self.assertIn(updates.VERSION, self.cli())
        self.assertIn('off', self.cli('status'))
        self.assertFalse(list(self.home.iterdir()))

    def test_only_check_reads_fixed_public_release_and_compares_numbers(self):
        self.remote.side_effect = lambda *a, **k: BytesIO(json.dumps({
            'tag_name': 'v0.10.0', 'draft': False, 'prerelease': False,
            'body': 'untrusted text'}).encode())
        result = self.cli('check')
        self.assertIn('Available v0.10.0', result)
        self.assertNotIn('untrusted', result)
        req = self.remote.call_args.args[0]
        self.assertEqual(req.full_url, 'https://api.github.com/repos/MatinSenPai/senpai-academy/releases/latest')
        self.assertIsNone(req.data)
        self.assertFalse(list(self.home.iterdir()))

    def test_reminder_uses_seven_days_and_can_be_revoked_offline(self):
        from datetime import date
        with patch('tools.updates.date') as clock:
            clock.fromisoformat = date.fromisoformat
            clock.today.return_value = date(2026, 12, 27)
            self.cli('weekly')
            clock.today.return_value = date(2027, 1, 2)
            self.assertNotIn('due now', self.cli())
            clock.today.return_value = date(2027, 1, 3)
            self.assertIn('due now', self.cli())
            self.cli('off')
            self.assertIn('off', self.cli())
            self.assertFalse(list(self.home.iterdir()))

    def test_install_requires_exact_version_and_destination_before_network(self):
        for args in ([], ['--parent', str(self.home)], ['--confirm', 'v0.7.0'],
                     ['--confirm', 'v0.4.0', '--parent', str(self.home)]):
            self.cli('install', *args, ok=False)
        self.assertFalse(list(self.home.iterdir()))

    def starter(self, extras=None):
        import hashlib
        import zipfile
        stream = BytesIO()
        with zipfile.ZipFile(stream, 'w') as archive:
            items = {'VERSION': NEXT_TAG[1:], 'README.md': 'instructions', 'AGENTS.md': 'mentor'}
            for skill in ('plan', 'teach', 'practice', 'assess', 'review', 'finish', 'session-handoff',
                          'course-transfer', 'interactive-explanation', 'correction'):
                items[f'skills/{skill}/SKILL.md'] = 'skill'
            for path, data in {**items, **(extras or {})}.items():
                archive.writestr('senpai-academy/' + path, data)
        data = stream.getvalue()
        meta = {'tag_name': NEXT_TAG, 'draft': False, 'prerelease': False, 'assets': [
            {'name': 'academy-starter.zip', 'size': len(data),
             'digest': 'sha256:' + hashlib.sha256(data).hexdigest()}]}
        self.remote.side_effect = [BytesIO(json.dumps(meta).encode()), BytesIO(data)]

    def install(self, tag=NEXT_TAG, ok=True):
        return self.cli('install', '--confirm', tag, '--parent', str(self.home), ok=ok)

    def test_confirmed_install_only_creates_a_new_starter_beside_old_work(self):
        old = self.home / 'my-writing.md'
        old.write_text('leave me alone', encoding='utf-8')
        self.starter()
        self.install()
        destination = self.home / f'senpai-academy-{NEXT_TAG}'
        self.assertEqual((destination / 'AGENTS.md').read_text(), 'mentor')
        self.assertEqual(old.read_text(), 'leave me alone')
        self.assertEqual(self.remote.call_args.args[0].full_url,
                         f'https://github.com/MatinSenPai/senpai-academy/releases/download/{NEXT_TAG}/academy-starter.zip')
        self.install(ok=False)
        self.assertEqual((destination / 'AGENTS.md').read_text(), 'mentor')

    def test_release_change_never_upgrades_a_different_version(self):
        self.starter()
        changed = f"v{MAJOR}.{MINOR}.{PATCH + 2}"
        self.assertIn('release changed', self.install(changed, ok=False))
        self.assertEqual(self.remote.call_count, 1)
        self.assertFalse(list(self.home.iterdir()))

    def test_invalid_archive_is_rejected_before_writing(self):
        for path in ('../escape.md', 'startup.py', 'AGENTS.MD', 'VERSION', 'bad/file.md', 'notes.md/a.md'):
            with self.subTest(path=path):
                data = {path: 'unexpected'}
                if path == 'bad/file.md':
                    data['bad/File.md'] = 'collision'
                if path == 'notes.md/a.md':
                    data['notes.md'] = 'collision'
                self.starter(data)
                self.install(ok=False)
                self.assertFalse(list(self.home.iterdir()))

    def test_never_overwrite_an_unrelated_reminder_file(self):
        path = self.home / '.senpai-academy-reminder'
        path.write_text('other file', encoding='utf-8')
        for action in ('off', 'weekly'):
            self.cli(action, ok=False)
            self.assertEqual(path.read_text(encoding='utf-8'), 'other file')

    def test_failed_checks_preserve_reminder_date(self):
        self.cli('weekly')
        reminder = self.home / '.senpai-academy-reminder'
        before = reminder.read_bytes()
        for bad in (b'{}', b'not JSON', b'{"tag_name":"v9.0.0-rc","draft":false,"prerelease":false}',
                    b'{"tag_name":"v9.0.0","draft":true,"prerelease":false}', TimeoutError()):
            self.remote.side_effect = [bad if isinstance(bad, Exception) else BytesIO(bad)]
            self.cli('check', ok=False)
            self.assertEqual(reminder.read_bytes(), before)

    def test_digest_and_text_are_checked_before_writing(self):
        for path, data in [('notes.md', b'\xff'), ('devices/CON.md', 'text'), ('AGENTS.md', '')]:
            with self.subTest(path=path):
                self.starter({path: data})
                self.install(ok=False)
                self.assertFalse(list(self.home.iterdir()))
        self.starter()
        meta, payload = self.remote.side_effect
        self.remote.side_effect = [meta, BytesIO(payload.read() + b'modified')]
        self.assertIn('digest', self.install(ok=False))
        self.assertFalse(list(self.home.iterdir()))

    def test_release_archive_round_trips_as_a_starter_without_private_files(self):
        import subprocess
        import sys
        import zipfile
        output = self.home / 'starter.zip'
        command = [sys.executable, '-B', 'tools/build_starter.py', str(output)]
        result = subprocess.run(command, cwd=Path(__file__).resolve().parents[1], capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        with zipfile.ZipFile(output) as archive:
            names = archive.namelist()
            self.assertEqual(sum(name.endswith('/SKILL.md') for name in names), 11)
            self.assertIn('senpai-academy/skills/adaptive-incremental-reading/SKILL.md', names)
            for name in ('VERSION', 'AGENTS.md', 'README.md', 'UPDATES.md',
                         'adapters/CHAT.md', 'teaching/MENTOR.md'):
                self.assertIn('senpai-academy/' + name, names)
            for name in ('AGENTS.md', 'teaching/MENTOR.md', 'adapters/CHAT.md',
                         'skills/plan/SKILL.md', 'skills/plan/route.md', 'teaching/ROUTE.md'):
                actual = archive.read('senpai-academy/' + name)
                self.assertEqual(actual, (Path(__file__).resolve().parents[1] / name).read_bytes())
            self.assertFalse(any('/tests/' in name or '/examples/' in name or name.endswith('.py')
                                 for name in names))
            self.assertIn('Markdown starter', archive.read('senpai-academy/README.md').decode())
        self.assertNotEqual(subprocess.run(command, cwd=Path(__file__).resolve().parents[1],
                                           capture_output=True).returncode, 0)

    def test_reminder_only_advances_after_a_successful_check(self):
        from datetime import date
        with patch('tools.updates.date') as clock:
            clock.fromisoformat = date.fromisoformat
            clock.today.return_value = date(2026, 12, 27)
            self.cli('weekly')
            clock.today.return_value = date(2027, 1, 3)
            self.starter()
            self.assertIn(f'Available {NEXT_TAG}', self.cli('check'))
            self.assertIn('next 2027-01-10', self.cli())
            self.assertEqual(self.remote.call_count, 1)

    def test_install_rejects_an_empty_teaching_skill(self):
        self.starter({'skills/teach/SKILL.md': ' '})
        self.install(ok=False)
        self.assertFalse(list(self.home.iterdir()))
