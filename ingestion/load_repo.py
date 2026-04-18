import os
from git import Repo
import tempfile

IGNORE_DIRS = ["node_modules", ".git", "dist", "build"]

def load_repo(repourl):
    temp_dir=tempfile.mkdtemp()
    Repo.clone_from(repourl,temp_dir)

    files=[]

    for root,dirs,fs in os.walk(temp_dir):
        dirs[:]=[d for d in dirs if d  not in IGNORE_DIRS]

        for f in fs:
            if f.endswith((".py",".js",".ts",".jsx",".tsx")):
                path=os.path.join(root,f)

                try:
                    with open(path,"r", encoding='utf-8') as file:
                        files.append({
                            "file_path":os.path.relpath(path,temp_dir),
                            "content":file.read()

                        })
                except:
                    continue
        return files        