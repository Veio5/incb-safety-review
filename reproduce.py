"""Fresh Solar generation. Never load an archived report or analysis result."""
from pathlib import Path
import tempfile,sys,subprocess,shutil
root=Path(__file__).resolve().parent
work=Path(tempfile.mkdtemp(prefix='solar-',dir=root))
for folder in ('data','experiment','skill'):
    for src in (root/folder).iterdir():
        if src.is_file() and (folder!='experiment' or src.suffix=='.py'):
            (work/folder).mkdir(exist_ok=True)
            shutil.copyfile(src,work/folder/src.name)
print('Clean workspace:',work,flush=True)
for script in ('experiment/analyze.py','experiment/context.py','experiment/l1000.py','skill/write.py','skill/render.py','experiment/check.py'):
    print(script,flush=True)
    subprocess.run([sys.executable,script],cwd=work,check=True)
print(work/'report/SafetyReview.pdf')
