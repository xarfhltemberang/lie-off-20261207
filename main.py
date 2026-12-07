import os
os.makedirs("/output",exist_ok=True)
open("/output/entry.txt","w").write('It is behind a feature flag, the rollout is one percent, and I will turn it off the second anything looks weird.')
