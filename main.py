import os
open(os.environ['MAKEFUN_OUTPUT_DIR']+"/entry.txt","w").write("q='q=%r;print(q%%q)';print(q%q)")
