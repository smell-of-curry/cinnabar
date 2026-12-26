"""Exercise first launch in an empty CI-only profile. Never accept a prompt."""
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
if os.environ.get('GITHUB_ACTIONS') != 'true' or sys.platform != 'darwin':
    raise SystemExit('Use an isolated macOS GitHub runner.')
exe = Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    child_env = {k: os.environ[k] for k in ('PATH', 'HOME', 'TMPDIR', 'LANG') if k in os.environ}
    child_env['CINNABAR_USER_ROOT'] = tmp
    process = subprocess.Popen([exe], cwd=root, env=child_env, start_new_session=True,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        deadline = time.monotonic() + 60
        ready_at = None
        samples = 0
        sockets = 0
        while time.monotonic() < deadline:
            if process.poll() is not None:
                raise RuntimeError('First launch exited before consent.')
            table = subprocess.check_output(['ps','-axo','pid=,pgid='], text=True)
            group = [row.split()[0] for row in table.splitlines()
                     if len(row.split())==2 and row.split()[1]==str(process.pid)]
            if group:
                sample = subprocess.run(['/usr/sbin/lsof', '-nP', '-a', '-i', '-p', ','.join(group)],
                                        capture_output=True, text=True)
                if sample.returncode not in (0,1) or sample.stderr:
                    raise RuntimeError('Cannot inspect process group sockets')
                sockets += max(0,len(sample.stdout.splitlines())-1)
                samples += 1
            if list(root.rglob('eula-accepted')) or list(root.rglob('microsoft-token.json')):
                raise RuntimeError('Unexpected first-run state')
            status = next(root.rglob('first-run-status.json'), None)
            if status is not None:
                state = json.loads(status.read_text())['phase']
                if state not in ('awaiting_consent','awaiting_ownership'):
                    raise RuntimeError('Unexpected setup phase: '+state)
                if ready_at is None:
                    ready_at = time.monotonic()
                if time.monotonic() - ready_at >= 6:
                    print('First run:', state, 'socket snapshots:', samples, 'IP socket rows:', sockets)
                    if samples < 3 or sockets:
                        raise RuntimeError('Check first-run network activity.')
                    break
            time.sleep(0.4)
        else:
            raise RuntimeError('No consent or ownership prompt reported')
    finally:
        try:
            os.killpg(process.pid,signal.SIGTERM)
            process.wait(timeout=6)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid,signal.SIGKILL)
            process.wait(timeout=6)
        except ProcessLookupError:
            pass
