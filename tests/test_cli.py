import unittest, tempfile, json, os, subprocess, sys
class T(unittest.TestCase):
 def test_waterfall(self):
  fd,path=tempfile.mkstemp(text=True); os.close(fd)
  open(path,'w').write('\n'.join([json.dumps({'event':'tool_start','call_id':'1','tool':'search','ts':0}),json.dumps({'event':'tool_end','call_id':'1','ts':2,'cost_usd':0.02})]))
  out=subprocess.check_output([sys.executable,'agent-tool-call-waterfall-profiler-20260714.py',path,'--budget','0.01'],text=True)
  self.assertIn('Budget status: OVER',out); self.assertIn('search',out)
