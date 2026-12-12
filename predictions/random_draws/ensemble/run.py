"""Run with the supplied Python and -B. Optional argument is historical prefix length."""
import os,sys,subprocess
for name in ('OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS','OPENBLAS_NUM_THREADS'):
 os.environ[name]='1'
def run(script,*args):
 print(script,flush=True)
 subprocess.run([sys.executable,'-B',script+'.py',*args],check=True)
if __name__=='__main__':
 # Feature caches are row-local and can be reused across prefix sizes.
 for script,path in [('extract','feat.npy'),('detail','prompts.json'),('overlap','overlap.npy'),('language','language.npy'),('items','labels2.npy')]:
  if not os.path.isfile(path):run(script)
 for script in ['linear','features','neural','extend','question_model','expanded','boost','dropout','blend']:
  run(script,*sys.argv[1:])
