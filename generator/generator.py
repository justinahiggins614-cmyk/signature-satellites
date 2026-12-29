#!/usr/bin/env python3
import sys,json
s=' '.join(sys.argv[1:]) or 'Satellites'
print(json.dumps({'subject':s,'gauntlet':'Satellites','forms':['normal','2.0','phone'],'databases':4,'simulator':'honestly labeled'},indent=2))
